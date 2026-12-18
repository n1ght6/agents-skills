#!/usr/bin/env python3
"""Bounded read-only Git tracked-path inventory; does not read file contents."""
import argparse,json,subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('--limit',type=int,default=200);a=p.parse_args()
if not 1<=a.limit<=10000:p.error('limit 1..10000')
def git(*args):return subprocess.check_output(['git','-C',str(a.root.resolve()),*args],timeout=30)
paths=git('ls-files','-z').decode('utf-8',errors='replace').split('\0');paths=[s for s in paths if s];rev=git('rev-parse','HEAD').decode().strip()
print(json.dumps({'revision':rev,'paths':paths[:a.limit],'total':len(paths),'truncated':len(paths)>a.limit,'scope':'tracked paths relative to supplied root; not content freshness'},ensure_ascii=False,indent=2))
