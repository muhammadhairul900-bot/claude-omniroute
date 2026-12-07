import json
rows=json.load(open('../rows.json'))
order=['Lancôme','ELEMIS','Estée Lauder','Kérastase','Sunday Riley','Clarins','T3','Shiseido','Murad','NuFACE','Olaplex','FOREO','Peter Thomas Roth']
prods=sorted(rows,key=lambda r:(order.index(r[3]) if r[3] in order else 99,-r[10]))
P=[dict(b=r[3],p=r[4],a=r[5],pr=r[10],c=round(r[10]*0.10,2),rt=r[12],bt=r[13]) for r in prods]
summ=[]
for b in order:
    ps=[x for x in P if x['b']==b]
    if not ps: continue
    summ.append(dict(b=b,n=len(ps),lo=min(x['pr'] for x in ps),hi=max(x['pr'] for x in ps),cmin=min(x['c'] for x in ps),cmax=max(x['c'] for x in ps),cat=''))
cats={'Lancôme':'Penjagaan kulit · Wangian','ELEMIS':'Penjagaan kulit (Pro-Collagen)','Estée Lauder':'Serum malam','Kérastase':'Rawatan rambut mewah','Sunday Riley':'Serum / eksfoliasi','Clarins':'Penjagaan kulit','T3':'Alat gaya rambut','Shiseido':'Penjagaan kulit','Murad':'Serum bintik gelap','NuFACE':'Peranti kecantikan','Olaplex':'Rawatan rambut','FOREO':'Peranti pembersih','Peter Thomas Roth':'Penjagaan kulit'}
for s in summ: s['cat']=cats[s['b']]
NEW=[
 dict(b='Clé de Peau Beauté',k='Penjagaan kulit ultra-mewah (Shiseido Group)',it=[('The Serum',210),('Advanced Intensive Night Cream',220),('Eye Contour Balm Anti-Wrinkle',165),('Eye Contour Cream Supreme',132)],n='Disahkan dalam Luxury Stores Beauty. Rating 4.0–5.0.'),
 dict(b='AP Beauty (AMOREPACIFIC)',k='Penjagaan kulit mewah Korea',it=[('Time Response Skin Reserve Serum',525),('Time Response Intensive Cream',450),('M.D. Lift & Firm Dual Eye',170),('A.O. Reboot & Renew Essence',130)],n='Pembersih Powder-to-Foam $68: rating 4.4, 100+ terjual sebulan.'),
 dict(b='LYMA',k='Peranti laser kecantikan (FDA-cleared)',it=[('LYMA Laser PRO',5995),('LYMA Laser',2021.25),('Oxygen Mist & Glide',350)],n='Komisen tunggal tertinggi: ~$202 hingga ~$600 setiap jualan.'),
 dict(b='Noble Panacea',k='Penjagaan kulit sains (chronobiology)',it=[('The Exceptional Sleep Mask',326),('Overnight Renewal Ritual Set',310),('Overnight Chronobiology Peel',300),('RetiNAD+ Renewal Booster',225)],n='Set hadiah sesuai untuk musim perayaan.'),
 dict(b='Clive Christian',k='Wangian niche mewah',it=[('Original Collection X Feminine',390),('Original Collection Travelers 3 pc',310)],n='Harga tinggi, sesuai pin hadiah premium.'),
 dict(b='KYPRIS',k='Minyak muka & serum botani',it=[('Beauty Elixir I: 1,000 Roses',245),('Moonlight Catalyst Serum',105),('Antioxidant Dew Serum',98),('Pot of Shade SPF 30',82)],n='Rating 5.0 (ulasan masih sedikit).'),
 dict(b='Houbigant',k='Rumah wangian Perancis sejak 1775',it=[('Quelques Fleurs L’Original EDP 100ml',250),('Quelques Fleurs L’Original EDP',105)],n='Cerita “French heritage” sesuai jenama ÉLÉGANCE DIVINE.'),
 dict(b='Joanna Czech',k='Penjagaan kulit pakar estetik',it=[('The Balm 30 mL',230)],n='Produk hero tunggal harga tinggi.'),
 dict(b='Memo Paris',k='Wangian niche Paris',it=[('African Leather EDP 75ml',None),('Madurai EDP 30ml',None),('Marfa EDP 30ml',None)],n='Harga tidak dipaparkan semasa kajian: semak di Amazon.'),
 dict(b='ROYAL FERN',k='Penjagaan kulit fitoaktif Jerman',it=[('Phytoactive Skin Perfecting Essence',79)],n='Rating 4.5.'),
 dict(b='Retrouvé',k='Penjagaan kulit & bibir mewah',it=[('Hydrating Lip Serum',55)],n='Rating 5.0; titik masuk harga rendah.'),
 dict(b='Tatcha · Kiehl’s · Dr Dennis Gross',k='Jenama popular: sahkan dulu',it=[],n='Muncul dalam carian kategori mewah tetapi status 10% belum disahkan; kebanyakan listing berada dalam Beauty biasa (3%).'),
]
OTHER=['Edward Bess','Epara','Fragrance Du Bois','GEORGIA LOUISE','House of Sillage','ISAMAYA','Irene Forte','MATEO New York','Mila Moursi','Oscar de la Renta','Perfect Moment','Pietro Simone','Stefano Ricci','Tiziana Terenzi','U Beauty','strangelove']
json.dump(dict(P=P,S=summ,N=NEW,O=OTHER),open('data.json','w'),ensure_ascii=False)
print(len(P),len(summ),sum(x['c'] for x in P))
