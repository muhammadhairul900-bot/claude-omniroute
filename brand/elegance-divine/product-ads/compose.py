import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
crop=np.asarray(Image.open('crop.png').convert('RGB')).astype(float)
cut=np.asarray(Image.open('cut.png').convert('RGBA')).astype(float)
a=cut[...,3]/255
gray=crop.mean(axis=2)
H,W=gray.shape
# restore clear crystal cap from darkness (glass edges)
ad=np.clip((248-gray)*5,0,255)/255
reg=np.zeros_like(a); reg[0:330,300:720]=1
reg=np.asarray(Image.fromarray((reg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)))/255
a=np.maximum(a, ad*reg)
# make near-white glass partly transparent so backdrop tints through
t=np.clip((gray-222)/28,0,1)
a=a*(1-0.55*t)
a=np.clip(a,0,1)
prod=np.dstack([crop,a*255]).astype(np.uint8)
prod=Image.fromarray(prod,'RGBA')
prod=prod.crop(prod.getbbox())
# background upscale
bg=Image.open('bg.png').convert('RGB').resize((2048,3072),Image.LANCZOS)
bg=bg.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
bg=bg.convert('RGBA')
Wc,Hc=bg.size
# glow behind product
yy,xx=np.mgrid[0:Hc,0:Wc]
g=np.exp(-(((xx-1024)/620)**2+((yy-1450)/820)**2))
glow=np.zeros((Hc,Wc,4)); glow[...,0]=255; glow[...,1]=236; glow[...,2]=228; glow[...,3]=g*95
bg.alpha_composite(Image.fromarray(glow.astype(np.uint8),'RGBA'))
# scale product
s=0.95
pw,ph=int(prod.width*s),int(prod.height*s)
prod=prod.resize((pw,ph),Image.LANCZOS)
pa=np.asarray(prod)[...,3]
# bottle body: bottom row of mostly-opaque pixels
rows=np.where((pa>120).sum(axis=1)>pw*0.3)[0]; bottom=rows.max()
cols=np.where(pa[bottom-40]>120)[0]; bx0,bx1=cols.min(),cols.max()
cx=(bx0+bx1)/2
baseY=2125
ox=int(1024-cx); oy=int(baseY-bottom)
# contact shadow
sh=Image.new('L',(Wc,Hc),0)
from PIL import ImageDraw
d=ImageDraw.Draw(sh)
bw=bx1-bx0
d.ellipse([1024-bw*0.55,baseY-22,1024+bw*0.55,baseY+30],fill=150)
sh=sh.filter(ImageFilter.GaussianBlur(28))
d2=Image.new('L',(Wc,Hc),0); ImageDraw.Draw(d2).ellipse([1024-bw*0.48,baseY-8,1024+bw*0.48,baseY+10],fill=200)
d2=d2.filter(ImageFilter.GaussianBlur(7))
shm=np.maximum(np.asarray(sh),np.asarray(d2))
shadow=np.zeros((Hc,Wc,4),np.uint8); shadow[...,0]=70; shadow[...,1]=12; shadow[...,2]=28; shadow[...,3]=shm
bg.alpha_composite(Image.fromarray(shadow,'RGBA'))
# reflection on glossy pedestal top
body=prod.crop((0,0,pw,bottom+1))
ref=body.transpose(Image.FLIP_TOP_BOTTOM)
rh=230
ref=ref.crop((0,0,pw,rh))
ra=np.asarray(ref).astype(float)
fade=np.linspace(0.30,0,rh)[:,None]
ra[...,3]*=fade
ref=Image.fromarray(ra.astype(np.uint8),'RGBA').filter(ImageFilter.GaussianBlur(2.5))
# clip reflection to pedestal top (approx ellipse surface, y 2000..2180 in canvas)
m=np.zeros((Hc,Wc)); m[baseY:2185, :]=1
layer=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); layer.paste(ref,(ox,baseY+2),ref)
la=np.asarray(layer).astype(float); la[...,3]*=m
bg.alpha_composite(Image.fromarray(la.astype(np.uint8),'RGBA'))
# product
layer=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); layer.paste(prod,(ox,oy),prod)
# subtle warm light wrap on edges
L=np.asarray(layer).astype(float)
edge=np.asarray(Image.fromarray(L[...,3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(float)
wrap=np.clip((L[...,3]-edge)/255,0,1)*0.35
for i,c in enumerate((255,214,222)): L[...,i]=L[...,i]*(1-wrap)+c*wrap
bg.alpha_composite(Image.fromarray(L.astype(np.uint8),'RGBA'))
# final grade: gentle vignette + contrast
out=bg.convert('RGB')
v=np.exp(-(((xx-1024)/1500)**2+((yy-1500)/2000)**2))
o=np.asarray(out).astype(float)*(0.82+0.18*v)[...,None]
out=Image.fromarray(np.clip(o,0,255).astype(np.uint8))
out=ImageEnhance.Contrast(out).enhance(1.04)
out=out.resize((2000,3000),Image.LANCZOS)
out.save('final.png'); out.resize((667,1000)).save('final_prev.png')
print(ox,oy,bottom,bw)
