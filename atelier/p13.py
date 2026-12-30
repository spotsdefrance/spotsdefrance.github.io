from prep import *
from voir import r as r_
import json
J=json.load(open('s13/pts.json'));yh=540-.012*1920
MX,MY,MR=1352,196,136
sky=deg([(0,(.010,.018,.055)),(260,(.022,.042,.115)),(560,(.075,.115,.235)),(1080,(.09,.13,.24))])+tache(MX,MY,620,430,(.060,.080,.130))+tache(MX,MY,260,240,(.10,.115,.14))
u=(x*.52+(y-60)*.85);lac=np.exp(-((u-330-40*bruit(300,3,2))/150)**2)[...,None]*(.55+.45*ss(-1,1.4,bruit(170,9,5)))[...,None]*(1-.45*ss(.3,1.8,bruit(90,21,4)))[...,None]
sky=sky+lac*np.array([.052,.055,.095],'f4')+etoiles(1900,4,.75,700)*(1-ss(380,620,y))[...,None]*(1-np.exp(-((x-MX)/330)**2-((y-MY)/300)**2))[...,None]+etoiles(2600,8,.30,600)*lac*1.6
# lune : mers, crateres, bord doux
dx,dy=(x-MX)/MR,(y-MY)/MR;d2=dx*dx+dy*dy;nz=np.sqrt(np.maximum(0,1-d2));mers=ss(-.25,1.25,bruit(120,14,5)+.55*bruit(300,15,2));t=1-.58*mers+.06*bruit(16,16,4)
R=np.random.default_rng(5)
for _ in range(95):
    a,q=R.uniform(0,6.28),R.random()**.5*.93;cx,cy=np.cos(a)*q,np.sin(a)*q;rc=.012+.085*R.random()**4;sq=max(.35,(1-q*q)**.5);ex,ey=(dx-cx),(dy-cy);rr=np.hypot((ex*np.cos(a)+ey*np.sin(a))/sq,-ex*np.sin(a)+ey*np.cos(a))/rc
    t+=.13*np.exp(-((rr-1)/.22)**2)-.15*np.exp(-(rr/.75)**2)
    if rc>.06:t+=.10*np.exp(-(rr/3.5)**2)
ph=np.clip(.42+.70*(nz*.72-dx*.45-dy*.30),.10,1.12);m=np.clip((1-np.sqrt(d2))*MR+.5,0,1)[...,None]
lune=(t*ph*(.80+.2*nz))[...,None]*np.array([.98,.95,.86],'f4')*.60
sky=sky*(1-m)+(lune+np.array([.02,.03,.06],'f4'))*m
hc=deg([(0,(.040,.062,.135)),(540,(.070,.110,.215)),(1080,(.05,.08,.16))])+tache(MX,430,600,330,(.035,.045,.065))
prep('s13',sky,hc,1.25,.95,.05,1.15,seuil=.75,halo=(.36,10),sat=1.05)
S=['expo 1.12','brume 520 800 520 4 1 .20 .60 .30 .085 .125 .23 960']
n=0
for a,b,z,w in sorted(J['chem'],key=lambda q:q[2]):
    if n>=16 or not(-20<a<1940 and 60<b<1000) or (n>4 and int(a*7)%3==0):continue
    k=1478/z*1.06;h=min(b*.75,13.5*k*(.8+.4*((a*13)%1)));S.append(f'fumee {a} {b} {h:.0f} {.42*k:.1f} {1.9*k:.1f} {3.6*k:.1f} {1.05*k:.1f} {z/1000-.004:.4f} {min(.62,.34+z/420):.2f} .36 .40 .52');n+=1
import os
if os.path.exists('s13/b/train.exr'):
    f=960/np.tan(np.radians(32));ecrit('s13','train',r_('s13/b/train.exr'));ecrit('s13','cabine',r_('s13/b/cabine.exr'))
    (xa,ya,za),(xb,yb,zb)=J['train'];sc=f/332*72/1440;yy=f*(65.5-17-2.9)/332+yh
    S+=['sprite train 1440 160 1','sprite cabine 200 300 1']
    for t0,du,s in((14,64,0),(134,64,1)):A,B=(xa,xb) if s==0 else (xb,xa);S.append(f'vol 0 {t0} {du} {A} {yy:.1f} {B} {yy:.1f} 0 {sc:.4f} {sc:.4f} {s} 9 .331 .16 .075 .11 .21 0 1 0')
    C=J['cab']
    for (a,b),t0s,rev in((C[0],(0,120),0),(C[1],(6,126),1)):
        if rev:a,b=b,a
        s0,s1=[f/q[2]*7.5/300 for q in(a,b)]
        for t0 in t0s:S.append(f'vol 1 {t0} 108 {a[0]} {a[1]+148*s0:.1f} {b[0]} {b[1]+148*s1:.1f} 0 {s0:.4f} {s1:.4f} 0 9 {min(a[2],b[2])/1000-.02:.4f} .14 .075 .11 .21 .35 1 0')
S+=['poudre 230 -60 -80 1980 960 7 21 .8 2.1 24 28 .34 .39 .48 0','poudre 90 -60 -80 1980 900 11 34 1.6 3.1 30 24 .20 .23 .29 0']
open('s13/scene.txt','w').write('\n'.join(S)+'\n')
