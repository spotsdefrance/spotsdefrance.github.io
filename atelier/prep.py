# prep(dossier, ciel, brume) : assemble l'image de fond
import numpy as np,cv2,glob,os
from voir import r as r_
def r(p):
    a=r_(p);return a if a.shape[0]==1080 or '/w' in p else cv2.resize(a,(1920,1080),interpolation=cv2.INTER_LINEAR)
H,W=1080,1920;y,x=np.mgrid[0:H,0:W].astype('f4')
def deg(P):return np.stack([np.interp(y[:,0],[p[0] for p in P],[p[1][k] for p in P]) for k in range(3)],1)[:,None,:].repeat(W,1).astype('f4')
def tache(cx,cy,rx,ry,col):return np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)[...,None]*np.array(col,'f4')
def ss(a,b,v):v=np.clip((v-a)/(b-a),0,1);return v*v*(3-2*v)
def prep(d,sky,hc,k,pw=1.,z0=0.,gain=1.,seuil=.8,halo=(.2,8),sat=1.05,nuit='nuit',lueur=None):
    a=r(f'{d}/b/{nuit}.exr');z=r(f'{d}/b/prof.exr')[...,:1];z=np.where(a[...,3:]>.5,z/np.maximum(a[...,3:],.5),20.);kk=k if not callable(k) else k(y)[...,None]
    h=1-np.exp(-(np.maximum(z-z0,0)/kk)**pw);A=a[...,3:];c=a[...,:3]*gain*(1-h)+hc*h*A+sky*(1-A)
    L=c.mean(-1,keepdims=True);c=np.maximum(L+(c-L)*sat,0);g=np.clip(c-seuil,0,None);c+=halo[0]*cv2.GaussianBlur(g,(0,0),halo[1])
    os.makedirs(d+'/p',exist_ok=True);c.astype('f4').tofile(d+'/p/fond.raw');z[...,0].astype('f4').tofile(d+'/p/prof.raw');(1-A[...,0]).astype('f4').tofile(d+'/p/cielm.raw')
    if lueur:
        l=r(f'{d}/b/{lueur}.exr')[...,:3]*(1-h);l+=.25*cv2.GaussianBlur(l,(0,0),10)+.2*cv2.GaussianBlur(l,(0,0),45);l.astype('f4').tofile(d+'/p/lueur.raw')
def sprites(d,pre,nom,n):
    F=sorted(glob.glob(f'{d}/b/{pre}[0-9][0-9][0-9].exr'));assert len(F)==n,len(F);np.stack([r(f) for f in F]).astype('f4').tofile(f'{d}/p/{nom}.raw')

def bruit(ech,g,oc=4,sx=1.):
    R=np.random.default_rng(g);o=np.zeros((H,W),'f4');a=1.
    for k in range(oc):
        n=R.normal(size=(int(H/ech*2**k)+3,int(W/(ech*sx)*2**k)+3)).astype('f4');o+=a*cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);a*=.5
    return o/o.std()
def etoiles(n,g,mx=1.,bas=700):
    R=np.random.default_rng(g);o=np.zeros((H,W,3),'f4')
    for _ in range(n):
        i,j=R.integers(2,bas),R.integers(2,W-2);v=mx*min(6,.10*(1/R.random())**.8);c=np.array([1,1,1])+R.uniform(-.22,.22)*np.array([1,0,-1]);o[i,j]+=c*v
    return cv2.GaussianBlur(o,(0,0),.75)*2.6
def monde_(d,camz,fov,shift,camy=0.): # position monde de chaque pixel (camera droite vers +y)
    z=r(f'{d}/b/prof.exr')[...,0]*1000;A=r(f'{d}/b/nuit.exr')[...,3];z=np.where(A>.5,z/np.maximum(A,.5),1e6);f=960/np.tan(np.radians(fov)/2);yh=540+shift*1920
    return (x-960)*z/f,z+camy,camz-z*(y-yh)/f,yh
def ecrit(d,nom,m):os.makedirs(d+'/p',exist_ok=True);np.ascontiguousarray(m).astype('f4').tofile(f'{d}/p/{nom}.raw')
