from prep import *
from voir import r as r_
import json,os
yh=540-.012*1920;J=json.load(open('s16/pts.json'))
sky=deg([(0,(.20,.34,.52)),(200,(.38,.50,.62)),(430,(.74,.72,.68)),(520,(.90,.78,.64)),(1080,(.8,.7,.6))])+tache(150,330,900,330,(.22,.13,.05))
ci=bruit(260,14,6,3.8);ci=ss(-.1,1.9,ci)[...,None]*(1-ss(380,520,y))[...,None];sky=sky*(1-.55*ci)+np.array([.98,.88,.78],'f4')*.55*ci
hc=deg([(0,(.46,.54,.62)),(430,(.72,.70,.68)),(1080,(.50,.52,.55))])+tache(150,400,900,360,(.16,.09,.03))
prep('s16',sky,hc,1.9,1.05,.07,1.0,seuil=1.0,halo=(.22,12),sat=1.06)
S=['expo .94','brume 590 690 520 4 1 .125 .26 .34 .80 .76 .74 800','brume 430 640 640 3 1 .40 .75 .30 .84 .78 .72 760']
z=np.fromfile('s16/p/prof.raw','f4').reshape(H,W)*1000
if os.path.exists('s16/b/masque.exr'):
    m=r('s16/b/masque.exr');fl=cv2.GaussianBlur(cv2.dilate(np.clip(m[...,0],0,1),np.ones((5,5))),(0,0),3);pr=np.clip(55/np.maximum(z,18),0,1.8)
    v=fl*2.0*pr+cv2.GaussianBlur(cv2.dilate(m[...,1],np.ones((5,5))),(0,0),3)*2.4*pr;v*=(z<140);ecrit('s16','herbe',np.minimum(v,3.6));S.append('herbe 200 .8')
    X,Y,Z,_=monde_('s16',27,62,-.012);e=(np.abs(Z)<.35)&(Y>100)&(Y<300)&(m[...,2]>.3);e=cv2.GaussianBlur(cv2.medianBlur(e.astype('u1'),5).astype('f4'),(0,0),1.);ecrit('s16','eau',e*(.8+4.5*ss(yh+110,yh+330,y)));S.append(f'eau {yh} 1 1 .40 .14')
# respiration : le dos et les epaules montent de deux pixels, la tete d'un peu moins, les bras ne bougent pas
g=np.exp(-((x-1170)/560)**4)*(1-ss(300,520,y))*ss(-60,60,y);g=g*(z>230);g=cv2.GaussianBlur(g.astype('f4'),(0,0),2)*(z>200);ecrit('s16','souffle',g*2.6);S.append('souffle 10')
n=0
for a,b,d in sorted(J['chem'],key=lambda q:q[2]):
    if not(-20<a<1940 and 40<b<1000) or n>=11:continue
    k=1598/d;h=min(b*.8,13*k);S.append(f'fumee {a} {b} {h:.0f} {.50*k:.1f} {2.3*k:.1f} {5.5*k:.1f} {.9*k:.1f} {d/1000-.003:.4f} {min(.62,.38+d/600):.2f} .86 .84 .84');n+=1
S+=['feuilles 9 1420 560 1900 1000 -16 46 4 9 .62 .10 .03 .80 .26 .04','feuilles 6 180 620 560 1000 14 42 4 8 .82 .50 .07 .85 .34 .04','feuilles 16 -100 -60 2000 1120 20 40 3 8 .72 .22 .04 .85 .52 .09']
if os.path.exists('s16/b/w23.exr'):
    ecrit('s16','oie',np.stack([r_(f's16/b/w{i:02d}.exr') for i in range(24)]));S.append('sprite oie 240 160 24');R=np.random.default_rng(4)
    for t0,x0,y0,x1,y1,s0,s1,n,du in((34,2000,215,-120,120,.15,.19,13,58),(150,-90,330,2020,95,.11,.15,11,66)):
        d=-1 if x1<x0 else 1
        for k in range(n):q=(k+1)//2;dx=-d*q*(46+R.uniform(-5,5))*s0/.15;dy=(1 if k%2 else -1)*q*(13+R.uniform(-2,2))*s0/.15+R.uniform(-3,3);S.append(f'vol 0 {t0+R.uniform(0,.3):.2f} {du} {x0+dx:.0f} {y0+dy:.0f} {x1+dx:.0f} {y1+dy:.0f} {R.uniform(18,22):.0f} {s0*R.uniform(.95,1.05):.3f} {s1*R.uniform(.95,1.05):.3f} {int(d<0)} {R.uniform(.85,1.05):.2f} .21 .18 .74 .70 .66 3 1 .5')
open('s16/scene.txt','w').write('\n'.join(S)+'\n')
