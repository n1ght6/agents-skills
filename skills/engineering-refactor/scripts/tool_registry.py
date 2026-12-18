#!/usr/bin/env python3
"""Local no-network registry for an already installed and reviewed Dryer."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REGISTRY = Path(__file__).resolve().parents[1] / 'references' / 'tool-locations.local.json'
COMMIT = re.compile(r'^[0-9a-f]{40}$')

def load():
    if not REGISTRY.is_file():
        return {'schema_version':1,'tools':{}}
    data = json.loads(REGISTRY.read_text(encoding='utf-8'))
    if data.get('schema_version') != 1 or not isinstance(data.get('tools'), dict):
        raise ValueError('Unexpected registry schema')
    return data

def check(entry):
    try:
        path=Path(entry['path']).expanduser().resolve(strict=True)
        command=Path(entry['command']).expanduser().resolve(strict=True)
        revision=entry['revision']
        if not path.is_dir() or not command.is_file() or not COMMIT.fullmatch(revision):
            return False,'bad path, executable or revision'
        if not command.is_relative_to(path):
            return False,'entrypoint outside pinned installation'
        got=subprocess.run(['git','-C',str(path),'rev-parse','HEAD'],capture_output=True,text=True,timeout=5,check=True).stdout.strip()
        if got.lower()!=revision:
            return False,'revision mismatch'
        return True,'verified file locations and checkout revision (not runtime security)'
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as err:
        return False,str(err)

def store(data):
    if REGISTRY.is_symlink():
        raise ValueError('Refusing symlink registry')
    REGISTRY.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.tool-registry-',suffix='.json',dir=REGISTRY.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as stream:
            json.dump(data,stream,ensure_ascii=False,indent=2)
            stream.write('\n')
        os.replace(tmp,REGISTRY)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='command',required=True)
    sub.add_parser('status')
    reg=sub.add_parser('register-dryer')
    reg.add_argument('--path',required=True)
    reg.add_argument('--revision',required=True)
    reg.add_argument('--entrypoint',required=True)
    args=ap.parse_args(argv)
    data=load()
    if args.command=='status':
        entry=data['tools'].get('dryer')
        if not entry:
            print('Dryer: unregistered')
            return 0
        good,msg=check(entry)
        print(json.dumps({'tool':'dryer','registered':True,'valid':good,'reason':msg,'path':entry.get('path'),'entrypoint':entry.get('command'),'revision':entry.get('revision')},indent=2))
        return 0 if good else 2
    revision=args.revision.lower()
    if not COMMIT.fullmatch(revision):
        ap.error('full 40-character Git commit SHA required')
    item={'path':str(Path(args.path).expanduser().resolve()),'command':str(Path(args.entrypoint).expanduser().resolve()),'revision':revision}
    good,msg=check(item)
    if not good:
        ap.error('refusing unverified location: '+msg)
    data['tools']['dryer']=item
    store(data)
    print('Dryer location registered. Safety review/authorization remain required.')
    return 0

if __name__=='__main__':
    try: raise SystemExit(main())
    except (OSError,ValueError,json.JSONDecodeError) as err:
        print('registry error:',str(err),file=sys.stderr)
        raise SystemExit(2)
