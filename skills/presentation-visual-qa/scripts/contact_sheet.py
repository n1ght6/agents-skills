#!/usr/bin/env python3
"""Create a numbered PNG montage from explicitly provided rendered images. Needs Pillow."""
import argparse, math
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('images',type=Path,nargs='+');p.add_argument('--out',type=Path,required=True);p.add_argument('--columns',type=int,default=4);p.add_argument('--width',type=int,default=320);args=p.parse_args()
    if args.out.exists():p.error('Refusing to overwrite output')
    if not 1<=args.columns<=10 or not 100<=args.width<=1000 or len(args.images)>200:p.error('Invalid size or image count')
    try:from PIL import Image,ImageOps,ImageDraw
    except ImportError:p.error('Pillow not installed; use existing host montage utility or install only with permission')
    w=args.width;h=round(w*9/16);pad=10;stride=h+32;cols=min(args.columns,len(args.images));rows=math.ceil(len(args.images)/cols)
    canvas=Image.new('RGB',(cols*(w+pad)+pad,rows*stride+pad),'#f0f0f0');d=ImageDraw.Draw(canvas)
    for i,path in enumerate(args.images):
        with Image.open(path) as src: img=ImageOps.contain(src.convert('RGB'),(w,h))
        x=pad+(i%cols)*(w+pad);y=pad+(i//cols)*stride;canvas.paste(img,(x+(w-img.width)//2,y+(h-img.height)//2));d.text((x,y+h+5),f'{i+1:02d}',fill='black')
    args.out.parent.mkdir(parents=True,exist_ok=True);canvas.save(args.out,format='PNG');print(f'Saved {len(args.images)} images; full-resolution inspection still required.')
if __name__=='__main__':main()
