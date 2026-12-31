from prep import *
from voir import r as r_
import json,os
yh=540-.078*1920;f0=960/np.tan(np.radians(33))
G=np.random.default_rng(9);P3=G.normal(size=(64,64,64)).astype('f4')
def b3(X,Y,Z): # bruit de valeur lisse 3D
    o=0;I=[np.floor(q).astype(int) for q in(X,Y,Z)];U=[q-i for q,i in zip((X,Y,Z),I)];U=[u*u*(3-2*u) for u in U]
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+P3[(I[0]+a)%64,(I[1]+b)%64,(I[2]+c)%64]*(U[0] if a else 1-U[0])*(U[1] if b else 1-U[1])*(U[2] if c else 1-U[2])
    return o
def fb(X,Y,Z,n):
    s=0;a=1.
    for k in range(n):s=s+a*b3(X*2**k+7*k,Y*2**k+3*k,Z*2**k+11*k);a*=.54
    return s
EX,EY,ER=1398,158,122
def terre():
    q=ER+34;yy,xx=np.mgrid[EY-q:EY+q,EX-q:EX+q].astype('f4');dx,dy=(xx+.0-EX)/ER,(yy-EY)/ER;d2=dx*dx+dy*dy;d=np.sqrt(d2);nz=np.sqrt(np.maximum(0,1-d2));a=.42;X,Y=dx*np.cos(a)-dy*np.sin(a),dx*np.sin(a)+dy*np.cos(a);Zz=nz
    w=.35*fb(X*2+9,Y*2+4,Zz*2+30,3);c=fb(X*1.45+20.3+w,Y*1.45+14.1+w,Zz*1.45+5.2,7);t=ss(.34,.46,c)[...,None];ar=ss(-.6,.9,fb(X*2.3+40,Y*2.3+9,Zz*2.3,4)+1.1*(np.abs(np.abs(Y)-.32)<.16)-.3)[...,None]
    mer=np.array([.012,.050,.135],'f4')+np.array([.01,.07,.09],'f4')*ss(.05,.40,c)[...,None];sol=np.array([.050,.095,.045],'f4')*(1-ar)+np.array([.24,.18,.11],'f4')*ar;gl=ss(.80,.93,np.abs(Y)+.05*fb(X*6+5,Y*6+5,Zz*6+5,3))[...,None];col=(mer*(1-t)+sol*t)*(1-gl)+np.array([.75,.80,.85],'f4')*gl
    u=.55*fb(X*2.2+3,Y*4+8,Zz*2.2+17,3);n=fb(X*2.4+u+50,Y*5.2+u+33,Zz*2.4+12,7);cl=ss(.15,1.55,n+.35*np.cos(Y*9))[...,None]*.92
    col=col*(1-cl)+np.array([.86,.88,.90],'f4')*cl
    L=np.array([-.86,-.30,.42]);L/=np.linalg.norm(L);l=dx*L[0]+dy*L[1]+nz*L[2];jour=ss(-.10,.35,l)[...,None]*np.maximum(.0,l*.85+.18)[...,None];sp=np.maximum(0,dx*(L[0])*.5+dy*L[1]*.5+nz*np.sqrt((1+L[2])/2))**40
    im=col*jour*1.75*np.array([1,.99,.97],'f4')+(1-t)*(1-cl)*sp[...,None]*.18+np.array([.0015,.003,.007],'f4')
    fr=(1-nz)**2.6;im=im*(1-.45*fr[...,None])+np.array([.16,.40,.95],'f4')*(fr*np.maximum(0,l*.9+.28))[...,None]*1.15
    A=np.clip((1-d)*ER+.5,0,1)[...,None];halo=np.array([.10,.27,.70],'f4')*(np.exp(-np.maximum(0,d-1)/.045)*.55+np.exp(-np.maximum(0,d-1)/.18)*.10)[...,None]*np.clip(-dx*.8-dy*.3+.45,0,1)[...,None]
    halo=halo*ss(q/ER-.01,1.0+.10,np.maximum(d,1.0+.10-.0))[...,None] if 0 else halo*np.clip((q/ER-np.maximum(np.abs(dx),np.abs(dy)))/.16,0,1)[...,None]
    return q,im,A,halo
q,im,A,ha=terre()
vl=np.exp(-(((x-520)*.42+(y-250)*.9)/150)**2)[...,None]*ss(-1.2,1.5,bruit(210,5,5,1.6))[...,None]*(1-.55*ss(.2,1.8,bruit(80,9,4)))[...,None]
sky=deg([(0,(.0035,.005,.013)),(430,(.010,.015,.032)),(1080,(.012,.018,.035))])+vl*np.array([.020,.021,.036],'f4')+etoiles(1500,3,.62,520)+etoiles(3000,8,.22,520)*vl*2.
s=sky[EY-q:EY+q,EX-q:EX+q];s[:]=(s+ha)*(1-A)+im*A
hc=deg([(0,(.05,.075,.13)),(430,(.105,.145,.22)),(1080,(.07,.10,.15))])+tache(1100,440,900,260,(.075,.060,.035))
z=r_('s15/b/prof.exr')
prep('s15',sky,hc,1.05,1.05,.06,1.0,seuil=.8,halo=(.32,11),sat=1.06)
# au-dela du rebord : pas d'air, gris nets sous le ciel noir
zz=np.fromfile('s15/p/prof.raw','f4').reshape(H,W);a=r('s15/b/nuit.exr');fo=np.fromfile('s15/p/fond.raw','f4').reshape(H,W,3);A_=a[...,3:];ext=ss(.50,.62,zz)[...,None]*(A_>.02);net=a[...,:3]*.80*(1-.20*ss(1.5,6,zz)[...,None])+np.array([.012,.017,.03],'f4')*A_+sky*(1-A_);fo=fo*(1-ext)+net*ext;fo.astype('f4').tofile('s15/p/fond.raw')
m=r('s15/b/masque.exr');X,Y,Z,_=monde_('s15',47,66,-.078)
ecrit('s15','eau',cv2.GaussianBlur(((m[...,2]>.5)&(Y>100)).astype('f4'),(0,0),.8)*2.2)
pr=np.clip(60/np.maximum(zz*1000,20),0,1.5);ecrit('s15','herbe',cv2.GaussianBlur(cv2.dilate(m[...,1],np.ones((3,3))),(0,0),2.5)*1.3*pr)
S=['expo 1.12',f'eau {yh} 1 1 .4 .16','herbe 150 .5']
if os.path.exists('s15/b/mono.exr'):
    ecrit('s15','mono',r_('s15/b/mono.exr'));ecrit('s15','diri',r_('s15/b/diri.exr'));ecrit('s15','nav',r_('s15/b/nav.exr'));S+=['sprite mono 1200 120 1','sprite diri 480 300 1','sprite nav 120 200 1']
    (xa,ya,za),(xb,yb,zb)=json.load(open('s15/pts.json'))['mono'];k=f0/205*60/1200;yy=yh+f0*(47-17-1.9)/205;h_=' .10 .10 .14 .20 0 1 0'
    for t0,d_,s_ in((12,46,0),(92,46,1),(168,46,0)):P,Q=(xa,xb) if s_==0 else (xb,xa);S.append(f'vol 0 {t0} {d_} {P} {yy:.1f} {Q} {yy:.1f} 0 {k:.4f} {k:.4f} {s_} 9 .2035{h_}')
    S.append('vol 1 30 200 2060 372 -140 300 14 .30 .36 1 9 .245 .16 .10 .14 .20 5 1 .10')
    S+=['vol 2 60 62 1120 392 1010 -40 0 .10 .06 0 9 .9 .0 0 0 0 0 1 0','vol 2 186 62 240 392 330 -40 0 .09 .05 0 9 .9 .0 0 0 0 0 1 0']
S+=['poudre 60 -50 480 1950 1050 6 -4 .7 1.5 40 20 .60 .42 .18 1']
open('s15/scene.txt','w').write('\n'.join(S)+'\n')
