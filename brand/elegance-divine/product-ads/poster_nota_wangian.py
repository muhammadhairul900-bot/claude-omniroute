import sys,os,json,subprocess
sys.path.insert(0,'/tmp/claude-0/s/511909553380/scratchpad/bid'); os.chdir('/tmp/claude-0/s/511909553380/scratchpad/poster')
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from edlogo import text_path, svg_doc
L='/tmp/claude-0/s/511909553380/scratchpad/lux/'
# --- product cutout (original Very Cherry bottle, unchanged pixels) ---
crop=np.asarray(Image.open(L+'crop.png').convert('RGB')).astype(float)
cut=np.asarray(Image.open(L+'cut.png').convert('RGBA')).astype(float)
a=cut[...,3]/255; gray=crop.mean(axis=2)
ad=np.clip((248-gray)*5,0,255)/255
reg=np.zeros_like(a); reg[0:330,300:720]=1
reg=np.asarray(Image.fromarray((reg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)))/255
a=np.maximum(a,ad*reg); t=np.clip((gray-215)/35,0,1); a=np.clip(a*(1-0.7*t),0,1)  # clear glass lets dark set show through
prod=Image.fromarray(np.dstack([crop,a*255]).astype(np.uint8),'RGBA'); prod=prod.crop(prod.getbbox())
# --- scene ---
bg=Image.open('scene.png').convert('RGB').resize((2048,2560),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.8,55,2)).convert('RGBA')
W,H=bg.size; yy,xx=np.mgrid[0:H,0:W]
CX=1060; BASE=1935
# soft haze glow behind the bottle
g=np.exp(-(((xx-CX)/520)**2+((yy-1350)/700)**2))
gl=np.zeros((H,W,4)); gl[...,:3]=(214,120,150); gl[...,3]=g*70
bg.alpha_composite(Image.fromarray(gl.astype(np.uint8),'RGBA'))
# scale bottle
target_h=1180; s=target_h/prod.height
prod=prod.resize((int(prod.width*s),int(prod.height*s)),Image.LANCZOS)
pa=np.asarray(prod)[...,3]; pw=prod.width
rows=np.where((pa>120).sum(axis=1)>pw*0.3)[0]; bottom=rows.max()
cols=np.where(pa[bottom-30]>120)[0]; bx0,bx1=cols.min(),cols.max(); bw=bx1-bx0
ox=int(CX-(bx0+bx1)/2); oy=int(BASE-bottom)
# contact shadow / occlusion on velvet
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse([CX-bw*0.62,BASE-30,CX+bw*0.62,BASE+46],fill=190); sh=sh.filter(ImageFilter.GaussianBlur(34))
d2=Image.new('L',(W,H),0); ImageDraw.Draw(d2).rectangle([CX-bw*0.5,BASE-6,CX+bw*0.5,BASE+8],fill=230); d2=d2.filter(ImageFilter.GaussianBlur(8))
m=np.maximum(np.asarray(sh),np.asarray(d2)); s_=np.zeros((H,W,4),np.uint8); s_[...,:3]=(20,4,14); s_[...,3]=m
bg.alpha_composite(Image.fromarray(s_,'RGBA'))
# integrate bottle lighting with the darker set: gentle plum grade + warm rim light
P=np.asarray(prod).astype(float)
rgb=P[...,:3]/255
grade=np.array([0.93,0.86,0.92]); rgb=rgb*(0.82+0.18*rgb)*grade/ (grade.max())
edge=np.asarray(Image.fromarray(P[...,3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))).astype(float)
wrap=np.clip((P[...,3]-edge)/255,0,1)*0.45
rim=np.array([1.0,0.72,0.82]); rgb=rgb*(1-wrap[...,None])+rim*wrap[...,None]
# soft specular streak down the left shoulder of the glass
hh,ww=P.shape[:2]; Y,X=np.mgrid[0:hh,0:ww]
streak=np.exp(-((X-(bx0+bw*0.12))/(bw*0.025))**2)*((Y>bottom-bw*0.95)&(Y<bottom-bw*0.12))*0.18
rgb=np.clip(rgb+streak[...,None]*(P[...,3:4]/255),0,1)
P[...,:3]=rgb*255
prod=Image.fromarray(P.astype(np.uint8),'RGBA')
lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.paste(prod,(ox,oy),prod); bg.alpha_composite(lay)
# foreground violet leaves stay in front: none overlap the bottle at this placement
img=bg.convert('RGB')
# --- ingredient typography (white, minimalist sans) ---
WH='#FFFFFF'
def T(txt,x,y,anchor): return f'<path d="{text_path("jost.ttf",txt,x,y,62,0.12,anchor)}" fill="{WH}"/>'
o=T('OUD',150,560,'start')
o+=T('BLACK',1900,600,'end')+T('CHERRY',1900,676,'end')
o+=T('VIOLET',1560,2190,'start')+T('LEAF',1560,2266,'start')
open('notes.svg','w').write(svg_doc(W,H,o))
subprocess.run(['node','/tmp/claude-0/s/511909553380/scratchpad/bid/render.js',json.dumps([['notes.svg','notes.png',1,True]])],check=True)
tx=Image.open('notes.png').convert('RGBA')
shadow=Image.new('RGBA',tx.size,(0,0,0,0)); sa=np.asarray(tx)[...,3]
sd=np.zeros((H,W,4),np.uint8); sd[...,3]=(sa*0.55).astype(np.uint8)
shadow=Image.fromarray(sd,'RGBA').filter(ImageFilter.GaussianBlur(10))
img=img.convert('RGBA'); img.alpha_composite(shadow); img.alpha_composite(tx)
# final grade: vignette
out=np.asarray(img.convert('RGB')).astype(float)
v=0.78+0.22*np.exp(-(((xx-W/2)/(W*0.8))**2+((yy-H*0.5)/(H*0.75))**2))
out=np.clip(out*v[...,None],0,255).astype(np.uint8)
Image.fromarray(out).save('very_cherry_poster.png')
Image.fromarray(out).resize((800,1000)).save('prev.png')
