#!/usr/bin/env python3
"""Read-only normalized YOLO four-corner audit. Rectangle mode requires real image dimensions."""
import argparse,json,math,csv
from pathlib import Path

def check(line,classes=None,eps=1e-10,size=None,tol=.03):
    parts=line.split();issues=[]
    if len(parts)!=9:return ['expected 9 tokens']
    try: c=int(parts[0]);v=list(map(float,parts[1:]))
    except ValueError:return ['invalid numeric field']
    if c<0 or (classes is not None and c>=classes):issues.append('class outside range')
    if not all(math.isfinite(x) for x in v):return issues+['nonfinite coordinate']
    if any(x<0 or x>1 for x in v):issues.append('coordinate outside [0,1]')
    p=list(zip(v[::2],v[1::2]));cross=[]
    for i in range(4):
        a,b,d=p[i],p[(i+1)%4],p[(i+2)%4];cross.append((b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]))
    if len(set(p))<4:issues.append('duplicate vertex')
    if not (all(x>eps for x in cross) or all(x< -eps for x in cross)):issues.append('degenerate/nonconvex or incorrect vertex order')
    if size and not issues:
        p=[(x*size[0],y*size[1]) for x,y in p]; e=[(p[(i+1)%4][0]-p[i][0],p[(i+1)%4][1]-p[i][1]) for i in range(4)];l=[math.hypot(*v) for v in e]
        if min(l)<=0 or any(abs(sum(x*y for x,y in zip(e[i],e[(i+1)%4])))/(l[i]*l[(i+1)%4])>tol for i in range(4)):issues.append('nonorthogonal edges in pixel coordinates')
        if any(abs(l[i]-l[i+2])/max(l[i],l[i+2])>tol for i in range(2)):issues.append('opposite edge length mismatch')
    return issues

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('labels',type=Path);a.add_argument('--classes',type=int);a.add_argument('--mode',choices=['polygon','rectangle','dataset'],default='polygon');a.add_argument('--size',nargs=2,type=int,metavar=('WIDTH','HEIGHT'));a.add_argument('--manifest',type=Path,help='CSV label,width,height; relative label paths, one row per expected image');a.add_argument('--tolerance',type=float,default=.03);a.add_argument('--allow-all-empty',action='store_true');x=a.parse_args()
    try:
        if x.classes is not None and x.classes<1:raise ValueError('classes must be positive')
        if not 0<x.tolerance<1:raise ValueError('invalid tolerance')
        if x.labels.is_symlink() or not x.labels.exists():raise ValueError('invalid label path')
        if x.size and min(x.size)<=0:raise ValueError('positive dimensions required')
        if x.mode=='dataset' and not x.manifest:raise ValueError('dataset mode requires manifest')
        if x.mode=='rectangle' and not (x.size or x.manifest):raise ValueError('rectangle mode requires --size or --manifest')
        base=x.labels if x.labels.is_dir() else x.labels.parent; paths=[x.labels] if x.labels.is_file() else sorted(x.labels.rglob('*.txt'));sizes={};findings=[];count=files=empty=0;skipped=[];unknown=[]
        if x.manifest:
            with x.manifest.open(encoding='utf-8-sig',newline='') as f:
                for r in csv.DictReader(f,strict=True):
                    name=r['label'].replace('\\','/');p=Path(name)
                    if p.is_absolute() or '..' in p.parts or name in sizes:raise ValueError('unsafe or duplicate label path')
                    size=(int(r['width']),int(r['height']))
                    if min(size)<=0:raise ValueError('invalid dimensions')
                    sizes[name]=size
            if not sizes:raise ValueError('empty manifest')
        actual=set()
        for p in paths:
            rel=p.relative_to(base).as_posix()
            if p.is_symlink() or not p.is_file():skipped.append(rel);continue
            actual.add(rel);files+=1;lines=[(i,line) for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1) if line.strip()];empty+=not lines
            size=(sizes.get(rel) or x.size) if x.mode!='polygon' else None
            if x.mode=='rectangle' and not size:unknown.append(rel)
            for i,line in lines:
                count+=1
                for issue in check(line,x.classes,size=size,tol=x.tolerance):findings.append({'path':rel,'line':i,'issue':issue})
        if x.mode=='dataset':
            findings += [{'path':p,'issue':'missing label file (manifest expects it)'} for p in sorted(set(sizes)-actual)]
            findings += [{'path':p,'issue':'unexpected label file'} for p in sorted(actual-set(sizes))]
        status='FINDINGS' if findings else 'INCONCLUSIVE' if not files or skipped or unknown or (not count and not x.allow_all_empty) else 'PASS'
        result={'status':status,'mode':x.mode,'files':files,'labels':count,'empty_files':empty,'skipped':skipped,'missing_dimensions':unknown,'findings':findings,'limitations':'Checks only declared format and supplied dimensions/manifest; no image decoding, semantic accuracy or class-name validation. Empty files may be valid negatives.'}
    except (OSError,ValueError,KeyError,TypeError,csv.Error) as e:result={'status':'ERROR','error':str(e)}
    print(json.dumps(result,ensure_ascii=False,indent=2));return {'PASS':0,'FINDINGS':1,'ERROR':2,'INCONCLUSIVE':3}[result['status']]
if __name__=='__main__':raise SystemExit(main())
