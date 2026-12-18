#!/usr/bin/env python3
"""Local, conservative Codex skill-signal inventory; standard library, no network."""
from __future__ import annotations
import argparse, collections, contextlib, datetime as dt, hashlib, hmac, json, os, re, secrets, shlex, sys, tempfile
from pathlib import Path, PurePosixPath

KINDS = ('discovered','skill_read_attempt','skill_file_read','invoked_explicit','invoked_implicit','resource_attempt','resource_executed','applied_confirmed','success_confirmed','missed_confirmed','false_positive_confirmed')
MANUAL = KINDS[-4:]
EVIDENCE = ('artifact','test','user_confirmation','review','trace_review')
SAFE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.:+-]{0,119}$')
EFFORTS = {'none','minimal','low','medium','high','xhigh','extra-high','extra_high','max'}
MAX_LINE=8*1024*1024

def ident(v):
    return v if isinstance(v,str) and SAFE.fullmatch(v) else None

def timestamp(v):
    if not isinstance(v,str) or len(v)>40: return None
    try: return dt.datetime.fromisoformat(v.replace('Z','+00:00')).isoformat() if dt.datetime.fromisoformat(v.replace('Z','+00:00')).tzinfo else None
    except ValueError: return None

def digest(key,*parts):
    return hmac.new(key,json.dumps(parts,ensure_ascii=False,separators=(',',':')).encode(),hashlib.sha256).hexdigest()[:32]

def json_str(v):
    if isinstance(v,dict): return v
    if isinstance(v,str):
        try: return json.loads(v)
        except (ValueError,TypeError): pass
    return None

def atomic(path,data):
    fd,tmp=tempfile.mkstemp(prefix='.'+path.name+'.',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8',newline='\n') as f: f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def jsonl(rows): return ''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in rows)

@contextlib.contextmanager
def store(root):
    root.mkdir(parents=True,exist_ok=True,mode=0o700)
    if root.is_symlink(): raise ValueError('Analytics root must not be a symlink')
    lock=root/'.collector.lock'
    fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    try:
        with os.fdopen(fd,'w') as f: f.write(str(os.getpid()))
        for name in ('key','manual.jsonl','usage.jsonl','summary.json','summary.md'):
            if (root/name).is_symlink(): raise ValueError('Symlink analytics file refused')
        p=root/'key'
        if not p.exists(): atomic(p,secrets.token_hex(32)+'\n')
        key=bytes.fromhex(p.read_text().strip())
        if len(key)!=32: raise ValueError('Invalid local key')
        yield key
    finally: lock.unlink()

def lines(path,cov):
    try:
        if path.is_symlink(): cov['skipped_symlink']+=1; return
        with contextlib.ExitStack() as stack:
            raw=stack.enter_context(path.open('rb'))
            if path.name.endswith('.zst'):
                try: import zstandard as zstd
                except ImportError: cov['unsupported_compression']+=1; return
                import io
                raw=stack.enter_context(io.BufferedReader(zstd.ZstdDecompressor().stream_reader(raw)))
            cov['files_read']+=1
            i=0
            while True:
                b=raw.readline(MAX_LINE+1)
                if not b: break
                i+=1
                if len(b)>MAX_LINE:
                    cov['oversized_lines']+=1
                    while b and not b.endswith(b'\n'): b=raw.readline(MAX_LINE+1)
                    continue
                if not b.strip(): continue
                try: r=json.loads(b)
                except (ValueError,UnicodeError): cov['malformed_lines']+=1; continue
                if not isinstance(r,dict): cov['malformed_lines']+=1; continue
                yield i,r
    except Exception: cov['unreadable_files']+=1

def skill_catalog(root, project_roots=(), *, skip_unavailable_projects=False):
    result = {}
    seen = set()
    for scope, folder in [(None, root), *project_roots]:
        try:
            normalized = folder.expanduser().resolve(strict=True)
            entries = tuple(normalized.iterdir())
        except OSError:
            if scope is not None and skip_unavailable_projects:
                continue
            raise
        if normalized in seen:
            continue
        seen.add(normalized)
        for skill in entries:
            if not skill.is_dir() or skill.is_symlink() or skill.is_junction():
                continue
            if (skill / 'SKILL.md').is_file() and ident(skill.name):
                key = f'{scope}/{skill.name}' if scope else skill.name
                if key in result:
                    raise ValueError(f'Duplicate skill identity: {key}')
                result[key] = skill
    if not result:
        raise ValueError('No skills found in supplied roots')
    return result

def project_root(value):
    label, sep, folder = value.partition('=')
    if not sep or not re.fullmatch(r'[a-zA-Z0-9_-]+', label) or not folder:
        raise argparse.ArgumentTypeError('Expected LABEL=PATH')
    return label, Path(folder)

def path_parts(s,cwd):
    if not isinstance(s,str) or not s or len(s)>2048 or any(x in s for x in ('\n','\r','\x00','$','`','*','?','%')): return None
    s=s.replace('\\','/').replace('~/',str(Path.home()).replace('\\','/')+'/')
    if not s.startswith('/') and not re.match(r'^[A-Za-z]:/',s):
        if not cwd: return None
        s=cwd.replace('\\','/')+'/'+s
    mount = re.match(r'^/mnt/([a-zA-Z])/(.*)$', s)
    if mount:
        s = f'{mount[1]}:/{mount[2]}'
    parts=[]
    for part in s.split('/'):
        if part in ('','.'): continue
        if part=='..':
            if not parts: return None
            parts.pop()
        else: parts.append(part)
    return tuple(value.casefold() for value in parts) if re.match(r"^[A-Za-z]:/", s) else tuple(parts)

def target(s, cwd, catalog, *, live=False):
    path = path_parts(s, cwd)
    if not path:
        return None
    matches = []
    for key, folder in catalog.items():
        base = path_parts(str(folder.resolve()), None)
        candidates = [base]
        if not live and '/' not in key:
            candidates.append(path_parts(str(Path.home()/'.agents/skills'/folder.name), None))
        for prefix in set(candidates):
            if path[:len(prefix)] != prefix:
                continue
            suffix = path[len(prefix):]
            if suffix in (('SKILL.md',), ('skill.md',)):
                signal = 'skill_read_attempt'
                actual = folder/'SKILL.md'
            elif len(suffix) >= 2 and suffix[0] == 'scripts' and suffix[-1].endswith(('.py','.js','.cjs','.mjs','.sh','.ps1')):
                signal = 'resource_attempt'
                actual = folder.joinpath(*suffix)
            else:
                continue
            if live and (not actual.is_file() or path_parts(str(actual.resolve()),None) != path):
                continue
            matches.append((key, signal))
    return matches[0] if len(matches) == 1 else None

def call_targets(name,args,cwd,catalog, *, live=False):
    if not isinstance(args,dict): return []
    cwd=args.get('workdir') or args.get('cwd') or cwd
    if not isinstance(cwd,str): cwd=None
    if name in ('read_file','read_text_file'):
        x=target(args.get('path') or args.get('file_path'),cwd,catalog,live=live)
        return [x] if x and x[1]=='skill_read_attempt' else []
    if name not in ('exec_command','shell_command','shell','terminal','container.exec','exec'): return []
    cmd=args.get('cmd') or args.get('command')
    if isinstance(cmd, str) and re.match(r'^\s*(?:Get-Content|gc)\s', cmd, re.I):
        match = re.fullmatch(r'([^|\n]+)\|\s*Select-Object\s+-(?:First|Skip|Last)\s+\d+\s*', cmd, re.I)
        if match:
            cmd = match[1]

    if isinstance(cmd,list) and all(isinstance(x,str) for x in cmd):
        if len(cmd)>=3 and cmd[0].split('/')[-1] in ('bash','sh','zsh') and cmd[1] in ('-c','-lc'): cmd=cmd[2]
        else: tokens=cmd; cmd=None
    if isinstance(cmd,str):
        # Reject compound commands, substitution and redirection rather than guess.
        if any(c in cmd for c in (';','|','&','\n','`','>','<','$(')): return []
        if re.match(r'^\s*(?:Get-Content|gc)\s', cmd, re.I):
            cmd = re.sub(r'(?<=["\s])(?:\$HOME|\$env:USERPROFILE)(?=[/\\])', Path.home().as_posix(), cmd, flags=re.I)
        try: tokens=shlex.split(cmd,posix=not bool(re.search(r'[A-Za-z]:\\',cmd)))
        except ValueError: return []
        tokens=[x.strip('"\'') for x in tokens]
    elif cmd is not None or 'tokens' not in locals(): return []
    if not tokens: return []
    exe=tokens[0].replace('\\','/').split('/')[-1].lower()
    exe=exe.removesuffix('.exe')
    paths=[]; expected=None
    if exe in ('cat','head','tail','sed','get-content','gc'):
        if exe=='sed' and ('-n' not in tokens or '-i' in tokens): return []
        paths=tokens[1:]; expected='skill_read_attempt'
        if exe in ('get-content','gc'):
            paths = [part.strip().strip('"\'') for token in paths for part in token.split(',')]
    elif exe in ('python','python3','py','node','bash','sh','pwsh','powershell'):
        # A direct script argument only; do not treat code passed to -c/-m as a script.
        rest=tokens[1:]
        while rest and rest[0] in ('-u','-B','-I','-3','-NoProfile','-File','-file'): rest=rest[1:]
        if not rest or rest[0].startswith('-'): return []
        paths=rest[:1]; expected='resource_attempt'
    else:
        paths=tokens[:1]; expected='resource_attempt'
    out=[]
    for p in paths:
        x=target(p,cwd,catalog,live=live)
        if x and x[1]==expected and x not in out: out.append(x)
    return out

def custom_exec_args(source):
    """Recognize a single statically spelled exec call, never evaluate JS."""
    if not isinstance(source, str):
        return None
    source = re.sub(r'^// @exec:[^\n]*\n', '', source, count=1).strip()
    literal = r'(`(?:\\.|[^`\\])*`|"(?:\\.|[^"\\])*")'
    wrap = re.fullmatch(
        r'text\(\s*await tools\.exec_command\(\s*\{\s*cmd\s*:\s*' + literal
        + r'(?:\s*,\s*workdir\s*:\s*' + literal + r')?(?:\s*,\s*(?:max_output_tokens|yield_time_ms)\s*:\s*\d+)*\s*\}\s*\)\s*\)\s*;?', source)
    if not wrap:
        return None

    def decode(value):
        if value is None:
            return None
        if value.startswith('"'):
            return json.loads(value)
        body = value[1:-1]
        if '${' in body or re.search(r'\\(?![\\nrt`"])', body):
            raise ValueError('dynamic or unsupported JS template')
        escape = {'n': '\n', 'r': '\r', 't': '\t'}
        return re.sub(r'\\(.)', lambda match: escape.get(match[1], match[1]), body)

    try:
        command = decode(wrap[1])
        args = {'cmd': command, 'workdir': decode(wrap[2])}
        if re.match(r'^\s*(?:Get-Content|gc|cat|head|tail)\s', command, re.I):
            # Capture only the first unconditional read in a static shell script.
            # A later statement's exit code cannot prove the read succeeded.
            m = re.match(r"""((?:'[^'\n]*'|"[^"\n]*"|[^'";\n])+)(?:;|\n)(?=\s*\S)""", command)
            if m and not m[1].rstrip().endswith(('|', '&', '`', '\\')):
                args['cmd'] = m[1]
                args['attempt_only'] = True
        return args
    except ValueError:
        return None


def custom_success(payload):
    output = payload.get('output')
    if not isinstance(output, list):
        return False
    results = []
    for item in output:
        if not isinstance(item, dict) or item.get('type') not in ('text', 'input_text'):
            continue
        result = json_str(item.get('text'))
        if (isinstance(result, dict) and isinstance(result.get('chunk_id'), str)
                and isinstance(result.get('output'), str) and 'exit_code' in result):
            results.append(result)
    return len(results) == 1 and success(results[0])


def success(payload):
    """Only a transport-owned integer exit code proves success."""
    return isinstance(payload,dict) and type(payload.get('exit_code')) is int and payload['exit_code']==0


def make_event(key,kind,skill,session,turn,identity,source,ts=None,model=None,effort=None,parent=None,version=None,evidence=None):
    s=digest(key,'session',session) if session else None
    t=digest(key,'turn',session,turn) if session and turn else None
    return {'event_id':digest(key,'event',source,session,turn,identity,skill,kind),'kind':kind,'skill':skill,'source':source,'session':s,'task':t,'timestamp':timestamp(ts),'model':ident(model),'reasoning_effort':effort if isinstance(effort,str) and effort in EFFORTS else None,'parent':digest(key,'session',parent) if parent else None,'subagent':True if parent else None,'skill_version':ident(version),'evidence_kind':evidence if evidence in EVIDENCE else None}

def session_events(path,key,catalog,cov):
    session=None; turn=None; cwd=None; model=None; effort=None; parent=None; pending={}
    fileid=digest(key,'file',str(path.resolve()))
    for i,r in lines(path,cov):
        kind=r.get('type'); p=r.get('payload'); ts=r.get('timestamp')
        if not isinstance(p,dict): cov['unhandled_records']+=1; continue
        if kind=='session_meta':
            version = ident(p.get('cli_version')) or 'unknown'
            cov[f'cli_version:{version}'] += 1
            date = timestamp(ts)
            if date:
                cov[f'session_month:{date[:7]}'] += 1
            session=ident(p.get('id') or p.get('session_id'))
            cwd=p.get('cwd') if isinstance(p.get('cwd'),str) else None
            model=p.get('model'); effort=p.get('reasoning_effort'); parent=ident(p.get('parent_thread_id'))
            src=p.get('source')
            if not parent and isinstance(src,dict):
                sub=src.get('subagent')
                if isinstance(sub,dict):
                    spawn=sub.get('thread_spawn')
                    if isinstance(spawn,dict): parent=ident(spawn.get('parent_thread_id'))
            continue
        if kind=='turn_context':
            turn=ident(p.get('turn_id') or p.get('id')); cwd=p.get('cwd') if isinstance(p.get('cwd'),str) else cwd
            model=p.get('model',model); effort=p.get('effort',p.get('reasoning_effort',effort)); continue
        if kind=='event_msg' and p.get('type') in ('task_started','turn_started'):
            turn=ident(p.get('turn_id')); continue
        if kind=='event_msg' and p.get('type') in ('task_complete','turn_complete','turn_aborted'):
            turn=None; continue
        if kind=='response_item' and p.get('type') in ('function_call', 'custom_tool_call'):
            callid = ident(p.get('call_id'))
            if p.get('type') == 'custom_tool_call':
                cov['custom_tool_calls'] += 1
                args = custom_exec_args(p.get('input')) if p.get('name') == 'exec' else None
                if args is None:
                    cov['unsupported_custom_calls'] += 1
                    continue
                cov['static_exec_calls'] += 1
                targets = call_targets('exec_command', args, cwd, catalog)
                if targets:
                    cov['custom_calls_with_skill_target'] += 1
            else:
                cov['function_calls'] += 1
                targets = call_targets(p.get('name'), json_str(p.get('arguments')), cwd, catalog)
            if not targets: continue
            identity=callid if callid and session else f'{fileid}:{callid or i}'
            ctx=(session,turn,ts,model,effort,parent)
            if callid and not (p.get('type')=='custom_tool_call' and args.get('attempt_only')): pending[callid]=(targets,ctx,identity)
            for skill,event in targets: yield make_event(key,event,skill,session,turn,identity,'rollout',ts,model,effort,parent)
        elif kind=='response_item' and p.get('type') in ('function_call_output','custom_tool_call_output'):
            callid=ident(p.get('call_id')); entry=pending.pop(callid,None) if callid else None
            if entry and (custom_success(p) if p.get('type')=='custom_tool_call_output' else success(p)):
                targets,(s,t,when,m,e,pa),identity=entry
                for skill,event in targets:
                    yield make_event(key,'skill_file_read' if event=='skill_read_attempt' else 'resource_executed',skill,s,t,identity,'rollout',when,m,e,pa)
        elif kind=='event_msg' and p.get('type')=='exec_command_end':
            callid=ident(p.get('call_id')); entry=pending.get(callid) if callid else None
            if entry and success(p):
                targets,(s,t,when,m,e,pa),identity=entry
                for skill,event in targets: yield make_event(key,'skill_file_read' if event=='skill_read_attempt' else 'resource_executed',skill,s,t,identity,'rollout',when,m,e,pa)
        elif kind not in ('response_item','event_msg','compacted','session_meta','turn_context'): cov['unhandled_records']+=1
        # No natural-language message or arbitrary stdout search.

def telemetry_events(path,key,catalog,cov):
    # Flat, explicitly supplied local JSONL export; unknown OTLP wrappers are counted, not guessed.
    for i,r in lines(path,cov):
        name=r.get('event.name') or r.get('event_name') or r.get('name')
        if name not in ('codex.skill_invocation','codex.skill.injected','codex.skill_discovered'):
            cov['unhandled_telemetry_records']+=1; continue
        a=r.get('attributes',{})
        if isinstance(a,list):
            a={x.get('key'):x.get('value',{}).get('stringValue') for x in a if isinstance(x,dict) and isinstance(x.get('value'),dict) and isinstance(x.get('key'),str)}
        if not isinstance(a,dict): cov['unhandled_telemetry_records']+=1; continue
        def get(*names):
            for n in names:
                if n in a: return a[n]
                if n in r: return r[n]
        skill=get('skill.name','skill_name','skill'); invocation=get('invocation_type','skill.invocation_type','skill_invocation_type')
        if not isinstance(skill,str) or skill not in catalog: cov['unknown_skill_signals']+=1; continue
        event='discovered' if name=='codex.skill_discovered' else {'explicit':'invoked_explicit','implicit':'invoked_implicit'}.get(invocation) if isinstance(invocation,str) else None
        if not event: cov['unhandled_telemetry_records']+=1; continue
        s=ident(get('conversation_id','session_id','conversation.id','thread_id')); t=ident(get('turn_id','turn.id')); ts=get('timestamp'); identity=ident(get('event_id','id')) or digest(key,'otel-row',s,t,skill,event,timestamp(ts),i if not ts else None)
        yield make_event(key,event,skill,s,t,identity,'telemetry',ts,get('model','gen_ai.request.model'),get('reasoning_effort'),ident(get('parent_thread_id')),get('skill_version'))

def manual_events(root,cov,catalog):
    p=root/'manual.jsonl'
    if not p.exists(): return []
    allowed={'event_id','kind','skill','source','session','task','timestamp','model','reasoning_effort','parent','subagent','skill_version','evidence_kind'}
    out=[]
    for _,r in lines(p,cov):
        if (set(r)==allowed and isinstance(r.get('kind'),str) and r.get('kind') in MANUAL and isinstance(r.get('skill'),str) and r.get('skill') in catalog and r.get('source')=='manual' and r.get('evidence_kind') in EVIDENCE and all(isinstance(r.get(k),str) and re.fullmatch('[0-9a-f]{32}',r[k]) for k in ('event_id','session','task')) and all(r.get(k) is None or ident(r[k]) for k in ('model','skill_version')) and (r.get('reasoning_effort') is None or isinstance(r.get('reasoning_effort'),str) and r['reasoning_effort'] in EFFORTS) and r.get('parent') is None and r.get('subagent') is None and timestamp(r.get('timestamp'))): out.append(r)
        else: cov['invalid_manual_records']+=1
    return out

def hook_events(root, cov, catalog, events):
    # Direct IDs may differ when the recorded rollout represents the outer JS call.
    # Rollout has priority for each known turn, skill and signal kind.
    observed = {(e['task'], e['skill'], e['kind']) for e in events.values()
                if e['source'] == 'rollout' and e['task']}
    ledger = root / 'hooks.jsonl'
    if not ledger.is_file() or ledger.is_symlink() or ledger.is_junction():
        return
    fields = set(make_event(b'', 'skill_read_attempt', 'fixture', None, None, 'fixture', 'hook'))
    ledger_coverage = collections.Counter()
    for _, row in lines(ledger, ledger_coverage):
        if (set(row) != fields or row['source'] != 'hook'
                or not isinstance(row['skill'], str) or row['skill'] not in catalog
                or row['kind'] not in ('skill_read_attempt','skill_file_read','resource_attempt','resource_executed')
                or any(not isinstance(row[k],str) or not re.fullmatch('[a-f0-9]{32}',row[k]) for k in ('event_id','task','session'))
                or not timestamp(row['timestamp'])
                or any(row[k] is not None for k in ('model','reasoning_effort','parent','subagent','skill_version','evidence_kind'))):
            cov['invalid_hook_records'] += 1
            continue
        if (row['task'],row['skill'],row['kind']) in observed:
            cov['hook_overlap_skipped'] += 1
        else:
            yield row


    cov.update({f'hook_ledger_{k}':v for k,v in ledger_coverage.items()})

def collect(args,root,key,catalog):
    cov=collections.Counter(); events={}; home=args.codex_home
    roots=[home/'sessions',home/'archived_sessions']; files=[]
    for d in roots:
        if not d.is_dir() or d.is_symlink(): cov['missing_session_roots']+=1; continue
        for dirpath,dirs,names in os.walk(d,followlinks=False):
            dirs[:]=[n for n in dirs if not (Path(dirpath)/n).is_symlink()]
            files.extend(Path(dirpath)/n for n in names if n.endswith(('.jsonl','.jsonl.zst')))
    cov['session_files_found']=len(files)
    def add(rows):
        for e in rows:
            if e['event_id'] in events: cov['duplicate_signals']+=1
            events[e['event_id']]=e
    for p in sorted(files): add(session_events(p,key,catalog,cov))
    for p in args.telemetry_jsonl: add(telemetry_events(p,key,catalog,cov))
    add(list(hook_events(root,cov,catalog,events)))
    add(manual_events(root,cov,catalog))
    rows=sorted(events.values(),key=lambda x:(x['timestamp'] or '',x['event_id']))
    by_skill={}
    for skill in sorted(catalog):
        group=[x for x in rows if x['skill']==skill]; counts=collections.Counter(x['kind'] for x in group)
        by_skill[skill]={'counts':dict(sorted(counts.items())),'raw_occurrences':len(group),'unique_tasks':len({x['task'] for x in group if x['task']}),'unknown_task_signals':sum(x['task'] is None for x in group),'by_source':dict(sorted(collections.Counter(x['source'] for x in group).items())),'by_model':dict(sorted(collections.Counter(x['model'] or 'unknown' for x in group).items())),'by_version':dict(sorted(collections.Counter(x['skill_version'] or 'unknown' for x in group).items())),'subagent_signals':sum(x['subagent'] is True for x in group),'last_observed':max((x['timestamp'] for x in group if x['timestamp']),default=None)}
    report={'schema_version':1,'status':'OBSERVED_SIGNALS' if rows else 'INCONCLUSIVE','coverage':dict(sorted(cov.items())),'skills':by_skill,'total_signals':len(rows),'limitations':['Observed signals are not proof of actual application or causal impact.','Unique tasks are identified session-turn pairs, not semantic tasks; child turns remain separate.','Unknown schemas, compound shell commands, missing logs and unmarked outcomes are not inferred.','Current catalog names do not establish historical versions; cross-source signals are not summed as invocation totals.','This is a rebuilt snapshot, not an archival ledger; removed source logs disappear from the next collection.']}
    source_counts = collections.Counter((row['source'],row['kind']) for row in rows)
    demand_kinds = {'skill_read_attempt','skill_file_read','resource_attempt','resource_executed','invoked_explicit','invoked_implicit','applied_confirmed','success_confirmed'}
    demand_turns = {row['task'] for row in rows if row['task'] and row['kind'] in demand_kinds}
    report['identified_demand_turns'] = len(demand_turns)
    report['by_source_kind'] = {source:dict(sorted((kind, count) for (src, kind),count in source_counts.items() if src==source)) for source in sorted({src for src,_ in source_counts})}
    for name,value in by_skill.items():
        value['identified_demand_turns'] = len({row['task'] for row in rows if row['skill']==name and row['task'] and row['kind'] in demand_kinds})
    md=['# Skill observability — local snapshot','',f"Status: {report['status']}; {len(rows)} retained signals; {len(demand_turns)} identified demand turns. Counts are conservative observations.",'','| Skill | Identified demand turns | Explicit | Implicit | Read attempted | Read completed | Script attempted | Script completed | Applied marked | Success marked | Missed marked | False-positive marked |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for n,v in sorted(by_skill.items(),key=lambda x:(-x[1]['identified_demand_turns'],x[0])):
        c=v['counts']; md.append('| '+' | '.join(map(str,[n,v['identified_demand_turns'],*(c.get(k,0) for k in ('invoked_explicit','invoked_implicit','skill_read_attempt','skill_file_read','resource_attempt','resource_executed',*MANUAL))]))+' |')
    md += ['', '## Sources and suppression', '', '| Source | Signal | Retained |', '|---|---|---:|']
    md.extend(f'| {source} | {kind} | {count} |' for (source,kind),count in sorted(source_counts.items()))
    if not source_counts:
        md.append('| No observed source | — | 0 |')
    md.extend(['', f"- Duplicate event IDs suppressed: {cov['duplicate_signals']}",
               f"- Overlapping hook signals suppressed in favor of rollout: {cov['hook_overlap_skipped']}",
               '- Overlap suppression groups by identified turn, skill and signal kind. It can hide distinct accesses.'])
    md+=['','## Coverage',*[f'- {k}: {v}' for k,v in sorted(cov.items())],'','## Limitations',*['- '+v for v in report['limitations']]]
    atomic(root/'usage.jsonl',jsonl(rows));atomic(root/'summary.json',json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n');atomic(root/'summary.md','\n'.join(md)+'\n')
    print(json.dumps({'status':report['status'],'total_signals':len(rows),'coverage':report['coverage']}))
    return 0 if rows else 3

def mark(args,root,key,catalog):
    if args.skill not in catalog: raise ValueError('Unknown skill')
    s,t=ident(args.session),ident(args.turn)
    if not s or not t: raise ValueError('Use actual opaque session and turn identifiers, no free text')
    if args.model and not ident(args.model) or args.skill_version and not ident(args.skill_version): raise ValueError('Invalid metadata token')
    e=make_event(key,args.kind,args.skill,s,t,'manual','manual',dt.datetime.now(dt.timezone.utc).isoformat(),args.model,args.effort,version=args.skill_version,evidence=args.evidence)
    p=root/'manual.jsonl';cov=collections.Counter(); rows=manual_events(root,cov,catalog)
    if cov['invalid_manual_records'] or cov['malformed_lines'] or cov['unreadable_files'] or cov['oversized_lines']: raise ValueError('Manual ledger damaged or contains unknown skill; preserve and inspect it before writing')
    if not any(x['event_id']==e['event_id'] for x in rows): rows.append(e);atomic(p,jsonl(rows))
    print(json.dumps({'status':'RECORDED','event_id':e['event_id']})); return 0

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    for name in ('collect','mark'):
        q=sub.add_parser(name);q.add_argument('--skills-root',type=Path,required=True);q.add_argument('--codex-home',type=Path,default=Path(os.environ.get('CODEX_HOME',Path.home()/'.codex')));q.add_argument('--output-dir',type=Path);q.add_argument('--project-skills-root',type=project_root,action='append',default=[])
        if name=='collect': q.add_argument('--telemetry-jsonl',type=Path,action='append',default=[])
        else:
            q.add_argument('--skill',required=True);q.add_argument('--kind',choices=MANUAL,required=True);q.add_argument('--session',required=True);q.add_argument('--turn',required=True);q.add_argument('--evidence',choices=EVIDENCE,required=True);q.add_argument('--model');q.add_argument('--effort',choices=sorted(EFFORTS));q.add_argument('--skill-version')
    a=p.parse_args();a.codex_home=a.codex_home.expanduser();root=(a.output_dir or a.codex_home/'skill-analytics').expanduser()
    try:
        catalog=skill_catalog(a.skills_root.expanduser(), a.project_skills_root)
        with store(root) as key: return collect(a,root,key,catalog) if a.command=='collect' else mark(a,root,key,catalog)
    except (OSError,ValueError,TypeError) as e:
        print(json.dumps({'status':'ERROR','error_type':type(e).__name__}),file=sys.stderr); return 2
if __name__=='__main__': raise SystemExit(main())
