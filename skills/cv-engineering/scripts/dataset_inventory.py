#!/usr/bin/env python3
"""Read-only image/label pairing and exact duplicate candidates, no deletion or pixel inference."""
import argparse,hashlib,json,sys,collections
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('images',type=Path);p.add_argument('labels',type=Path);p.add_argument('--hash',action='store_true');a=p.parse_args()
    try:
        for root in (a.images,a.labels):
            if not root.is_dir() or root.is_symlink():raise ValueError('expected non-symlink directories')
        if a.images.resolve()==a.labels.resolve():raise ValueError('separate image and label roots required')
        imgs=collections.defaultdict(list);labs=set();groups=collections.defaultdict(list);findings=[];skipped=[]
        for root,exts in [(a.images,{'.jpg','.jpeg','.png','.bmp','.webp','.tif','.tiff'}),(a.labels,{'.txt'})]:
            for f in sorted(root.rglob('*')):
                if f.is_symlink():skipped.append(str(f));continue
                if not f.is_file() or f.suffix.lower() not in exts:continue
                rel=f.relative_to(root);key=rel.with_suffix('').as_posix()
                if root==a.images:
                    imgs[key].append(str(rel))
                    if a.hash:
                        with f.open('rb') as stream:
                            digest=hashlib.sha256()
                            for block in iter(lambda:stream.read(1024*1024),b''):digest.update(block)
                            groups[digest.hexdigest()].append(str(rel))
                else:labs.add(key)
        findings.extend({'kind':'missing_label','key':k} for k in sorted(imgs.keys()-labs));findings.extend({'kind':'orphan_label','key':k} for k in sorted(labs-imgs.keys()));findings.extend({'kind':'ambiguous_image_stem','paths':v} for v in imgs.values() if len(v)>1)
        status='FINDINGS' if findings else 'INCONCLUSIVE' if not imgs or skipped else 'PASS';print(json.dumps({'status':status,'image_keys':len(imgs),'labels':len(labs),'findings':findings,'exact_duplicate_candidates':[v for v in groups.values() if len(v)>1],'skipped':skipped,'limitations':'Same relative stem and optional bytes only; empty label may be valid. No near-duplicates, image decode or label semantics; duplicates are candidates, not deletion advice.'},indent=2));return {'PASS':0,'FINDINGS':1,'INCONCLUSIVE':3}[status]
    except (OSError,ValueError) as e:print(json.dumps({'status':'ERROR','error':str(e)}));return 2
if __name__=='__main__':sys.exit(main())
