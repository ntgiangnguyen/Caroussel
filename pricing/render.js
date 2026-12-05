// usage: node render.js sheets.html outdir  -> one PNG per <section class="page">
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1620},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(process.argv[2]));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ids=await p.$$eval('section.page',s=>s.map(x=>x.id));
for(const [i,id] of ids.entries()){await p.locator('#'+id).screenshot({path:path.join(process.argv[3],`${String(i+1).padStart(2,'0')}-${id}.png`)});}
await b.close();})();
