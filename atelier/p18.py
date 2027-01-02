from prep import *
from voir import r as r_
import json,os
yh=540-.072*1920;J=json.load(open('s18/pts.json'))
sky=deg([(0,(.25,.36,.62)),(110,(.42,.44,.66)),(230,(.74,.53,.64)),(330,(.98,.62,.56)),(yh,(1.08,.74,.56)),(1080,(.9,.6,.5))])+tache(-60,yh-30,620,230,(.85,.45,.14))
ci=bruit(110,21,6,7.5);ci=ss(.0,2.0,ci)[...,None]*(1-ss(yh-90,yh,y))[...,None];lu=np.array([1.18,.74,.62],'f4')+tache(100,250,800,260,(.35,.20,.08));sky=sky*(1-.5*ci)+lu*.5*ci
ci2=bruit(60,7,5,9.);ci2=ss(.3,2.2,ci2)[...,None]*(1-ss(200,360,y))[...,None];sky=sky*(1-.4*ci2)+lu*.4*ci2
d=np.sqrt((x-560)**2+(y-118)**2);dd=np.sqrt((x-560+21)**2+(y-118+9)**2);lune=(1-ss(33,35,d))*(.35+.65*ss(26,38,dd)*0+.5*(1-ss(0,1,bruit(16,3,3)*.5+.3)));sky=sky+lune[...,None]*np.array([.20,.19,.17],'f4')
hc=deg([(0,(.62,.50,.64)),(300,(.92,.62,.60)),(yh,(1.0,.68,.56)),(1080,(.72,.50,.50))])+tache(0,yh,800,240,(.28,.16,.06))
prep('s18',sky,hc,2.1,1.05,.06,1.0,seuil=1.05,halo=(.20,14),sat=1.05)
S=['expo .82',f'brume {yh+6:.0f} {yh+70:.0f} 560 4 1 .12 .40 .24 .98 .72 .66 {yh+230:.0f}']
if os.path.exists('s18/b/masque.exr'):
    m=r('s18/b/masque.exr');z=np.fromfile('s18/p/prof.raw','f4').reshape(H,W)*1000;pr=np.clip(50/np.maximum(z,18),0,1.8)
    v=cv2.GaussianBlur(cv2.dilate(np.clip(m[...,0],0,1),np.ones((5,5))),(0,0),3)*1.5*pr+cv2.GaussianBlur(cv2.dilate(m[...,1],np.ones((5,5))),(0,0),3)*2.6*pr;ecrit('s18','herbe',np.minimum(v*(z<160),3.4));S.append('herbe 190 .7')
    e=cv2.GaussianBlur(cv2.medianBlur((m[...,2]>.4).astype('u1'),3).astype('f4'),(0,0),.8);ecrit('s18','eau',e*(.5+3.2*ss(yh+20,yh+420,y)));S.append(f'eau {yh:.1f} 1 1 .36 .07')
n=0
for a,b,d in sorted(J['chem'],key=lambda q:q[2]):
    if not(-20<a<1940 and 40<b<1000) or n>=7:continue
    k=1598/d;h=min(b*.7,11*k);S.append(f'fumee {a} {b} {h:.0f} {.40*k:.1f} {1.7*k:.1f} {5.0*k:.1f} {.7*k:.1f} {d/1000-.003:.4f} {min(.5,.30+d/700):.2f} 1.02 .80 .76');n+=1
if os.path.exists('s18/b/f47.exr'):
    ecrit('s18','fla',np.stack([r_(f's18/b/f{i:02d}.exr') for i in range(48)]));S.append('sprite fla 160 256 48');R=np.random.default_rng(6);q=0
    for a,b,d in sorted(J['f'],key=lambda q:-q[2]):
        for k in range(3):
            sc=1598/d/80*R.uniform(1.,1.15);S.append(f'vol 0 0 240 {a+R.uniform(-95,95)*55/d+(k-1)*46*55/d:.1f} {b+R.uniform(-9,9)*55/d:.1f} 0 0 0 {sc:.4f} {sc:.4f} {int(R.random()<.5)} {R.choice((14,17,20,24))} {d/1000-.004:.4f} {1-np.exp(-(d/1000-.05 if d>50 else 0)/2.1):.3f} 1.0 .68 .58 0 1 0');q+=1
if os.path.exists('s18/b/w23.exr'):
    ecrit('s18','vfl',np.stack([r_(f's18/b/w{i:02d}.exr') for i in range(24)]));S.append(f"sprite vfl 280 160 24");R=np.random.default_rng(4)
    for t0,x0,y0,x1,y1,s0,s1,n,du in((58,-90,330,2010,150,.13,.20,6,52),):
        for k in range(n):S.append(f'vol 1 {t0+k*.25:.2f} {du} {x0-k*62:.0f} {y0+(k%3)*17+k*3:.0f} {x1-k*80:.0f} {y1+(k%3)*22+k*4:.0f} 26 {s0*R.uniform(.95,1.05):.3f} {s1*R.uniform(.95,1.05):.3f} 0 {R.uniform(1.0,1.2):.2f} .24 .18 1.0 .68 .62 3 1 .5')
S+=['poudre 14 -60 620 1900 1050 7 -4 .8 1.5 22 24 .55 .38 .26 1']
open('s18/scene.txt','w').write('\n'.join(S)+'\n')
