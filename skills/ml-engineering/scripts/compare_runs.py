#!/usr/bin/env python3
"""Compare exported JSON run dictionaries; no MLflow server access or experiment launch."""
import argparse,json,math,sys
from pathlib import Path

def flatten(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():yield from flatten(v,p+'/'+k.replace('~','~0').replace('/','~1'))
    else:yield p,x

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('baseline',type=Path);a.add_argument('candidate',type=Path);a.add_argument('--control',action='append',default=[],help='required JSON pointer, e.g. /params/dataset_version');x=a.parse_args()
    try:
        b,c=[json.loads(p.read_text(),parse_constant=lambda k: (_ for _ in ()).throw(ValueError(k))) for p in (x.baseline,x.candidate)]
        if not all(isinstance(z,dict) and z for z in (b,c)):raise ValueError('nonempty JSON objects required')
        b,c=dict(flatten(b)),dict(flatten(c));diff=[]
        for k in sorted(b.keys()|c.keys()):
            if k not in b or k not in c or b[k]!=c[k] or type(b[k])!=type(c[k]):diff.append({'path':k,'baseline':b.get(k),'candidate':c.get(k),'present':[k in b,k in c]})
        missing=[k for k in x.control if k not in b or k not in c];changed=[k for k in x.control if k in b and k in c and (b[k]!=c[k] or type(b[k])!=type(c[k]))];status='FINDINGS' if changed else 'INCONCLUSIVE' if missing or not x.control else 'PASS'
        print(json.dumps({'status':status,'control_missing':missing,'control_changed':changed,'differences':diff,'limitations':'Only declared exported fields compared; not statistical evidence or run provenance.'},indent=2));return {'PASS':0,'FINDINGS':1,'INCONCLUSIVE':3}[status]
    except (OSError,ValueError,TypeError) as e:print(json.dumps({'status':'ERROR','error':str(e)}));return 2
if __name__=='__main__':sys.exit(main())
