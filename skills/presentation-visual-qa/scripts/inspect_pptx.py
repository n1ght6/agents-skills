#!/usr/bin/env python3
"""Read actual top-level PPTX shape transforms and text. Not a visual renderer."""
import argparse,json,zipfile,xml.etree.ElementTree as ET,re,math,posixpath
NS={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def inspect(path):
    with zipfile.ZipFile(path) as z:
        def read(n):
            if z.getinfo(n).file_size>20_000_000:raise ValueError('XML too large')
            return ET.fromstring(z.read(n))
        presentation=read('ppt/presentation.xml');size=presentation.find('p:sldSz',NS);w,h=int(size.get('cx')),int(size.get('cy'));slides=[]
        if min(w,h)<=0:raise ValueError('invalid slide size')
        parts=sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)),key=lambda n:int(re.search(r'(\d+)\.xml',n).group(1)))
        ids=presentation.findall('p:sldIdLst/p:sldId',NS);order='filename fallback'
        if ids:
            rels=read('ppt/_rels/presentation.xml.rels');targets={r.get('Id'):r.get('Target') for r in rels if r.get('TargetMode')!='External' and r.get('Type','').endswith('/slide')}
            parts=[]
            for i in ids:
                target=targets[i.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
                part=posixpath.normpath(target.lstrip('/') if target.startswith('/') else posixpath.join('ppt',target))
                if not part.startswith('ppt/slides/') or part not in z.namelist():raise ValueError('invalid slide relationship')
                parts.append(part)
            order='presentation relationships' 
        for n in parts:
            root=read(n);objs=[]
            for sh in root.findall('p:cSld/p:spTree/*',NS):
                typ=sh.tag.split('}')[-1]
                if typ not in {'sp','pic','graphicFrame','cxnSp','grpSp'}:continue
                if typ=='grpSp':objs.append({'type':typ,'status':'group not inspected'});continue
                x=sh.find('p:spPr/a:xfrm',NS)
                if x is None:x=sh.find('p:xfrm',NS)
                obj={'type':typ,'text_chars':sum(len(t.text or '') for t in sh.findall('.//a:t',NS))}
                if x is not None:
                    off=x.find('a:off',NS);ext=x.find('a:ext',NS)
                    if off is not None and ext is not None:
                        X,Y,W,H=map(int,[off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')]);obj['bounds_emu']=[X,Y,W,H];obj['rotated']=int(x.get('rot','0'))!=0
                        obj['out_of_bounds_unrotated']=X<0 or Y<0 or X+W>w or Y+H>h
                        theta=math.radians(int(x.get('rot','0'))/60000);bw=abs(W*math.cos(theta))+abs(H*math.sin(theta));bh=abs(W*math.sin(theta))+abs(H*math.cos(theta));cx=X+W/2;cy=Y+H/2
                        obj['rotated_aabb_emu']=[round(cx-bw/2),round(cy-bh/2),round(bw),round(bh)]
                        obj['out_of_bounds_rotated']=cx-bw/2 < -1 or cy-bh/2 < -1 or cx+bw/2 > w+1 or cy+bh/2 > h+1
                if 'bounds_emu' not in obj:obj['status']='inherited or missing transform not inspected'
                objs.append(obj)
            slides.append({'part':n,'objects':objs})
        return {'status':'INCONCLUSIVE' if not slides or any(o.get('status') for s in slides for o in s['objects']) or order!='presentation relationships' else 'PASS','slide_order':order,'size_emu':[w,h],'slides':slides,'limitations':'Inventory only: rotated top-level AABB candidates; groups, inherited geometry, text overflow and intentional overlap require renderer review. PASS means inventory completed, not visual acceptance.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file');a=p.parse_args();print(json.dumps(inspect(a.file),indent=2))
