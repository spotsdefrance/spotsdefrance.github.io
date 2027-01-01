# geant.py : sculpte le geant endormi (distances signees + marching cubes) -> s16/geant.npz ; coordonnees locales, -y vers le spectateur
import numpy as np,sys,os
from skimage.measure import marching_cubes
from scipy.ndimage import zoom,gaussian_filter
R=np.random.default_rng(16);os.makedirs('s16',exist_ok=True)
def grille(lo,hi,h):
    n=[int((b-a)/h)+1 for a,b in zip(lo,hi)];return [ (lo[i]+h*np.arange(n[i],dtype='f4')).reshape([-1 if j==i else 1 for j in range(3)]) for i in range(3)],n
def ell(P,c,r):
    a=sum(((p-c_)/r_)**2 for p,c_,r_ in zip(P,c,r));b=sum(((p-c_)/r_**2)**2 for p,c_,r_ in zip(P,c,r));k=np.sqrt(a);return k*(k-1)/np.sqrt(np.maximum(b,1e-9))
def cap(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=np.array(a,'f4');b=np.array(b,'f4');d=b-a;t=np.clip(sum((p-a_)*d_ for p,a_,d_ in zip(P,a,d))/(d@d),0,1);return np.sqrt(sum((p-a_-d_*t)**2 for p,a_,d_ in zip(P,a,d)))-(ra+(rb-ra)*t)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def sm(a,b,k):return -su(-a,b,k)   # a moins b
def courbe(P,pts,r0,r1,D=None,k=1.,f=su):
    n=len(pts)-1
    for i in range(n):
        c=cap(P,pts[i],pts[i+1],r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n);D=c if D is None else f(D,c,k)
    return D
def bruit(n,h,ech,oc=4,g=0,etire=(1,1,1)):
    R=np.random.default_rng(g);o=np.zeros(n,'f4');a=1.
    for k in range(oc):
        m=[max(4,int(n[i]*h/(ech*etire[i])*2**k)+4) for i in range(3)];
        if max(m)>150:break
        q=zoom(R.normal(size=m).astype('f4'),[(n[i]+6)/m[i] for i in range(3)],order=2)[:n[0],:n[1],:n[2]];q=q[:n[0],:n[1],:n[2]];o+=a*q/q.std();a*=.5
    return o
def maille(D,lo,h):v,f,_,_=marching_cubes(D,0,spacing=(h,)*3);return v+np.array(lo,'f4'),f
def tete(h=.5):
    lo,hi=(-42,-56,-74),(42,46,54);P,n=grille(lo,hi,h);P=[np.broadcast_to(p,n) for p in P];x,y,z=P;X=np.abs(x);S=[X,y,z]
    D=ell(P,(0,8,16),(29,33,30));D=su(D,ell(P,(0,-5,-6),(23.5,25,33)),9);D=su(D,ell(P,(0,-9,-27),(18,18,13)),8)
    D=su(D,ell(S,(17,-19,-9),(9,9.5,8)),6)                                   # pommettes
    D=sm(D,ell(S,(11.5,-35,1.5),(8.6,8.2,6.6)),4.)                            # orbites
    D=su(D,ell(S,(11.3,-22.6,0),(9.2,8.0,6.8)),4.2)                          # paupieres
    D=su(D,ell(S,(13.2,-21.5,-6.2),(8.6,7.2,5.2)),3.)
    for t,r,pf in((0,.85,1.05),(3.1,.45,.7)):                                # fente de l'oeil clos, pli : entaille de profondeur constante
        L=[(11.3+9.0*np.sin(a),0,-2.2+t*1.25-2.6*np.cos(a)*(1 if t==0 else -.75)) for a in np.linspace(-1.35,1.35,14)];d=courbe([X,0*y,z],L,r,r,None,.3);D=sm(D,np.maximum(np.maximum(d,-(D+pf)),y+8),.7)
    D=courbe(S,[(3.5,-31,10.5),(10,-31,13.8),(17,-27,13),(22.5,-19,8.5)],3.7,2.8,D,3.5)  # arcades
    D=courbe(P,[(0,-29,13),(0,-34,3),(0,-39,-8)],3.4,5.4,D,3.2);D=su(D,ell(S,(5.2,-33.5,-9),(4.0,5.2,3.8)),1.8) # nez
    D=sm(D,ell(S,(3.1,-36,-13.2),(1.6,2.6,1.5)),1.)
    D=courbe(S,[(7,-32,-9),(12,-28,-15),(15,-24,-22)],.9,.7,D,2.6,sm)         # sillon de la joue
    D=su(D,ell(P,(0,-29,-19.2),(9,4.6,2.7)),1.6);D=su(D,ell(P,(0,-28.5,-24.4),(7.4,4.8,2.9)),1.6)
    D=courbe(S,[(0,-34,-21.9),(5,-33,-21.6),(10.5,-28,-20.6)],.75,.6,D,1.1,sm)
    for a,zz in((0,20),(1,24),(2,28)):D=courbe(S,[(0,-26.5+a*1.6,zz-1),(8,-25.5+a*1.6,zz),(18,-19.5+a*1.9,zz-1.5)],.7,.5,D,1.8,sm) # rides
    D=sm(su(D,ell(S,(29,6,-1),(4.5,9,12)),3),ell(S,(33,4,-1),(3,5,7.5)),2)    # oreilles
    return D,P,n,lo
def strands():
    L=[]
    for s in(-1,1):
        for k in range(24): # moustache puis barbe, meches epaisses qui coulent
            a=k/23;x0=s*(1.2+22.5*a**.9);y0=-30+17*a**2.;z0=-27.2+19*a**2;l=46-16*a+R.uniform(-5,5);p=np.array([x0,y0,z0],'f4');d=np.array([s*(.06+.42*a),-.30+.15*a,-1.]);pts=[p.copy()];ph=R.uniform(0,6)
            for i in range(9):d=d+np.array([.16*np.sin(i*.9+ph),(-.10 if i<4 else .06),0]);p=p+d/np.linalg.norm(d)*l/9;pts.append(p.copy())
            L.append((pts,2.1+R.uniform(-.3,.8),.5))
        for k in range(6):pts=[np.array([s*(.8+k*.3),-34.2+k*.25,-15.2-k*.55])];L.append(([pts[0],pts[0]+[s*5,.3,-1.1],pts[0]+[s*(10+k*.5),3.,-4.4-k],pts[0]+[s*(13.5+k*.6),5,-12-2*k],pts[0]+[s*(14+k),3.5,-22-2.5*k],pts[0]+[s*(12.5+k*1.2),2,-31-3*k]],1.55,.4))
    return L
def rot(v,ax,a,c=(0,0,0)):
    c=np.array(c);v=v-c;i,j=[(1,2),(2,0),(0,1)][ax];ca,sa=np.cos(a),np.sin(a);w=v.copy();w[:,i]=ca*v[:,i]-sa*v[:,j];w[:,j]=sa*v[:,i]+ca*v[:,j];return w+c
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else .7;O={}
    D,P,n,lo=tete(h);b1=bruit(n,h,26,4,1);b2=bruit(n,h,9,3,2,(1.6,1.6,.5));D1=D+.34*b1+.20*b2
    B=None
    for pts,r0,r1 in strands():B=courbe(P,pts,r0,r1,B,.55)
    B=B+.06*b2
    T=lambda v:rot(rot(v,1,.17,(0,0,-25)),2,-.16)
    for nm,Q in(('tete',D1),('barbe',B)):v,f=maille(Q,lo,h);O[nm+'v']=T(v);O[nm+'f']=f;print(nm,len(v))
    del D,D1,B,P
    hb=h*1.5;lo,hi=(-150,-62,-72),(150,190,52);P,n=grille(lo,hi,hb);P=[np.broadcast_to(p,n) for p in P]
    C=ell(P,(6,100,-26),(104,80,64));C=su(C,ell(P,(-74,62,-18),(38,38,36)),22);C=su(C,ell(P,(84,64,-18),(38,38,36)),22);C=su(C,ell(P,(4,30,-22),(34,34,30)),16)
    C=su(C,cap(P,(-84,52,-20),(-108,-4,-52),27,21),12);C=su(C,cap(P,(94,54,-20),(116,0,-54),27,21),12)
    A=cap(P,(-108,-6,-54),(6,-33,-50),20,13.5);A=su(A,cap(P,(-100,-4,-50),(-50,-18,-47),15,14),8)
    A2=cap(P,(116,-4,-55),(40,-27,-52),20,15);C=su(C,A2,6);C=su(C,A,5)
    # main posee sur l'autre bras
    C=su(C,ell(P,(26,-34,-42),(17,12,8)),6)
    for k in range(4):q=np.array([36,-49+k*7.2,-41.5+k*2.6]);l=(21,26,27,23)[k]/24;C=courbe(P,[q-[8,0,0],q+[5*l,-.8,2.6],q+[14*l,-1.6,1.8],q+[22*l,-2.6,-3.2],q+[25*l,-3.6,-10]],4.0,3.0,C,.7)
    C=courbe(P,[(14,-44,-45),(22,-53,-50),(31,-56,-56),(37,-56,-62)],4.6,3.3,C,1.4)
    for k in range(3):C=courbe(P,[(-92+k*9,-27+k*-2,-44),(-84+k*9,-33+k*-2,-58)],.5,.4,C,3.,sm) # plis
    C=C+1.15*bruit(n,hb,48,4,5)+.55*bruit(n,hb,16,3,6,(1.8,1.8,.45))
    v,f=maille(C,lo,hb);O['corpsv']=v;O['corpsf']=f;print('corps',len(v))
    np.savez('s16/geant.npz',**{k:a.astype('f4' if k[-1]=='v' else 'i4') for k,a in O.items()})
