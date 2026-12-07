import markdown,sys
md=open(sys.argv[1]).read()
body=markdown.markdown(md,extensions=['tables'])
FD='/tmp/claude-0/s/511909553380/scratchpad/bid/fonts/'
css=f"""
@font-face{{font-family:Bod;src:url(file://{FD}bodoni96.ttf)}}
@font-face{{font-family:Cor;font-style:italic;src:url(file://{FD}cormi.ttf)}}
@font-face{{font-family:Jo;font-weight:300;src:url(file://{FD}jostl.ttf)}}
@font-face{{font-family:Jo;font-weight:400;src:url(file://{FD}jost.ttf)}}
@font-face{{font-family:Jo;font-weight:500 700;src:url(file://{FD}jostm.ttf)}}
@page{{size:A4 landscape;margin:16mm 14mm 16mm}}
body{{font-family:Jo;font-weight:300;color:#3B2A20;font-size:10.5px;line-height:1.5;background:#FAF6EE}}
h1{{font:400 30px Bod;margin:0 0 6px;line-height:1.15}}
h2{{font:400 21px Bod;margin:22px 0 8px;padding-bottom:6px;border-bottom:1px solid #B08D57;page-break-after:avoid}}
h3{{font:500 12px Jo;letter-spacing:.14em;text-transform:uppercase;color:#8A6A38;margin:16px 0 6px;page-break-after:avoid}}
strong{{font-weight:500}}
table{{width:100%;border-collapse:collapse;margin:8px 0 12px;font-size:9.3px;page-break-inside:auto}}
tr{{page-break-inside:avoid}}
th{{background:#3B2A20;color:#FAF6EE;font-weight:500;text-align:left;padding:6px 6px;letter-spacing:.03em}}
td{{padding:5px 6px;border-bottom:1px solid #EADFCB;vertical-align:top;word-break:break-word}}
tr:nth-child(even) td{{background:#FFFDF8}}
blockquote{{margin:10px 0;padding:8px 14px;background:#EFE6D6;border-left:3px solid #B08D57;font-size:10px}}
blockquote p{{margin:0}}
hr{{border:0;border-top:1px solid #D9C49A;margin:14px 0}}
code{{font-family:Jo;background:#EFE6D6;padding:0 3px}}
ol,ul{{padding-left:20px}} li{{margin:2px 0}}
.cover{{text-align:center;padding:40px 0 10px}}
.cover .b{{font:400 16px Bod;letter-spacing:.3em}} .cover .t{{font:italic 15px Cor;color:#8A6A38}}
"""
html=f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="cover"><div class="b">ÉLÉGANCE DIVINE</div><div class="t">Maison de Beauté Française · Laporan Kajian Pesaing Pinterest</div></div>{body}</body></html>'
open(sys.argv[2],'w').write(html)
