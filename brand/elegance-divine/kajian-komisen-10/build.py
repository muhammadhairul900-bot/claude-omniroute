import json,html
d=json.load(open('data.json'));P=d['P'];S=d['S']
FD='/tmp/claude-0/s/511909553380/scratchpad/bid/fonts/'
e=html.escape
def m(v): return '$'+format(v,',.2f')
css=f"""
@font-face{{font-family:Bod;src:url(file://{FD}bodoni96.ttf)}}
@font-face{{font-family:Bod;font-style:italic;src:url(file://{FD}bodoni96i.ttf)}}
@font-face{{font-family:Cor;font-style:italic;src:url(file://{FD}cormi.ttf)}}
@font-face{{font-family:Jo;font-weight:300;src:url(file://{FD}jostl.ttf)}}
@font-face{{font-family:Jo;font-weight:400;src:url(file://{FD}jost.ttf)}}
@font-face{{font-family:Jo;font-weight:500 700;src:url(file://{FD}jostm.ttf)}}
@page{{size:1240px 1754px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#FAF6EE;color:#3B2A20;font-family:Jo;font-weight:300}}
.pg{{width:1240px;height:1754px;position:relative;overflow:hidden;page-break-after:always;background:#FAF6EE;padding:150px 80px 0}}
.top{{position:absolute;left:80px;right:80px;top:56px;height:37px;border-bottom:1px solid #B08D57;display:flex;justify-content:space-between}}
.top b{{font:400 14px Bod;letter-spacing:.28em}} .top span{{font:400 11px Jo;letter-spacing:.22em;color:#7A6A5E;padding-top:3px}}
.foot{{position:absolute;left:80px;right:80px;top:1680px;border-top:1px solid rgba(176,141,87,.6);padding-top:16px;display:flex;justify-content:space-between;font:400 11px Jo;letter-spacing:.06em;color:#7A6A5E}}
.foot b{{font:400 13px Bod;color:#3B2A20;letter-spacing:.1em}}
.kick{{font:500 15px Jo;letter-spacing:.3em;color:#B08D57}} .kick span{{font-weight:400;font-size:13px;color:#7A6A5E;margin-left:14px}}
h1{{font:400 58px Bod;margin:10px 0 14px -2px;line-height:1.1}}
.sub{{font:italic 22px Cor;color:#7A6A5E;line-height:1.25;max-width:1000px;margin-bottom:34px}}
table{{width:100%;border-collapse:collapse}}
th{{background:#3B2A20;color:#FAF6EE;font:500 12px Jo;letter-spacing:.2em;text-align:left;padding:17px 10px;}}
td{{padding:0 10px;border-bottom:1px solid #EADFCB;font-size:15px}}
tr:nth-child(even) td{{background:#FAF6EE}} tr:nth-child(odd) td{{background:#FFFDF8}}
.r{{text-align:right}} .n{{font:italic 17px Bod;color:#B08D57}} .bn{{font:400 19px Bod}} .gc{{font-weight:600;color:#8A6A38;font-size:17px}}
.dark{{background:#3B2A20;color:#FAF6EE}}
"""
def chrome(n): return f'<div class="top"><b>ÉLÉGANCE DIVINE</b><span>KAJIAN AFILIASI &nbsp;·&nbsp; DISEMBER 2026</span></div><div class="foot"><span>Amazon Associates US &nbsp;·&nbsp; Luxury Beauty &amp; Luxury Stores Beauty (10%)</span><b>{n:02d} / 07</b></div>'
def head(num,k,t,s=None): return f'<div class="kick">{num}<span>{k}</span></div><h1>{t}</h1>'+(f'<div class="sub">{s}</div>' if s else '')
pages=[]
# 1 cover
stats=[("13","jenama dalam kajian asal"),("30","produk terpilih"),("11+","jenama baharu berpotensi"),("$308.94","komisen jika 1 unit / produk")]
toc=["Peraturan komisen: 10% berbanding 3%","Ringkasan 13 jenama komisen 10%","Senarai penuh 30 produk &amp; anggaran komisen","Jenama baharu berpotensi 10% (kajian Firecrawl)","Jenama lain, cara mengesahkan &amp; sumber"]
pages.append(f'''<div class="pg" style="padding:0">
<div style="position:absolute;inset:40px;border:1px solid #B08D57"></div><div style="position:absolute;inset:52px;border:.6px solid #D9C49A"></div>
<div style="position:absolute;top:148px;width:100%;text-align:center"><div style="font:400 24px Bod;letter-spacing:.3em">ÉLÉGANCE DIVINE</div><div style="font:italic 21px Cor;color:#8A6A38;margin-top:8px">Maison de Beauté Française</div></div>
<div style="position:absolute;top:360px;width:100%;text-align:center">
<div style="font:500 14px Jo;letter-spacing:.4em;color:#B08D57">LAPORAN KAJIAN PASARAN AFILIASI</div>
<div style="font:400 92px Bod;margin-top:26px;line-height:1.1">Kedai &amp; Jenama</div>
<div style="font:italic 112px Bod;color:#8A6A38;line-height:1.1">Komisen 10%</div>
<div style="font:italic 29px Cor;color:#7A6A5E;margin-top:28px">Amazon Associates US — Luxury Beauty &amp; Luxury Stores Beauty</div>
<div style="margin:40px auto 0;width:320px;height:12px;position:relative"><div style="position:absolute;left:0;top:6px;width:146px;height:1px;background:#B08D57"></div><div style="position:absolute;right:0;top:6px;width:146px;height:1px;background:#B08D57"></div><div style="position:absolute;left:155px;top:1px;width:10px;height:10px;border:1px solid #B08D57;transform:rotate(45deg)"></div></div></div>
<div style="position:absolute;top:830px;left:80px;right:80px;display:flex;gap:40px">'''+''.join(f'<div style="flex:1;height:180px;background:#FFFDF8;border:1px solid #D9C49A;text-align:center;padding-top:26px"><div style="font:400 {46 if len(a)>4 else 62}px Bod;height:80px;line-height:80px">{a}</div><div style="font:400 11px Jo;letter-spacing:.14em;color:#7A6A5E;line-height:1.4;padding:10px 24px 0">{b.upper()}</div></div>' for a,b in stats)+f'''</div>
<div class="dark" style="position:absolute;left:52px;right:52px;top:1120px;height:582px;padding:60px 68px">
<div style="font:500 13px Jo;letter-spacing:.4em;color:#D9C49A;margin-bottom:22px">KANDUNGAN</div>'''+''.join(f'<div style="display:flex;align-items:baseline;border-bottom:1px solid rgba(176,141,87,.35);padding:12px 0 12px"><span style="font:italic 30px Bod;color:#B08D57;width:80px">{i+1:02d}</span><span style="font:300 22px Jo;letter-spacing:.02em">{t}</span></div>' for i,t in enumerate(toc))+'''
<div style="font:400 13px Jo;color:#D9C49A;letter-spacing:.06em;text-align:center;margin-top:44px">Data dikumpul 7 Disember 2026 · Harga &amp; kadar boleh berubah: sahkan di Associates Central</div></div></div>''')
# 2 rules
cards=[("10%","Luxury Beauty","Kedai Luxury Beauty Amazon (node 20657941011). Hanya ASIN yang tersenarai dalam kedai ini layak.","Lancôme, ELEMIS, Estée Lauder, Kérastase, Shiseido, Clarins, NuFACE",1),("10%","Luxury Stores Beauty","Jenama di dalam Amazon Luxury Stores (bahagian kecantikan), dengan lencana “Luxury Stores”.","Clé de Peau Beauté, AP Beauty, KYPRIS, Noble Panacea, Joanna Czech",1),("3%","Beauty biasa &amp; Premium Beauty","Listing di luar kedai mewah hanya 3%. “Premium Beauty” ialah kedai berbeza dan <b style='font-weight:500'>BUKAN</b> 10%.","Charlotte Tilbury, EltaMD, BIO IONIC, PÜR, Goldwell",0)]
rates=[("Luxury Beauty","10.00%",1),("Luxury Stores Beauty","10.00%",1),("Amazon Explore","10.00%",1),("Beauty (biasa)","3.00%",0),("Premium Beauty","3.00% (bukan kedai mewah)",0)]
pts=["Semak setiap ASIN: satu jenama boleh ada listing 10% dan 3% serentak.","Komisen dikira atas harga jualan (tanpa cukai &amp; penghantaran).","Pembelian lain dalam troli dalam tempoh 24 jam selepas klik turut dikira, ikut kadar kategori masing-masing.","Kadar boleh berubah: sahkan di Associates Central sebelum kempen besar.","Gambar produk Amazon/jenama: guna SiteStripe atau gambar sendiri; jangan muat turun &amp; sunting semula untuk iklan."]
p=chrome(2)+head("01","PERATURAN","Bila Komisen Jadi 10%?","Kadar komisen Amazon ditentukan oleh kedai atau kategori tempat produk itu disenaraikan, bukan oleh nama jenama. Jenama yang sama boleh memberi 10% di satu listing dan 3% di listing lain.")
p+='<div style="display:flex;gap:30px">'+''.join(f'<div style="flex:1;height:470px;padding:22px 32px;{"background:#3B2A20;color:#FAF6EE" if dk else "background:#FFFDF8;border:1px solid #B08D57"};position:relative"><div style="font:italic 96px Bod;color:{"#D9C49A" if dk else "#8A6A38"};line-height:1.2">{a}</div><div style="font:500 14px Jo;letter-spacing:.18em;margin-top:14px;height:40px">{b.upper()}</div><div style="width:50px;height:1px;background:#B08D57;margin:6px 0 18px"></div><div style="font-size:16px;line-height:1.5">{c}</div><div style="position:absolute;left:32px;right:32px;bottom:28px;font:italic 17px Cor;color:{"#D9C49A" if dk else "#7A6A5E"};line-height:1.2">Contoh: {ex}</div></div>' for a,b,c,ex,dk in cards)+'</div>'
p+='<div style="display:flex;gap:60px;margin-top:56px"><div style="width:520px"><div style="font:400 30px Bod;margin-bottom:22px">Jadual Kadar Rujukan</div><div style="border:1px solid #EADFCB">'+''.join(f'<div style="display:flex;justify-content:space-between;padding:15px 20px;font-size:17px;background:{"#FFFDF8" if i%2==0 else "#FAF6EE"}"><span style="font-weight:400">{a}</span><span style="{"font-weight:600;color:#8A6A38" if g else "color:#7A6A5E;font-weight:400"}">{b}</span></div>' for i,(a,b,g) in enumerate(rates))+'</div></div><div style="flex:1"><div style="font:400 30px Bod;margin-bottom:22px">Perkara Penting</div>'+''.join(f'<div style="display:flex;margin-bottom:16px"><span style="font:italic 22px Bod;color:#B08D57;width:40px;flex:none;margin-top:-4px">{i+1}</span><span style="font-size:16px;line-height:1.45">{t}</span></div>' for i,t in enumerate(pts))+'</div></div>'
p+='<div style="background:rgba(234,223,203,.55);padding:34px 40px;margin-top:40px"><div style="font:500 13px Jo;letter-spacing:.3em;color:#8A6A38">FORMULA RINGKAS</div><div style="font:400 40px Bod;margin:12px 0 14px">Komisen <span style="font:300 34px Jo">=</span> Harga jualan <span style="font:300 34px Jo">×</span> 10%</div><div style="font:italic 20px Cor;color:#7A6A5E;line-height:1.3">Contoh: NuFACE TRINITY+ $395.00 × 10% = $39.50 setiap jualan. Produk yang sama dalam kategori 3% hanya memberi $11.85.</div><div style="font-size:13px;color:#7A6A5E;margin-top:18px;font-weight:400">Sumber kadar: affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ</div></div>'
pages.append('<div class="pg">'+p+'</div>')
# 3 summary
p=chrome(3)+head("02","RINGKASAN","13 Jenama Komisen 10%","Jenama daripada kajian asal (Amazon-Associates-Kajian-Pasaran-Dis2026) yang produknya berada dalam kedai Luxury Beauty.")
rng=lambda a,b:m(a) if a==b else m(a)+' – '+m(b)
p+='<table><tr><th style="width:50px">#</th><th>JENAMA / KEDAI</th><th>KATEGORI</th><th>PRODUK</th><th class="r">JULAT HARGA</th><th class="r">KOMISEN / UNIT</th></tr>'+''.join(f'<tr style="height:72px"><td class="n">{i+1:02d}</td><td style="font:400 23px Bod">{e(s["b"])}</td><td style="color:#7A6A5E">{e(s["cat"])}</td><td style="font-weight:400">{s["n"]} produk</td><td class="r" style="font-weight:400">{rng(s["lo"],s["hi"])}</td><td class="r gc">{rng(s["cmin"],s["cmax"])}</td></tr>' for i,s in enumerate(S))+'</table>'
p+='<div class="dark" style="margin-top:40px;padding:30px 40px"><div style="font:500 12px Jo;letter-spacing:.3em;color:#D9C49A">KOMISEN TERTINGGI SETIAP JUALAN</div><div style="display:flex;margin-top:14px">'+''.join(f'<div style="flex:1"><div style="font:italic 42px Bod;color:#D9C49A">{b}</div><div style="font-size:15px;letter-spacing:.04em;margin-top:4px">{a}</div></div>' for a,b in [("NuFACE TRINITY+","$39.50"),("T3 AIRE 360","$25.00"),("NuFACE MINI+","$25.00"),("T3 StyleMax","$17.85")])+'</div></div>'
pages.append('<div class="pg">'+p+'</div>')
# 4-5 products
for k in range(2):
    rows=P[k*15:k*15+15]
    p=chrome(4+k)+head("03","SENARAI PRODUK",f"30 Produk ({k*15+1} – {k*15+15})","Harga &amp; jualan sebulan daripada kajian asal. Komisen = 10% harga jualan. Sahkan status Luxury Beauty setiap ASIN sebelum menerbitkan pin.")
    p+='<table><tr><th style="width:50px">#</th><th style="width:180px">JENAMA</th><th>PRODUK</th><th>ASIN</th><th class="r">HARGA</th><th class="r">KOMISEN</th><th>RATING</th><th class="r">/BLN</th></tr>'
    for i,r in enumerate(rows):
        p+=f'<tr style="height:76px"><td class="n">{k*15+i+1:02d}</td><td style="font:400 {16 if len(r["b"])>13 else 19}px Bod;line-height:1.05">{e(r["b"])}</td><td style="font-weight:400;font-size:16px;line-height:1.25">{e(r["p"])}</td><td style="color:#7A6A5E;font-size:14px;letter-spacing:.06em">{r["a"]}</td><td class="r" style="font-weight:400;font-size:16px">{m(r["pr"])}</td><td class="r gc">{m(r["c"])}</td><td style="font-weight:400">{r["rt"]:.1f} / 5</td><td class="r" style="font-weight:500">{r["bt"]}</td></tr>'
    p+='</table>'
    if k==0: p+='<div style="background:rgba(234,223,203,.6);padding:22px 40px;margin-top:30px;font:italic 20px Cor;line-height:1.3">Paling laris: Olaplex No.7 (60K+/bln), No.6 (40K+), Kérastase Nutritive 8H &amp; Olaplex No.4 (20K+). Komisen kecil tetapi volum tinggi: sesuai untuk pin harian.</div>'
    else: p+=f'<div class="dark" style="margin-top:30px;padding:18px 40px;display:flex;justify-content:space-between;align-items:center"><span style="font-size:18px;letter-spacing:.02em">Jumlah komisen jika setiap produk terjual 1 unit</span><span style="font:italic 44px Bod;color:#D9C49A">{m(sum(x["c"] for x in P))}</span></div>'
    pages.append('<div class="pg">'+p+'</div>')
# 6-7 new brands
N=d['N'];SRC={'Clé de Peau Beauté':'LUXURY STORES','AP Beauty (AMOREPACIFIC)':'LUXURY STORES','LYMA':'LUXURY BEAUTY','Noble Panacea':'LUXURY STORES','Clive Christian':'LUXURY BEAUTY','KYPRIS':'LUXURY STORES','Houbigant':'LUXURY BEAUTY','Joanna Czech':'LUXURY STORES','Memo Paris':'LUXURY BEAUTY','ROYAL FERN':'LUXURY STORES','Retrouvé':'LUXURY STORES'}
def card(x,h):
    its=''.join(f'<div style="display:flex;justify-content:space-between;font-size:14.5px;padding:5px 0"><span>{e(a)}</span><span style="{"color:#7A6A5E" if v is None else "font-weight:500;color:#8A6A38"}">{"harga: semak" if v is None else m(v)+" &nbsp;→&nbsp; "+m(v*0.1)}</span></div>' for a,v in x['it'])
    return f'<div style="width:525px;height:{h}px;background:#FFFDF8;border:1px solid #EADFCB;border-left:4px solid #B08D57;padding:20px 26px;position:relative"><div style="position:absolute;right:22px;top:26px;font:500 10px Jo;letter-spacing:.24em;color:#8A6A38">{SRC.get(x["b"],"")}</div><div style="font:400 {22 if len(x["b"])>20 else 26}px Bod">{e(x["b"])}</div><div style="font:400 10.5px Jo;letter-spacing:.14em;color:#7A6A5E;margin:8px 0 12px">{e(x["k"]).upper()}</div><div style="height:1px;background:#EADFCB;margin-bottom:8px"></div>{its}<div style="margin-top:10px;font:italic 16px Cor;color:#7A6A5E">{e(x["n"])}</div></div>'
p=chrome(6)+head("04","KAJIAN FIRECRAWL","Jenama Baharu Berpotensi 10%","Jenama yang ditemui dalam kedai Luxury Beauty dan Luxury Stores Beauty Amazon US (7 Dis 2026), belum ada dalam kajian asal. Format: harga → anggaran komisen 10%.")
p+='<div style="display:flex;flex-wrap:wrap;gap:24px 30px">'+''.join(card(x,272) for x in N[:8])+'</div>'
pages.append('<div class="pg">'+p+'</div>')
p=chrome(7)+head("05","SAMBUNGAN","Jenama Lain &amp; Cara Sahkan")
caution=N[11]
p+='<div style="display:flex;flex-wrap:wrap;gap:20px 30px">'+''.join(card(x,236) for x in N[8:11])+f'<div style="width:525px;height:236px;background:rgba(234,223,203,.55);padding:22px 28px"><div style="font:500 10px Jo;letter-spacing:.24em;color:#8A6A38">PERLU DISAHKAN</div><div style="font:400 22px Bod;margin:8px 0 12px">{e(caution["b"])}</div><div style="font-size:15px;line-height:1.45">{e(caution["n"])} Uji satu ASIN dahulu.</div></div></div>'
p+='<div style="font:400 26px Bod;margin-top:44px">Jenama lain dalam kedai Luxury Beauty</div><div style="font:italic 17px Cor;color:#7A6A5E;margin:6px 0 18px">Ditemui pada penapis jenama halaman Luxury Beauty: produk &amp; harga belum dikaji.</div><div style="display:flex;flex-wrap:wrap;gap:12px">'+''.join(f'<span style="border:1px solid #D9C49A;background:#FFFDF8;border-radius:19px;padding:9px 18px;font-size:14px;font-weight:400;letter-spacing:.04em">{e(o)}</span>' for o in d['O'])+'</div>'
steps=["Buka halaman produk: pastikan breadcrumb menunjukkan “Luxury Beauty” atau ada lencana “Luxury Stores”.","Jana pautan melalui SiteStripe; selepas jualan pertama, semak Earnings Report: lajur kadar = 10.00%.","Uji 1–2 pin bagi setiap jenama baharu dahulu; kekalkan yang benar-benar 10%.","Semak semula harga sebelum terbit, kerana harga Amazon berubah setiap hari."]
src=["Jadual kadar Amazon Associates: affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ","Kedai Luxury Beauty: amazon.com/s?rh=n:20657941011","Luxury Stores Beauty: amazon.com/s?rh=n:11060451 (penapis Luxury Stores)","Data Firecrawl (amazon-com products/search &amp; scrape), 7 Dis 2026","Editorial: Glamour, NewBeauty, Who What Wear (luxury beauty on Amazon)","Kajian asal: Amazon-Associates-Kajian-Pasaran-Dis2026.pdf"]
p+='<div style="height:1px;background:rgba(176,141,87,.5);margin:40px 0 30px"></div><div style="display:flex;gap:56px"><div style="width:500px"><div style="font:400 26px Bod;margin-bottom:20px">Cara mengesahkan kadar 10%</div>'+''.join(f'<div style="display:flex;margin-bottom:14px"><span style="font:italic 26px Bod;color:#B08D57;width:44px;flex:none;margin-top:-6px">{i+1}</span><span style="font-size:16px;line-height:1.45">{s}</span></div>' for i,s in enumerate(steps))+'</div><div style="flex:1"><div style="font:400 26px Bod;margin-bottom:20px">Sumber</div>'+''.join(f'<div style="display:flex;margin-bottom:11px"><span style="width:6px;height:6px;border-radius:3px;background:#B08D57;flex:none;margin:8px 14px 0 0"></span><span style="font-size:13.5px;line-height:1.4;word-break:break-word">{s}</span></div>' for s in src)+'</div></div>'
pages.append('<div class="pg">'+p+'</div>')
open('report.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+''.join(pages)+'</body></html>')
