import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
def clean(src,out,y0):
    a=np.array(Image.open(src)).astype(np.uint8)
    dark=a<200
    thick=ndi.binary_opening(a<128,structure=np.ones((9,9)))
    thick=ndi.binary_closing(thick,structure=np.ones((5,5)))
    lab,n=ndi.label(~thick)
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    outside=np.isin(lab,list(border))
    near=ndi.binary_dilation(thick,iterations=1)
    rm=dark & outside & ~near
    rm[:y0]=False
    rm=ndi.binary_dilation(rm,iterations=3)&outside&~thick
    b=a.copy(); b[rm]=255
    # soften the 1px seam left on the outline edge
    Image.fromarray(b).save(out); return rm
if __name__=='__main__':
    rm=clean(sys.argv[1],sys.argv[2],int(sys.argv[3])); print('removed',rm.sum())

def smooth_bumps(path,y0,r=8):
    a=np.array(Image.open(path)).astype(np.uint8); dark=a<200
    yy,xx=np.mgrid[-r:r+1,-r:r+1]; disk=(xx**2+yy**2)<=r*r
    opened=ndi.binary_opening(dark,structure=disk)
    lab,n=ndi.label(~dark)
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    outside=np.isin(lab,list(border))
    nearout=ndi.binary_dilation(outside,iterations=6)
    bump=dark & ~opened & nearout
    lab2,n2=ndi.label(bump); sizes=ndi.sum(bump,lab2,range(1,n2+1))
    keep=np.isin(lab2,[i+1 for i,s in enumerate(sizes) if s<400])   # only small bumps
    keep[:y0]=False
    a[ndi.binary_dilation(keep,iterations=1)&~opened]=255
    Image.fromarray(a).save(path); return keep.sum()

def flatten(path,centres,r=8,win=40):
    a=np.array(Image.open(path)).astype(np.uint8); dark=a<200
    yy,xx=np.mgrid[-r:r+1,-r:r+1]; disk=(xx**2+yy**2)<=r*r
    opened=ndi.binary_opening(dark,structure=disk)
    lab,n=ndi.label(~dark)
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    outside=np.isin(lab,list(border)); interior=~dark&~outside
    dout=ndi.distance_transform_edt(~outside); din=ndi.distance_transform_edt(~interior)
    m=np.zeros_like(dark)
    for x,y in centres: m[y-win:y+win,x-win:x+win]=True
    kill=m & ~opened & (a<255) & (dout<din)
    a[kill]=255; Image.fromarray(a).save(path); return kill.sum()

def linefix(path,centres,w=40,core=14):
    a=np.array(Image.open(path)).astype(np.float32); dark=a<128
    lab,n=ndi.label(~dark)
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    outside=np.isin(lab,list(border))
    edge=dark & ndi.binary_dilation(outside)
    for cx,cy in centres:
        ys,xs=np.nonzero(edge[cy-w:cy+w,cx-w:cx+w]); xs=xs+cx-w; ys=ys+cy-w
        far=np.hypot(xs-cx,ys-cy)>core
        P=np.c_[xs[far],ys[far]].astype(float); mu=P.mean(0)
        _,_,vt=np.linalg.svd(P-mu); nrm=vt[1]
        # outward normal points toward outside pixels
        oy,ox=np.nonzero(outside[cy-w:cy+w,cx-w:cx+w]); o=np.c_[ox+cx-w,oy+cy-w].mean(0)
        if np.dot(o-mu,nrm)<0: nrm=-nrm
        Y,X=np.mgrid[cy-core-6:cy+core+6,cx-core-6:cx+core+6]
        dist=(X-mu[0])*nrm[0]+(Y-mu[1])*nrm[1]
        sub=a[Y,X]
        # beyond the fitted edge: white; within 1px: antialias
        sub=np.where(dist>1.0,255,np.where(dist>0,np.maximum(sub,255*dist),sub))
        a[Y,X]=sub
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(path)
