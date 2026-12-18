#!/usr/bin/env python3
"""Local, stdlib-only curated pattern registry; no network or AI authorship scoring."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile

LIBRARY=Path(__file__).resolve().parents[1] / 'data' / 'pattern-library.json'
GENRES={'general','academic','technical','legal','marketing','social','news','fiction'}
STATES={'proposed','confirmed','retired'}
ORIGINS={'owner-feedback','editor-observation'}
FIELDS={'id','phrase','problem','guidance','exceptions','genres','status','origin','note'}

def validate(data):
    if not isinstance(data,dict) or data.get('schema_version')!=1 or not isinstance(data.get('entries'),list):
        raise ValueError('Invalid library schema')
    seen_ids=set()
    for n,item in enumerate(data['entries']):
        if not isinstance(item,dict) or not FIELDS.issubset(item):
            raise ValueError(f'Entry {n}: missing required field')
        if not re.fullmatch(r'USR-\d{4,}',item['id']) or item['id'] in seen_ids:
            raise ValueError(f'Entry {n}: bad/duplicate id')
        seen_ids.add(item['id'])
        for field in ('phrase','problem','guidance','exceptions','note'):
            if not isinstance(item[field],str) or len(item[field])>800:
                raise ValueError(f'Entry {n}: invalid {field}')
        if len(item['phrase'].strip()) < 4 or not item['problem'].strip() or not item['guidance'].strip() or not item['exceptions'].strip():
            raise ValueError(f'Entry {n}: missing meaningful phrase/problem/guidance/exceptions')
        if item['status'] not in STATES or item['origin'] not in ORIGINS:
            raise ValueError(f'Entry {n}: invalid status/origin')
        if not isinstance(item['genres'],list) or not item['genres'] or not set(item['genres']).issubset(GENRES):
            raise ValueError(f'Entry {n}: invalid genres')
    return data

def load():
    if not LIBRARY.is_file():
        raise ValueError('Missing data/pattern-library.json')
    return validate(json.loads(LIBRARY.read_text(encoding='utf-8')))

def write(data):
    validate(data)
    if LIBRARY.is_symlink():
        raise ValueError('Refusing to overwrite symlink')
    fd,temp=tempfile.mkstemp(prefix='.pattern-library-',suffix='.json',dir=LIBRARY.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as stream:
            json.dump(data,stream,ensure_ascii=False,indent=2)
            stream.write('\n')
        os.replace(temp,LIBRARY)
    finally:
        if os.path.exists(temp): os.unlink(temp)

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='action',required=True)
    sub.add_parser('validate')
    view=sub.add_parser('list')
    view.add_argument('--status',choices=sorted(STATES))
    add=sub.add_parser('add')
    for key in ('phrase','problem','guidance','exceptions'):
        add.add_argument('--'+key,required=True)
    add.add_argument('--genres',choices=sorted(GENRES),nargs='+',default=['general'])
    add.add_argument('--origin',choices=sorted(ORIGINS),default='editor-observation')
    add.add_argument('--note',default='')
    approve=sub.add_parser('approve');approve.add_argument('id')
    retire=sub.add_parser('retire');retire.add_argument('id');retire.add_argument('--reason',required=True)
    args=parser.parse_args(argv)
    data=load()
    entries=data['entries']
    if args.action=='validate':
        print(f'Valid library: {len(entries)} entries');return 0
    if args.action=='list':
        print(json.dumps([v for v in entries if args.status is None or v['status']==args.status],ensure_ascii=False,indent=2));return 0
    if args.action=='add':
        key=args.phrase.strip().casefold()
        if any(item['phrase'].strip().casefold()==key and set(item['genres'])&set(args.genres) and item['status']!='retired' for item in entries):
            raise ValueError('Overlapping active/proposed phrase already present')
        next_num=1+max([int(item['id'].split('-')[1]) for item in entries] or [0])
        item={'id':f'USR-{next_num:04d}', 'phrase':args.phrase.strip(),
              'problem':args.problem.strip(), 'guidance':args.guidance.strip(),
              'exceptions':args.exceptions.strip(), 'genres':sorted(set(args.genres)),
              'status':'proposed', 'origin':args.origin, 'note':args.note.strip()}
        entries.append(item);write(data)
        print(f'Created proposed {item["id"]}; not used until explicitly approved.')
        return 0
    item=next((e for e in entries if e['id']==args.id),None)
    if item is None:raise ValueError('No such ID')
    if args.action=='approve':
        if item['status']!='proposed':raise ValueError('Only proposed entries can be confirmed')
        item['status']='confirmed'
        print(f'Confirmed {args.id}; manual applicability checks still required.')
    elif args.action=='retire':
        if item['status']=='retired':raise ValueError('Already retired')
        item['status']='retired'
        item['note']=(('Retired: '+args.reason.strip())[:800])
        print(f'Retired {args.id}')
    write(data);return 0

if __name__=='__main__':
    try: raise SystemExit(main())
    except (OSError,ValueError,json.JSONDecodeError) as err:
        print('pattern library error:',str(err),file=sys.stderr)
        raise SystemExit(2)
