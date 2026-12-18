
"""Only synthetic local samples."""
from pathlib import Path
import runpy

rhythm = runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/scan.py'))['rhythm']
assert rhythm('')['paragraph_words']['mean'] is None
assert rhythm('Один пример.')['sentence_words']['sd'] is None
text = 'Однако это измерение. Однако это всегда важно.'
result = rhythm(text+'\n\n'+'~~~\nОднако код.\n~~~')
assert result['opening_counts']=={'однако':2} and result['paragraph_words']['count']==1
assert result['candidates']['categorical']==1 and result['candidates']['repeated_openings']==1
assert 'измерение' not in str(result)
assert rhythm('\n\n'.join([text]*9))['omitted']==4
assert rhythm('Однако же. Иначе нельзя.')['sentence_words']['sd']==0
print('PASS rhythm')
