import json,runpy,tempfile,datetime
from pathlib import Path
root=Path(__file__).resolve().parents[2]
f=runpy.run_path(str(root/'engineering-lessons/scripts/lessons.py'))
record=dict(id='fixture',domain='skills',category='metadata',scope='project',status='verified',trigger=['yaml'],failure='wrong encoding',correction='use UTF-8',evidence=['fixture'],verification='checked',exceptions=[],applicability={'project_id':'second-project'},last_verified=datetime.date.today().isoformat())
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'different-project-notes.md'
 rows=[record,dict(record,id='draft',status='proposed'),dict(record,id='no-evidence',evidence=[]),dict(record,id='disputed',status='disputed')]
 p.write_text('# Project notes\n\n'+''.join('```engineering-lesson\n'+json.dumps(r)+'\n```\n\n' for r in rows)+'```json\n{}\n```',encoding='utf-8')
 loaded=f['load'](p)
 assert len(loaded)==4
 assert [r['id'] for r in loaded if f['active'](r,{'project_id':'second-project'},365)]==['fixture']
 assert not any(f['active'](r,{'project_id':'example'},365) for r in loaded)
print('PASS: another Markdown document, scoped verified-only retrieval and ignored ordinary fences')
