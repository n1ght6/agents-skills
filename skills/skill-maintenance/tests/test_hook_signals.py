import collections
import concurrent.futures
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

root = Path(__file__).resolve().parents[1]
collector = root/'scripts/skill_observability.py'
hook = root/'scripts/skill_observability_hook.py'
obs = runpy.run_path(str(collector))

with tempfile.TemporaryDirectory() as directory:
    home = Path(directory)
    global_root, project_root = home/'global', home/'project'
    for folder in (global_root, project_root):
        (folder/'demo/scripts').mkdir(parents=True)
        (folder/'demo/SKILL.md').touch()
        (folder/'demo/scripts/demo.py').touch()
    catalog = obs['skill_catalog'](global_root, [('example',project_root)])
    store = home/'skill-analytics'
    store.mkdir()
    key = b'a'*32
    (store/'key').write_text(key.hex(), encoding='ascii')
    args = ['--codex-home',str(home),'--skills-root',str(global_root),
            '--project-skills-root',f'example={project_root}',
            '--project-skills-root',f'offline={home/"missing-root"}']

    def call(payload, script=hook):
        proc = subprocess.run([sys.executable,'-I','-B',str(script),*args],
                              input=payload,text=True,capture_output=True,check=True)
        assert not proc.stdout and not proc.stderr

    def send(**changes):
        call(json.dumps({**payload,**changes}))

    path = (project_root/'demo/SKILL.md').as_posix()
    payload = {'hook_event_name':'PreToolUse','tool_name':'Bash','tool_use_id':'nested',
               'turn_id':'turn','session_id':'session','cwd':str(home),
               'tool_input':{'command':f"Get-Content -LiteralPath '{path}' -TotalCount 6"}}
    send()
    send()
    send(hook_event_name='PostToolUse',tool_response='Process exited with code 0\nOutput:\nprivate')
    send(tool_input={'command':f'cat "{home}/unrelated/.codex/skills/demo/SKILL.md"'})
    call('not-json')
    isolated = home/'broken-import'
    isolated.mkdir()
    shutil.copy2(hook,isolated/hook.name)
    (isolated/'skill_observability.py').write_text('raise RuntimeError("private")',encoding='utf-8')
    call(json.dumps(payload),isolated/hook.name)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda i: send(tool_use_id=f'parallel-{i}'),range(24)))
    send(tool_use_id='global',turn_id='another-turn',
         tool_input={'command':f'python "{global_root/"demo/scripts/demo.py"}"'})
    raw = (store/'hooks.jsonl').read_text(encoding='utf-8')
    assert all(value not in raw for value in ('private','Get-Content',path))
    rows = [json.loads(line) for line in raw.splitlines()]
    assert len(rows)==27 and len({row['event_id'] for row in rows})==26
    assert {row['kind'] for row in rows}=={'skill_read_attempt','resource_attempt'}
    rollout = obs['make_event'](key,'skill_read_attempt','example/demo','session','turn','outer','rollout')
    coverage = collections.Counter()
    filtered = list(obs['hook_events'](store,coverage,catalog,{rollout['event_id']:rollout}))
    assert [row['kind'] for row in filtered]==['resource_attempt']
    assert coverage['hook_overlap_skipped']==26
    obs['collect'](SimpleNamespace(codex_home=home,telemetry_jsonl=[]),store,key,catalog)
    summary = (store/'summary.md').read_text(encoding='utf-8')
    assert 'Identified demand turns' in summary and '| hook | resource_attempt | 1 |' in summary
    assert 'Duplicate event IDs suppressed: 1' in summary and 'Script attempted' in summary
    (store/'key').unlink()
    send(tool_use_id='no-key')
    assert (store/'hooks.jsonl').read_text(encoding='utf-8')==raw

print('PASS: passive ledger, 24 parallel writes, missing project and key, invalid input, import failure, exact scopes and conservative summary.')
