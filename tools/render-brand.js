// Renders the brand SVGs the picture scripts need: monogram PNG, plus the baked neon glow layers.
// Usage: node tools/render-brand.js <output folder>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2]||'.',B=path.join(__dirname,'../assets/brand/');
const uri=f=>'data:image/svg+xml;base64,'+fs.readFileSync(B+f).toString('base64');
(async()=>{const b=await chromium.launch();
 const shot=async(name,w,h,html)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<style>*{margin:0}body{background:transparent;width:${w}px;height:${h}px;overflow:hidden;position:relative}</style>${html}`);await p.waitForTimeout(400);await p.screenshot({path:`${out}/${name}.png`,omitBackground:true});await p.close()};
 await shot('monogram',1200,900,`<img src="${uri('richie-r-monogram-dark.svg')}" width=1200>`);
 // sign is 5525.2 x 1972.5; the glow canvas adds 20% room on every side
 const W=1400,H=W*1972.5/5525.2,px=W*.2,py=px;
 for(const f of ['neon-name','neon-script'])await shot(f,Math.round(W+2*px),Math.round(H+2*py),`<img src="${uri(f+'.svg')}" style="position:absolute;left:${px}px;top:${py}px;width:${W}px">`);
 await b.close()})();
