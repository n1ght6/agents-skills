// Optional native editable example. Requires an already installed pptxgenjs.
// Run only if requested: node layout-demo.cjs /path/to/demo.pptx
const PptxGenJS = require('pptxgenjs');
const path = require('node:path');
if (!process.argv[2]) throw Error('Provide explicit output path');
const fs = require('node:fs');
const out = path.resolve(process.argv[2]);
if (fs.existsSync(out)) throw Error('Refusing to overwrite existing file');
const pptx = new PptxGenJS(); pptx.layout = 'LAYOUT_WIDE';
const W=13.333333,H=7.5;
const pos=(x,y,w,h)=>({x:x*W/100,y:y*H/100,w:w*W/100,h:h*H/100});
const slide=pptx.addSlide();slide.background={color:'F5F3ED'};
slide.addText('The structure is the message.', {...pos(6,7,88,14),fontFace:'Arial',fontSize:35,bold:true,color:'202020',margin:0});
slide.addShape(pptx.ShapeType.rect,{...pos(6,23,88,.3),line:{color:'CE322B',transparency:100},fill:{color:'CE322B'}});
slide.addText('Use an asymmetrical split to give the argument space and the evidence a clear focal point.',{...pos(6,29,39,51),fontFace:'Arial',fontSize:22,color:'202020',margin:0,valign:'top'});
slide.addShape(pptx.ShapeType.rect,{...pos(50,26,44,58),line:{transparency:100},fill:{color:'D8D5CD'}});
slide.addShape(pptx.ShapeType.rect,{...pos(56,38,12,32),line:{transparency:100},fill:{color:'202020'}});
slide.addShape(pptx.ShapeType.ellipse,{...pos(72,40,16,28.44),line:{transparency:100},fill:{color:'CE322B'}});
slide.addText('Illustrative geometry — no factual data.',{...pos(50,87,44,6),fontFace:'Arial',fontSize:12,color:'202020',margin:0});
pptx.writeFile({fileName:out}).catch(e=>{console.error(e);process.exitCode=1;});
