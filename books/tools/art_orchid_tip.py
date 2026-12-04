# Close the orchid's top petal: in the source art its tip was cut off by the image's top edge.
# Adds PAD rows of white above, extends both outline strokes along their own direction until they meet.
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
PAD=80
def fit(P):
    P=np.array(P,float); A=np.c_[P[:,1],np.ones(len(P))]; return np.linalg.lstsq(A,P[:,0],rcond=None)[0]
def close_tip(src,out):
    n=np.array(Image.open(src)); d=n<128
    E={k:[] for k in ('lo','li','ri','ro')}
    for y in range(0,60):
        xs=np.nonzero(d[y,1200:1700])[0]+1200
        runs=[r for r in np.split(xs,np.nonzero(np.diff(xs)>1)[0]+1) if len(r)>5]
        a,b=runs; E['lo'].append((a[0],y)); E['li'].append((a[-1],y)); E['ri'].append((b[0],y)); E['ro'].append((b[-1],y))
    F={k:fit(v) for k,v in E.items()}
    def meet(l,r):
        (m1,c1),(m2,c2)=F[l],F[r]; y=(c2-c1)/(m1-m2); return np.array([m1*y+c1,y])
    O=meet('lo','ro'); I=meet('li','ri')
    S=4; H,W=n.shape; out_img=np.full((H+PAD,W),255,np.uint8); out_img[PAD:]=n
    # draw region from y=-PAD..y=6 (overlap a few rows into the existing strokes)
    x0,x1=1250,1620; yt,yb=-PAD,50; yc=30   # shape drawn to row 50, pasted only to row 30
    def P(x,y): return ((x-x0)*S,(y-yt)*S)
    def xat(k,y): m,c=F[k]; return m*y+c
    outer=Image.new('L',((x1-x0)*S,(yb-yt)*S),0); inner=outer.copy()
    ImageDraw.Draw(outer).polygon([P(xat('lo',yb),yb),P(*O),P(xat('ro',yb),yb)],fill=255)
    ImageDraw.Draw(inner).polygon([P(xat('li',yb),yb),P(*I),P(xat('ri',yb),yb)],fill=255)
    r=7*S; yy,xx=np.mgrid[-r:r+1,-r:r+1]
    o=ndi.binary_opening(np.array(outer)>0,structure=(xx**2+yy**2)<=r*r)   # gently rounded tip, like the other petals
    stroke=Image.fromarray((~(o & ~(np.array(inner)>0))*255).astype(np.uint8)).resize((x1-x0,yb-yt),Image.LANCZOS)
    s=np.array(stroke)[:PAD+yc]; reg=out_img[0:PAD+yc,x0:x1]
    out_img[0:PAD+yc,x0:x1]=np.minimum(reg,s)
    Image.fromarray(out_img).save(out); print('tip outer',O.round(1),'inner',I.round(1))
if __name__=='__main__': close_tip(sys.argv[1],sys.argv[2])
