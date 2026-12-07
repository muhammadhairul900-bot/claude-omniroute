const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],format:'A4',landscape:true,printBackground:true,margin:{top:'16mm',bottom:'16mm',left:'14mm',right:'14mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:right;padding-right:14mm;color:#7A6A5E">Very Cherry · Kajian Pinterest · <span class="pageNumber"></span>/<span class="totalPages"></span></div>'});
await b.close();})();
