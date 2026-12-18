#!/usr/bin/env python3
"""Read-only catalog retrieval; Python standard library, no network."""
import argparse, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'assets/styles.json').read_text(encoding='utf-8'))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('query',nargs='*',help='Russian or English keywords or exact ID')
    p.add_argument('--id',help='Retrieve one full record')
    p.add_argument('--limit',type=int,default=5)
    p.add_argument('--list',action='store_true',help='Compact index')
    args=p.parse_args()
    if args.id:
        match=next((x for x in DATA if x['id']==args.id),None)
        if match is None: p.error('Unknown ID: '+args.id)
        print(json.dumps(match,ensure_ascii=False,indent=2)); return
    terms=re.findall(r'[\w-]+',' '.join(args.query).casefold())
    aliases={'науч':'research','исслед':'research','сравн':'comparison','техничес':'technical','график':'data','диаграм':'diagram','презентац':'','архитект':'architecture','минимал':'minimal','бизнес':'business','облож':'opening','итог':'closing','результат':'results','процесс':'process','обучен':'training','данн':'data','лекц':'education','эксперимент':'research'}
    terms=[next((v for k,v in aliases.items() if t.startswith(k)),t) for t in terms]
    terms=[t for t in terms if t]
    def score(x):
        tags=' '.join(x['tags']).casefold()
        full=(x['name']+' '+x['id']+' '+x['composition']).casefold()
        return sum(4*(t in tags)+2*(t in full)+5*(t==x['id']) for t in terms)
    matches=sorted(DATA,key=score,reverse=True)
    if terms: matches=[x for x in matches if score(x)>0]
    if not args.list: matches=matches[:max(1,args.limit)]
    for x in matches: print(x['id']+' | '+x['name']+' | '+', '.join(x['tags'])+' | '+x['composition'])
    if not matches: print('No matches. Use --list or broader terms.')
if __name__=='__main__': main()
