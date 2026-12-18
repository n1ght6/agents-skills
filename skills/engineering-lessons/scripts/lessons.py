#!/usr/bin/env python3
"""Local JSONL lessons. Explicit file path, single writer, applicability-aware retrieval."""
import argparse,json,os,tempfile,re,datetime,contextlib
from pathlib import Path
STATUSES={'proposed','verified','confirmed','retired','disputed'}
FIELDS={'id','domain','category','scope','status','trigger','failure','correction','evidence','verification','exceptions'}
ACTIVE={'verified','confirmed'}
def nonblank(v):return isinstance(v,str) and bool(v.strip())
def evidence_ok(r):return bool(r['evidence']) and all(nonblank(x) for x in r['evidence']) and nonblank(r['verification'])
def validate(rows):
    seen=set()
    for r in rows:
        if not isinstance(r,dict) or not FIELDS<=r.keys():raise ValueError('missing record fields')
        if not nonblank(r['id']) or r['id'] in seen:raise ValueError('invalid/duplicate id')
        seen.add(r['id'])
        if r['scope'] not in {'project','global'} or r['status'] not in STATUSES:raise ValueError('invalid scope/status')
        for k in ('trigger','evidence','exceptions'):
            if not isinstance(r[k],list) or not all(isinstance(v,str) for v in r[k]):raise ValueError('invalid '+k)
        for k in ('domain','category','failure','correction','verification'):
            if not isinstance(r[k],str):raise ValueError('invalid '+k)
        if not all(nonblank(r[k]) for k in ('domain','category','correction')) or not r['trigger'] or not all(nonblank(t) for t in r['trigger']):raise ValueError('empty record core')
        if len(json.dumps(r,ensure_ascii=False))>12000:raise ValueError('record too large; use evidence references')
        if 'applicability' in r and (not isinstance(r['applicability'],dict) or any(not nonblank(k) or not nonblank(v) for k,v in r['applicability'].items())):raise ValueError('invalid applicability')
        if 'last_verified' in r:datetime.date.fromisoformat(r['last_verified'])
        if r['scope']=='global' and r['status']=='verified':raise ValueError('global lesson must be confirmed or proposed')
        # Legacy malformed active evidence remains readable for repair, never retrievable.
    return rows
def load(p):
    if p.is_symlink():raise ValueError('symlink refused')
    text = p.read_text(encoding='utf-8') if p.exists() else ''
    if p.suffix.lower() == '.md':
        blocks = re.findall(r'(?ms)^```engineering-lesson[ \t]*\n(.*?)^```[ \t]*$', text)
        return validate([json.loads(block) for block in blocks])
    return validate([json.loads(line) for line in text.splitlines() if line.strip()])
def save(p,rows):
    validate(rows)
    if p.is_symlink():raise ValueError('symlink refused')
    fd,t=tempfile.mkstemp(prefix='.lessons-',dir=p.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
            f.flush();os.fsync(f.fileno())
        os.replace(t,p)
    finally:
        if os.path.exists(t):os.unlink(t)
@contextlib.contextmanager
def lock(p):
    lp=p.with_name(p.name+'.lock')
    try:fd=os.open(lp,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:raise ValueError(f'journal locked: {lp}; check owner before manual recovery')
    try:
        with os.fdopen(fd,'w') as f:f.write(str(os.getpid()))
        yield
    finally:lp.unlink()
def active(r,context,max_age):
    app=r.get('applicability',{})
    if r['status'] not in ACTIVE or not evidence_ok(r) or not r.get('last_verified'):return False
    if r['scope']=='project' and not nonblank(app.get('project_id')):return False
    if any(context.get(k)!=v for k,v in app.items()):return False
    days=(datetime.date.today()-datetime.date.fromisoformat(r['last_verified'])).days
    return 0<=days<=max_age

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path);s=p.add_subparsers(dest='cmd',required=True)
    s.add_parser('validate');q=s.add_parser('search');q.add_argument('query');q.add_argument('--domain');q.add_argument('--limit',type=int,default=3);q.add_argument('--context',action='append',default=[],metavar='KEY=VALUE');q.add_argument('--max-age-days',type=int,default=365)
    q=s.add_parser('propose');q.add_argument('record',type=Path)
    q=s.add_parser('promote');q.add_argument('id');q.add_argument('--evidence',required=True);q.add_argument('--verification',required=True);q.add_argument('--user-approved',action='store_true');q.add_argument('--context',action='append',default=[],metavar='KEY=VALUE');q.add_argument('--evidence-type',choices=['test','commit','artifact','source','measurement','review'],default='review');q.add_argument('--model');q.add_argument('--effort');q.add_argument('--skill-version')
    for cmd in ('retire','dispute'):
        q=s.add_parser(cmd);q.add_argument('id');q.add_argument('--reason',required=True)
    a=p.parse_args()
    def ctx():
        result={}
        for item in getattr(a,'context',[]):
            k,sep,v=item.partition('=')
            if not sep or not nonblank(k) or not nonblank(v) or k in result:raise ValueError('invalid/duplicate context KEY=VALUE')
            result[k]=v
        return result
    if a.cmd in ('validate','search'):
        rows=load(a.file)
        if a.cmd=='validate':
            stale=[r['id'] for r in rows if r['status'] in ACTIVE and (not evidence_ok(r) or not r.get('last_verified') or (r['scope']=='project' and not r.get('applicability',{}).get('project_id')))];print(json.dumps({'records':len(rows),'needs_review':stale}));return 3 if stale else 0
        context=ctx();terms=set(re.findall(r'\w+',a.query.casefold()));matches=[]
        if a.max_age_days<0:raise ValueError('negative age')
        for r in rows:
            if not active(r,context,a.max_age_days) or (a.domain and a.domain!=r['domain']):continue
            corpus=set(re.findall(r'\w+',' '.join([r['category'],*r['trigger'],r['correction']]).casefold()));score=len(terms&corpus)
            if score:matches.append((score,r))
        print(json.dumps([r for _,r in sorted(matches,key=lambda z:(-z[0],z[1]['id']))[:max(1,min(10,a.limit))]],ensure_ascii=False,indent=2));return 0
    if a.file.suffix.lower() == '.md':
        raise ValueError('Markdown lessons support validate and search only')
    with lock(a.file):
        rows=load(a.file)
        if a.cmd=='propose':
            r=json.loads(a.record.read_text(encoding='utf-8'));r['status']='proposed';rows.append(r)
        else:
            r=next((x for x in rows if x['id']==a.id),None)
            if r is None:raise ValueError('unknown id')
            if a.cmd=='promote':
                if r['status']=='retired':raise ValueError('retired record cannot be promoted')
                if r['scope']=='global' and not a.user_approved:raise ValueError('explicit user approval required for global promotion')
                if not nonblank(a.evidence) or not nonblank(a.verification):raise ValueError('nonblank evidence and verification required')
                app=dict(r.get('applicability',{}));app.update(ctx())
                if r['scope']=='project' and not nonblank(app.get('project_id')):raise ValueError('project_id required for project promotion')
                r['applicability']=app;r['evidence']=list(dict.fromkeys([e for e in r['evidence'] if nonblank(e)]+[a.evidence.strip()]));r['verification']=a.verification.strip();r['status']='confirmed' if a.user_approved else 'verified';r['last_verified']=datetime.date.today().isoformat();r['evidence_type']=a.evidence_type
                r['executor']={k:v for k,v in [('model',a.model),('reasoning_effort',a.effort),('skill_version',a.skill_version)] if nonblank(v)}
            else:
                if not nonblank(a.reason):raise ValueError('reason required')
                r['status']='retired' if a.cmd=='retire' else 'disputed';r['status_reason']=a.reason
        save(a.file,rows)
    print('Updated local journal');return 0
if __name__=='__main__':
    try:raise SystemExit(main())
    except (ValueError,OSError,TypeError) as e:
        import sys;print('ERROR: '+str(e),file=sys.stderr);raise SystemExit(2)
