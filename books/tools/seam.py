import numpy as np, sys, time
from PIL import Image
from scipy import ndimage as ndi
def energy(g):
    return np.abs(ndi.sobel(g,0))+np.abs(ndi.sobel(g,1))
def find_seams(img, k, protect=None):
    """vertical seams (add columns). img HxWx3 float. returns list of seams as original col indices per row"""
    H,W=img.shape[:2]
    g=img.mean(2)
    E=energy(g)
    # dilate energy so seams stay away from detail
    E=ndi.maximum_filter(E,size=7)
    if protect is not None: E=E+protect
    idx=np.tile(np.arange(W),(H,1))
    seams=[]
    rows=np.arange(H)
    for s in range(k):
        h,w=E.shape
        M=E.copy()
        back=np.zeros((h,w),np.int8)
        for r in range(1,h):
            p=M[r-1]
            l=np.r_[np.inf,p[:-1]]; rr=np.r_[p[1:],np.inf]
            st=np.vstack([l,p,rr]); a=st.argmin(0)
            M[r]+=st[a,np.arange(w)]; back[r]=a-1
        c=np.empty(h,int); c[-1]=M[-1].argmin()
        for r in range(h-1,0,-1): c[r-1]=c[r]+back[r,c[r]]
        seams.append(idx[rows,c].copy())
        keep=np.ones((h,w),bool); keep[rows,c]=False
        E=E[keep].reshape(h,w-1); idx=idx[keep].reshape(h,w-1)
        # raise energy around removed seam so the next ones spread out
        cc=np.clip(c,0,w-2)
        for d in range(-3,3):
            E[rows,np.clip(cc+d,0,w-2)]+=40
    return seams
def insert(img,seams):
    H,W,_=img.shape
    cnt=np.zeros((H,W),int)
    for sm in seams: cnt[np.arange(H),sm]+=1
    out=[]
    for r in range(H):
        row=img[r]; reps=cnt[r]+1
        nxt=np.r_[row[1:],row[-1:]]
        avg=(row+nxt)/2
        new=np.repeat(row,reps,axis=0)
        # make inserted copies the average for smoothness
        pos=np.cumsum(reps)-1
        ins=np.repeat(cnt[r]>0,reps)&~np.isin(np.arange(new.shape[0]),pos-cnt[r]*0-0) if False else None
        out.append(new)
    return np.stack(out)
if __name__=='__main__':
    src,dst,newH=sys.argv[1],sys.argv[2],int(sys.argv[3])
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    t=im.transpose(1,0,2)  # add rows -> add columns in transposed
    k=newH-im.shape[0]
    sc=2  # find seams at reduced res then scale
    small=np.asarray(Image.fromarray(t.astype(np.uint8)).resize((t.shape[1]//sc,t.shape[0]//sc),Image.LANCZOS)).astype(np.float32)
    t0=time.time(); seams=find_seams(small, int(np.ceil(k/sc))); print('seams',len(seams),time.time()-t0)
    # upscale seams: each small seam -> sc columns at full res
    H=t.shape[0]; full=[]
    for sm in seams:
        rr=np.minimum(np.arange(H)//sc, len(sm)-1)
        base=sm[rr]*sc
        for j in range(sc): full.append(np.minimum(base+j,t.shape[1]-1))
    full=full[:k]
    out=insert(t,full)
    out=out.transpose(1,0,2)
    # soften the stair-steps from low-res seams slightly via small vertical blur only on inserted rows: skip
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(dst,quality=95)
    print(out.shape)
