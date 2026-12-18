#!/usr/bin/env python3
"""Check explicit normalized geometry manifests, not actual PPTX/HTML rendering."""
import argparse, json, math, sys
from pathlib import Path
from itertools import combinations

def inspect(slides):
    issues=[]
    for i,slide in enumerate(slides,1):
        name=slide.get('id',str(i)); boxes=slide['slots']; seen=set(); valid=[]
        allowed={frozenset(pair) for pair in slide.get('allowed_overlaps',[])}
        for b in boxes:
            role=b['role']; vals=[b[k] for k in ('x','y','w','h')]
            if role in seen: issues.append((name,'duplicate role',role))
            seen.add(role)
            if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in vals):
                issues.append((name,'nonfinite geometry',role)); continue
            x,y,w,h=vals
            if x<0 or y<0 or w<=0 or h<=0 or x+w>100.0001 or y+h>100.0001: issues.append((name,'out of bounds',role))
            valid.append(b)
        for a,b in combinations(valid,2):
            if frozenset((a['role'],b['role'])) in allowed: continue
            ox=min(a['x']+a['w'],b['x']+b['w'])-max(a['x'],b['x'])
            oy=min(a['y']+a['h'],b['y']+b['h'])-max(a['y'],b['y'])
            if ox>0.0001 and oy>0.0001: issues.append((name,'unexpected overlap',a['role']+' / '+b['role']))
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest',type=Path);args=p.parse_args()
    try:
        obj=json.loads(args.manifest.read_text(encoding='utf-8'));slides=obj['slides'] if isinstance(obj,dict) else obj
        issues=inspect(slides)
    except (OSError,ValueError,TypeError,KeyError) as e: print('Invalid manifest:',e,file=sys.stderr);return 2
    for item in issues: print(' | '.join(item))
    print(f'{len(slides)} slide(s), {len(issues)} geometry finding(s). No rendered or aesthetic verification performed.')
    return 1 if issues else 3 if not slides or any(not s['slots'] for s in slides) else 0
if __name__=='__main__':raise SystemExit(main())
