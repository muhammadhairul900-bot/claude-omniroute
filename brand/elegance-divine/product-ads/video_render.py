import numpy as np, cv2, subprocess, math, sys
rng=np.random.default_rng(7)
OW,OH,FPS,DUR=1080,1920,30,13.0
plate=cv2.cvtColor(cv2.imread('plate.png'),cv2.COLOR_BGR2RGB).astype(np.float32)/255
btl=cv2.imread('bottle.png',cv2.IMREAD_UNCHANGED); btl=cv2.cvtColor(btl,cv2.COLOR_BGRA2RGBA).astype(np.float32)/255
prodA=cv2.imread('product.png',cv2.IMREAD_UNCHANGED)[...,3].astype(np.float32)/255
uu,vv=np.meshgrid(np.arange(OW,dtype=np.float32),np.arange(OH,dtype=np.float32))
def ss(e0,e1,x): t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
def ease(t): return 0.5-0.5*math.cos(math.pi*min(max(t,0),1))
# shots: (t0,t1, (cx,cy,z) start, end)
SHOTS=[(0.0,2.9,(700,930,1.9),(960,1220,1.5)),
       (2.4,5.4,(1024,1640,1.04),(1024,1580,1.42)),
       (4.9,7.9,(990,1060,2.2),(1070,1120,2.35)),
       (7.4,10.4,(880,1580,1.52),(1160,1560,1.3)),
       (9.9,13.0,(1024,1560,1.13),(1024,1545,1.03))]
XF=0.5
def cam(sh,t):
    t0,t1,a,b=sh; k=ease((t-t0)/(t1-t0)); return [a[i]+(b[i]-a[i])*k for i in range(3)]
def petal_sprite(n=160):
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); x=(xx-n/2)/(n/2); y=(yy-n/2)/(n/2)
    # teardrop petal with a notch at the tip
    r=np.sqrt((x/0.62)**2+((y+0.15)/0.95)**2)
    notch=np.exp(-((x/0.12)**2+((y+0.95)/0.18)**2))
    a=np.clip((1-r)*6,0,1)*(1-np.clip(notch*1.6,0,1))
    col=np.dstack([np.full_like(x,1.0),0.80+0.15*(1-r),0.86+0.1*(1-r)])
    col[...,1]-=0.18*np.clip(1-((y-0.7)**2+x**2)*3,0,1)  # deeper pink at the base
    return np.dstack([np.clip(col,0,1),a]).astype(np.float32)
PS=petal_sprite()
NP=26
petals=[dict(x=rng.uniform(-0.1,1.1)*OW,y0=rng.uniform(-1.2,1.0)*OH,v=rng.uniform(70,160),sz=rng.uniform(22,70),
             sw=rng.uniform(20,60),fr=rng.uniform(0.2,0.6),ph=rng.uniform(0,6.28),rot=rng.uniform(0,360),vr=rng.uniform(-60,60)) for _ in range(NP)]
for p in petals: p['blur']=0 if p['sz']<45 else int((p['sz']-40)/8)*2+1
SPK=[(1010,1160),(950,1150),(1100,1175),(1300,1000),(1460,1060),(1560,1020),(1240,1120),(1060,960),(640,1500),(1400,1700)]
spk_ph=rng.uniform(0,6.28,len(SPK))
BOK=[dict(x=rng.uniform(300,1750),y=rng.uniform(250,1500),r=rng.uniform(14,40),ph=rng.uniform(0,6.28)) for _ in range(18)]
def render_shot(sh,t):
    cx,cy,z=cam(sh,t)
    s=(3072/z)/OH
    X=cx+(uu-OW/2)*s; Y=cy+(vv-OH/2)*s
    # depth parallax for the backdrop: far wall drifts slower than pedestal/bottle
    w=ss(1450,2050,Y)
    par_x=-(cx-1024)*0.13; par_y=-(cy-1500)*0.06
    Xb=X+par_x*(1-w); Yb=Y+par_y*(1-w)
    # backdrop ribbon (top right) sways
    m=ss(1450,1750,Xb)*(1-ss(500,900,Yb))
    Xb=Xb+m*6*np.sin(2*np.pi*0.35*t+Yb/140); Yb=Yb+m*4*np.cos(2*np.pi*0.3*t+Xb/160)
    bg=cv2.remap(plate,Xb,Yb,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    # bokeh behind the bottle
    for b in BOK:
        by=b['y']-14*t; bx=b['x']+8*math.sin(t*0.5+b['ph'])
        u=(bx-cx)/s+OW/2; v=(by-cy)/s+OH/2; r=b['r']/s
        if -60<u<OW+60 and -60<v<OH+60:
            al=0.10+0.08*math.sin(t*1.3+b['ph'])
            d=np.sqrt((uu-u)**2+(vv-v)**2) if False else None
            x0,x1=int(max(0,u-r*2)),int(min(OW,u+r*2)); y0,y1=int(max(0,v-r*2)),int(min(OH,v+r*2))
            if x1>x0 and y1>y0:
                dd=np.sqrt((uu[y0:y1,x0:x1]-u)**2+(vv[y0:y1,x0:x1]-v)**2)
                disk=np.clip((r-dd)/(r*0.25),0,1)[...,None]*al
                bg[y0:y1,x0:x1]=bg[y0:y1,x0:x1]*(1-disk)+np.array([1,0.88,0.9],np.float32)*disk
    # bottle layer with ribbon sway (ribbon anchored at the collar ~x1180)
    rm=ss(1180,1660,X)*ss(930,980,Y)*(1-ss(1230,1280,Y))
    Xp=X+rm*2.5*np.sin(2*np.pi*0.45*t+X/150)
    Yp=Y+rm*7*np.sin(2*np.pi*0.45*t+X/130)
    fg=cv2.remap(btl,Xp,Yp,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    pa=cv2.remap(prodA,Xp,Yp,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    img=bg*(1-fg[...,3:4])+fg[...,:3]*fg[...,3:4]
    # moving light sweeps across the glass
    for (ts,te) in ((2.9,4.6),(5.4,7.2),(10.6,12.3)):
        if ts<=t<=te:
            k=(t-ts)/(te-ts); p=500+k*1500
            band=np.exp(-(((X-0.45*(Y-1500))-p)/55)**2)*math.sin(math.pi*k)
            img=img+(band*pa*0.33)[...,None]*np.array([1,0.97,0.95],np.float32)
    # twinkling sparkles on collar/ribbon
    for (sx,sy),ph in zip(SPK,spk_ph):
        a=max(0,math.sin(t*2.2+ph))**6
        if a<0.02: continue
        u=(sx-cx)/s+OW/2; v=(sy-cy)/s+OH/2
        if not(0<u<OW and 0<v<OH): continue
        L=28/s**0.5*a+6
        x0,x1=int(max(0,u-L)),int(min(OW,u+L)); y0,y1=int(max(0,v-L)),int(min(OH,v+L))
        du=uu[y0:y1,x0:x1]-u; dv=vv[y0:y1,x0:x1]-v
        star=(np.exp(-(du/1.6)**2-(dv/L*3)**2)+np.exp(-(dv/1.6)**2-(du/L*3)**2)+np.exp(-(du**2+dv**2)/(L*0.35)**2))*a*0.9
        img[y0:y1,x0:x1]+=star[...,None]*np.array([1,0.95,0.9],np.float32)
    return img
def petals_layer(img,t,amount):
    if amount<=0: return img
    for p in petals:
        y=(p['y0']+p['v']*t)%(OH*1.3)-OH*0.15
        x=p['x']+p['sw']*math.sin(2*math.pi*p['fr']*t+p['ph'])
        sz=int(p['sz']); 
        spr=cv2.resize(PS,(sz,sz),interpolation=cv2.INTER_AREA)
        ang=p['rot']+p['vr']*t
        sq=0.55+0.45*abs(math.cos(math.radians(ang*1.7)))  # tumbling
        M=cv2.getRotationMatrix2D((sz/2,sz/2),ang,1.0); M[:,0]*=1; 
        spr=cv2.resize(spr,(sz,max(2,int(sz*sq))))
        S=int(sz*1.5); out=np.zeros((S,S,4),np.float32)
        oy=(S-spr.shape[0])//2; ox=(S-sz)//2; out[oy:oy+spr.shape[0],ox:ox+sz]=spr
        out=cv2.warpAffine(out,cv2.getRotationMatrix2D((S/2,S/2),ang,1.0),(S,S))
        if p['blur']>1: out=cv2.GaussianBlur(out,(p['blur'],p['blur']),0)
        x0=int(x-S/2); y0=int(y-S/2)
        a0,b0=max(0,x0),max(0,y0); a1,b1=min(OW,x0+S),min(OH,y0+S)
        if a1<=a0 or b1<=b0: continue
        o=out[b0-y0:b1-y0,a0-x0:a1-x0]; al=o[...,3:4]*0.9*amount
        img[b0:b1,a0:a1]=img[b0:b1,a0:a1]*(1-al)+o[...,:3]*al
    return img
vig=(0.80+0.20*np.exp(-(((uu-OW/2)/(OW*0.75))**2+((vv-OH*0.52)/(OH*0.7))**2)))[...,None].astype(np.float32)
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','video.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS)
for i in range(N):
    t=i/FPS
    acts=[(sh, 1.0) for sh in SHOTS if sh[0]<=t<=sh[1]]
    frame=None; wsum=0
    layers=[]
    for sh in SHOTS:
        t0,t1=sh[0],sh[1]
        if t<t0 or t>t1: continue
        wgt=1.0
        if sh is not SHOTS[0] and t<t0+XF: wgt=ease((t-t0)/XF)
        layers.append((sh,wgt))
    # later shot fades in over the earlier one
    img=render_shot(layers[0][0],t)
    for sh,wgt in layers[1:]:
        img=img*(1-wgt)+render_shot(sh,t)*wgt
    pet=1.0 if (t<3.0 or t>7.6) else 0.35
    img=petals_layer(img,t,pet)
    # soft bloom
    hi=np.clip(img-0.78,0,1); img=img+cv2.GaussianBlur(hi,(0,0),18)*0.6
    img=img*vig
    img=img+rng.normal(0,0.008,img.shape[:2]).astype(np.float32)[...,None]
    fade=min(1,ease(t/1.0))*min(1,ease((DUR-t)/0.7))
    img=np.clip(img*fade,0,1)
    ff.stdin.write((img*255+0.5).astype(np.uint8).tobytes())
    if i%30==0: print(i,flush=True)
ff.stdin.close(); ff.wait()
