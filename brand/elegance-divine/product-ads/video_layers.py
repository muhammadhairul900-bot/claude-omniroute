import numpy as np
from PIL import Image, ImageFilter, ImageDraw
L='/tmp/claude-0/s/511909553380/scratchpad/lux/'
crop=np.asarray(Image.open(L+'crop.png').convert('RGB')).astype(float)
cut=np.asarray(Image.open(L+'cut.png').convert('RGBA')).astype(float)
a=cut[...,3]/255; gray=crop.mean(axis=2)
ad=np.clip((248-gray)*5,0,255)/255
reg=np.zeros_like(a); reg[0:330,300:720]=1
reg=np.asarray(Image.fromarray((reg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)))/255
a=np.maximum(a,ad*reg); t=np.clip((gray-222)/28,0,1); a=np.clip(a*(1-0.55*t),0,1)
prod=Image.fromarray(np.dstack([crop,a*255]).astype(np.uint8),'RGBA'); prod=prod.crop(prod.getbbox())
bg=Image.open(L+'bg.png').convert('RGB').resize((2048,3072),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)).convert('RGBA')
Wc,Hc=bg.size; yy,xx=np.mgrid[0:Hc,0:Wc]
g=np.exp(-(((xx-1024)/620)**2+((yy-1450)/820)**2))
glow=np.zeros((Hc,Wc,4)); glow[...,0]=255; glow[...,1]=236; glow[...,2]=228; glow[...,3]=g*95
bg.alpha_composite(Image.fromarray(glow.astype(np.uint8),'RGBA'))
bg.convert('RGB').save('plate.png')
s=0.95; pw,ph=int(prod.width*s),int(prod.height*s); prod=prod.resize((pw,ph),Image.LANCZOS)
pa=np.asarray(prod)[...,3]
rows=np.where((pa>120).sum(axis=1)>pw*0.3)[0]; bottom=rows.max()
cols=np.where(pa[bottom-40]>120)[0]; bx0,bx1=cols.min(),cols.max(); cx=(bx0+bx1)/2
baseY=2125; ox=int(1024-cx); oy=int(baseY-bottom); bw=bx1-bx0
layer=Image.new('RGBA',(Wc,Hc),(0,0,0,0))
sh=Image.new('L',(Wc,Hc),0); ImageDraw.Draw(sh).ellipse([1024-bw*0.55,baseY-22,1024+bw*0.55,baseY+30],fill=150); sh=sh.filter(ImageFilter.GaussianBlur(28))
d2=Image.new('L',(Wc,Hc),0); ImageDraw.Draw(d2).ellipse([1024-bw*0.48,baseY-8,1024+bw*0.48,baseY+10],fill=200); d2=d2.filter(ImageFilter.GaussianBlur(7))
shm=np.maximum(np.asarray(sh),np.asarray(d2)); shadow=np.zeros((Hc,Wc,4),np.uint8); shadow[...,:3]=(70,12,28); shadow[...,3]=shm
layer.alpha_composite(Image.fromarray(shadow,'RGBA'))
body=prod.crop((0,0,pw,bottom+1)); ref=body.transpose(Image.FLIP_TOP_BOTTOM).crop((0,0,pw,230))
ra=np.asarray(ref).astype(float); ra[...,3]*=np.linspace(0.30,0,230)[:,None]
ref=Image.fromarray(ra.astype(np.uint8),'RGBA').filter(ImageFilter.GaussianBlur(2.5))
tmp=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); tmp.paste(ref,(ox,baseY+2),ref)
la=np.asarray(tmp).astype(float); la[2185:,:,3]=0; la[:baseY,:,3]=0
layer.alpha_composite(Image.fromarray(la.astype(np.uint8),'RGBA'))
pl=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); pl.paste(prod,(ox,oy),prod)
Lr=np.asarray(pl).astype(float)
edge=np.asarray(Image.fromarray(Lr[...,3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(float)
wrap=np.clip((Lr[...,3]-edge)/255,0,1)*0.35
for i,c in enumerate((255,214,222)): Lr[...,i]=Lr[...,i]*(1-wrap)+c*wrap
pl=Image.fromarray(Lr.astype(np.uint8),'RGBA')
pl.save('product.png')
layer.alpha_composite(pl); layer.save('bottle.png')
print('prod bbox',pl.getbbox())
# ribbon / collar location estimate: rows with alpha extending right of body
A=np.asarray(pl)[...,3]
for y in range(pl.getbbox()[1],pl.getbbox()[3],40):
    xs=np.where(A[y]>100)[0]
    if len(xs): print(y,xs.min(),xs.max())
