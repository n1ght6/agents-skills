#!/usr/bin/env python3
"""Offline structural lint. Semantic conflicts and behavior require review, not regex claims."""
import argparse,json,re,sys
from urllib.parse import unquote
from pathlib import Path

def lint(root, extra_roots=()):
    p=root/'DOMAIN_ROUTING.json';p=p if p.exists() else root/'skill-maintenance/assets/DOMAIN_ROUTING.json';r=json.loads(p.read_text(encoding='utf-8'));owners=set(r['owners']);private=set(r['private']);names=owners|private;issues=[];warnings=[]
    def issue(msg):issues.append(msg)
    if owners&private or set(r['implicit'])!=owners or set(sum(r['owners'].values(),[]))|set(r['shared'])!=private:issue('invalid owner/private partition')
    mirror=root/'skill-maintenance/assets/DOMAIN_ROUTING.json'
    if (root/'DOMAIN_ROUTING.json').exists() and (not mirror.exists() or mirror.read_bytes()!=p.read_bytes()):issue('routing mirror stale')
    pairs=set()
    for e in r['edges']:
        f,t,k=e['from'],e['to'],e['type'];pairs.add((f,t,k))
        if f not in names or t not in names or f==t or k not in {'requires','optional','verifies','alternative','conflicts_with','fallback'} or not e.get('when'):issue(f'invalid edge {e}')
        if f in owners and t in owners and e.get('mode')!='reference-only' and k in {'requires','optional'}:issue(f'nested owner {f}->{t}')
    for f,ms in r['owners'].items():
        for t in ms:
            if (f,t,'optional') not in pairs:issue(f'missing edge {f}->{t}')
    required={n:[] for n in names}
    for f,t,k in pairs:
        if k=='requires' and f in names and t in names:required[f].append(t)
    def visit(n,stack):
        if n in stack:issue('required cycle: '+' -> '.join(stack+[n]));return
        for m in required[n]:visit(m,stack+[n])
    for n in names:visit(n,[])
    for n in sorted(names):
        path=root/n/'SKILL.md';meta=root/n/'agents/openai.yaml'
        if not path.is_file() or not meta.is_file():issue(f'missing {n}');continue
        s=path.read_text(encoding='utf-8');header=s.split('---',2)
        if len(header)!=3 or not re.search(r'^name:\s*'+re.escape(n)+r'\s*$',header[1],re.M) or not re.search(r'^description:\s*\S',header[1],re.M):issue(f'bad frontmatter {n}')
        m=re.search(r'allow_implicit_invocation:\s*(true|false)',meta.read_text(encoding='utf-8'))
        if not m or (m.group(1)=='true')!=(n in owners):issue(f'activation mismatch {n}')
        if len(s)>16000:warnings.append(f'long entry {n}: {len(s)} chars; inspect for progressive disclosure')
        if n in private and 'Own the task, not every possible method' in s:issue(f'owner language in private {n}')
    checked = 0
    visited = set()
    for skill_root in (root, *extra_roots):
        for folder in sorted(skill_root.iterdir()):
            if folder.name.startswith('.') or not (folder/'SKILL.md').is_file():
                continue
            folder = folder.resolve()
            if folder in visited:
                continue
            visited.add(folder); checked += 1
            header = (folder/'SKILL.md').read_text(encoding='utf-8-sig').split('---',2)
            if len(header)!=3 or not re.search(r'^name:\s*'+re.escape(folder.name)+r'\s*$',header[1],re.M) or not re.search(r'^description:\s*\S',header[1],re.M):
                issue(f'bad frontmatter {folder.name}')
            for metadata in sorted((folder/'agents').glob('*.yaml')):
                try:
                    metadata.read_text(encoding='utf-8')
                except UnicodeDecodeError:
                    issue(f'invalid UTF-8 YAML {folder.name}/{metadata.name}')
            for md in folder.rglob('*.md'):
                body = md.read_text(encoding='utf-8-sig')
                body = re.sub(r'(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*(?:\n|$)', '', body)
                for target in re.findall(r'(?<!\\)\]\(<?([^\s<>()]+)>?(?:\s+"[^"]*")?\)',body):
                    rel = unquote(target.split('#',1)[0])
                    if rel and not re.match(r'^[a-zA-Z][\w+.-]*:|^[/\\]',rel) and not (md.parent/rel).exists():
                        issue(f'broken link {folder.name}/{md.relative_to(folder).as_posix()}: {target}')
    for x in r.get('routing_examples',[]):
        if x.get('owner') not in owners or not x.get('request'):issue('invalid routing example')
    return {'status':'FINDINGS' if issues else 'PASS','skills_checked':checked,'findings':issues,'warnings':warnings,'limitations':'Structural checks only. Routing examples are expected labels, not observed LLM predictions; no semantic conflict or security proof.'}
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('root',type=Path);a.add_argument('--extra-root',type=Path,action='append',default=[]);x=a.parse_args()
    try:r=lint(x.root,x.extra_root);print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(int(bool(r['findings'])))
    except (OSError,ValueError,KeyError,TypeError) as e:print(json.dumps({'status':'ERROR','error':str(e)}));sys.exit(2)
