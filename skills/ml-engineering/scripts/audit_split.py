#!/usr/bin/env python3
"""Read-only CSV split integrity audit. Exit 0 scoped PASS, 1 findings, 2 error, 3 inconclusive."""
import argparse,csv,json,collections,re

def audit(rows, expected=None, require_hash=False):
    groups=collections.defaultdict(set); hashes=collections.defaultdict(set); ids=collections.Counter(); counts=collections.Counter(); findings=[]; valid=hashed=0
    for i,r in enumerate(rows,2):
        sid=(r.get('sample_id') or '').strip(); split=(r.get('split') or '').strip(); group=(r.get('group_id') or '').strip(); h=(r.get('sha256') or '').strip().lower()
        if None in r or not sid or not split or not group: findings.append({'kind':'missing_or_extra_fields','row':i}); continue
        valid+=1;ids[sid]+=1;groups[group].add(split);counts[(split,r.get('label') or '')]+=1
        if h:
            if not re.fullmatch('[a-f0-9]{64}',h): findings.append({'kind':'invalid_hash','row':i})
            else: hashes[h].add(split);hashed+=1
        elif require_hash: findings.append({'kind':'missing_hash','row':i})
    for k,v in ids.items():
        if v>1: findings.append({'kind':'duplicate_id','id':k,'count':v})
    for kind,table in [('group_leakage',groups),('hash_leakage',hashes)]:
        for k,v in table.items():
            if len(v)>1: findings.append({'kind':kind,'id':k,'splits':sorted(v)})
    splits={s for s,l in counts};missing=sorted(set(expected or [])-splits)
    if missing:findings.append({'kind':'missing_expected_splits','splits':missing})
    status='FINDINGS' if findings else 'INCONCLUSIVE' if valid==0 or len(splits)<2 else 'PASS'
    return {'status':status,'rows':len(rows),'valid_rows':valid,'hashed_rows':hashed,'splits':sorted(splits),'counts':[{'split':s,'label':l,'count':v} for (s,l),v in sorted(counts.items())],'findings':findings,'limitations':'Checks supplied IDs, groups and hashes only; no file/hash authenticity, near-duplicate or semantic validation.'}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('csv');p.add_argument('--expect-splits',nargs='+');p.add_argument('--require-hash',action='store_true');a=p.parse_args()
    try:
        with open(a.csv,encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f,strict=True)
            if not {'sample_id','split','group_id'}<=set(reader.fieldnames or []) or len(reader.fieldnames)!=len(set(reader.fieldnames)):raise ValueError('requires unique sample_id,split,group_id headers')
            result=audit(list(reader),a.expect_splits,a.require_hash)
    except (OSError,ValueError,csv.Error) as e:result={'status':'ERROR','error':str(e)}
    print(json.dumps(result,ensure_ascii=False,indent=2));return {'PASS':0,'FINDINGS':1,'ERROR':2,'INCONCLUSIVE':3}[result['status']]
if __name__=='__main__':raise SystemExit(main())
