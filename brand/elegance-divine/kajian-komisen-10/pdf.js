const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1754}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],width:'1240px',height:'1754px',printBackground:true});
const n=await p.$$('.pg');for(let i=0;i<n.length;i++){await n[i].screenshot({path:`prev${i+1}.png`});}
await b.close();})();
