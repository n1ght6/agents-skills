import collections,json,runpy,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=runpy.run_path(str(root/'scripts/skill_observability.py'))
with tempfile.TemporaryDirectory() as d:
 d=Path(d); a=d/'global'; b=d/'project'
 for p in (a,b):
  (p/'demo').mkdir(parents=True);(p/'demo/SKILL.md').touch()
 catalog=f['skill_catalog'](a,[('example',b),('duplicate',b)])
 cmd='Get-Content -LiteralPath "'+(b/'demo/SKILL.md').as_posix()+'" -TotalCount 6'
 source='text(await tools.exec_command({cmd: '+json.dumps(cmd)+'}))'
 out={'chunk_id':'fixture','exit_code':0,'wall_time_seconds':0.1,'output':'fixture','original_token_count':1}
 def rollout(kind, **fields):return {'type':kind,'timestamp':'2026-12-11T00:00:00Z','payload':fields}
 rows=[
  rollout('session_meta',id='fixture-session',cwd=str(d),cli_version='0.174.0-alpha.17',source={'subagent':{'thread_spawn':{'parent_thread_id':'fixture-parent'}}}),
  rollout('turn_context',turn_id='fixture-turn'),
  rollout('response_item',type='custom_tool_call',name='exec',input=source,call_id='fixture-call',status='completed',internal_chat_message_metadata_passthrough={}),
  rollout('response_item',type='custom_tool_call_output',call_id='fixture-call',output=[{'type':'input_text','text':'Script completed'},{'type':'input_text','text':json.dumps(out)}]),
 ]
 log=d/'fixture.jsonl'
 def events():
  log.write_text('\n'.join(map(json.dumps,rows)),encoding='utf-8')
  return list(f['session_events'](log,b'fixture-secret',catalog,collections.Counter()))
 signals=events()
 assert [(x['skill'],x['kind']) for x in signals]==[('example/demo','skill_read_attempt'),('example/demo','skill_file_read')]
 assert all(x['task'] and x['subagent'] for x in signals)
 assert [x['event_id'] for x in signals]==[x['event_id'] for x in events()]
 out['exit_code']=1
 rows[-1]['payload']['output'][1]['text']=json.dumps(out)
 assert [x['kind'] for x in events()]==['skill_read_attempt']
 assert not f['custom_exec_args']('if(false){'+source+'}')
 assert not f['custom_exec_args']('text("'+source+'")')
 assert f['target']('/mnt/c/Users/test/.codex/skills/demo/SKILL.md',None,catalog) is None
 known = (Path.home()/'.agents/skills/demo/SKILL.md').as_posix()
 assert f['target'](known,None,catalog)==('demo','skill_read_attempt')
 assert f['target'](known,None,catalog,live=True) is None
 assert not f['success']({'output':'Process exited with code 0\nOutput:\nfixture'})
 assert not f['success']({'exit_code':False})
 assert f['success']({'exit_code':0})
print('PASS: observed custom call/result schema, scoped identity, turn/subagent, dedup, failed exit, mention rejection and WSL drive alias')
