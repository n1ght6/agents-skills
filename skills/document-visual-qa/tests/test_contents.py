
"""Offline fixtures, no PDF dependency."""
from pathlib import Path
import runpy

check = runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/inspect_docx.py'))['check_contents']
toc = 'Содержание\nМетодика .... 2\nИтог . . . 3'
pages = ['Обложка', toc, 'Методика\nтекст\n2', '3\nИтог']
assert check(pages,{2})['status']=='MATCHED_CANDIDATES'
bad = check(pages[:-1]+['Итог\n4'],{2})
assert bad['status']=='REVIEW' and bad['issues'][0]['printed']==4
for extra in ['Итог\nIV', 'Итог\n', '2\nИтог\n3', '']:
    assert check(pages[:-1]+[extra],{2})['status']=='INCONCLUSIVE'
assert check(pages+['Итог\n9'],{2})['checked']==1
assert check(['Тема .... 1'],{1})['status']=='INCONCLUSIVE'
assert check(['Глава 1'],{1})['entries']==0
print('PASS contents')
