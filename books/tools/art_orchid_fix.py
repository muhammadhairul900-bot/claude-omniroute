from PIL import Image, ImageDraw
import numpy as np
def fix_orchid(src,out):
    a0=np.array(Image.open(src)); d=a0<128
    def fit(P):
        P=np.array(P,float); mu=P.mean(0); _,_,vt=np.linalg.svd(P-mu); return vt[0]
    YU=2511; XL=2073     # trim the ragged cut ends back to here
    up_in,up_out=[],[]
    for y in range(2470,YU+1):
        xs=np.nonzero(d[y,2150:2300])[0]+2150; up_in.append((xs.min(),y)); up_out.append((xs.max(),y))
    lo_in,lo_out=[],[]
    for x in range(2030,XL+1):
        ys=np.nonzero(d[2580:2700,x])[0]+2580; lo_in.append((x,ys.min())); lo_out.append((x,ys.max()))
    def tang(P,tw):
        t=fit(P[-30:]); return t if np.dot(t,tw)>0 else -t
    ui,uo=np.array(up_in[-1],float),np.array(up_out[-1],float)
    li,lo=np.array(lo_in[-1],float),np.array(lo_out[-1],float)
    tui,tuo=tang(up_in,(-1,1)),tang(up_out,(-1,1)); tli,tlo=tang(lo_in,(1,-.5)),tang(lo_out,(1,-.5))
    def bez(P0,t0,P3,t3,n=300):
        D=np.linalg.norm(P3-P0); L=0.38*D; P1=P0+L*t0; P2=P3+L*t3; T=np.linspace(0,1,n)[:,None]
        return (1-T)**3*P0+3*(1-T)**2*T*P1+3*(1-T)*T*T*P2+T**3*P3
    b=3
    inner=np.r_[[ui-b*tui],bez(ui,tui,li,tli),[li-b*tli]]; outer=np.r_[[uo-b*tuo],bez(uo,tuo,lo,tlo),[lo-b*tlo]]
    a=a0.copy()
    a[YU+1:2560,2150:2300]=255          # remove ragged stub ends inside the gap box
    a[2580:2700,XL+1:2120]=255
    x0,y0,x1,y1=2040,2470,2270,2690; S=4
    L_=Image.new('L',((x1-x0)*S,(y1-y0)*S),255)
    ImageDraw.Draw(L_).polygon([((x-x0)*S,(y-y0)*S) for x,y in np.r_[inner,outer[::-1]]],fill=0)
    L_=np.array(L_.resize((x1-x0,y1-y0),Image.LANCZOS))
    a[y0:y1,x0:x1]=np.minimum(a[y0:y1,x0:x1],L_)
    Image.fromarray(a).save(out)
if __name__=='__main__':
    import sys; fix_orchid(sys.argv[1],sys.argv[2])
