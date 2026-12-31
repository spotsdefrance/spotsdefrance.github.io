from prep import *
from voir import r as r_
import json
yh=540-.03*1920
sky=deg([(0,(.13,.30,.55)),(200,(.30,.46,.62)),(400,(.80,.66,.50)),(520,(1.0,.74,.46)),(1080,(.9,.7,.5))])+tache(-150,430,1100,330,(.42,.20,.03))
ci=bruit(240,14,6,4.5);ci=ss(.2,2.1,ci)[...,None]*(1-ss(330,470,y))[...,None];sky=sky*(1-.45*ci)+np.array([1.05,.76,.55],'f4')*.45*ci
hc=deg([(0,(.62,.56,.52)),(420,(.88,.64,.43)),(1080,(.74,.52,.36))])+tache(-100,440,1000,360,(.26,.13,.02))
prep('s14',sky,hc,2.7,.95,.05,1.0,seuil=1.0,halo=(.20,14),sat=1.08)
m=r(f's14/b/masque.exr');z=np.fromfile('s14/p/prof.raw','f4').reshape(H,W)*1000
pr=np.clip(70/np.maximum(z,20),0,1.6);v=cv2.GaussianBlur(cv2.dilate(m[...,0],np.ones((5,5))),(0,0),3)*2.6*pr+cv2.GaussianBlur(cv2.dilate(m[...,1],np.ones((5,5))),(0,0),3)*3.0*pr;ecrit('s14','herbe',np.minimum(v,4.5))
S=['expo .86','herbe 190 .8','brume 380 600 460 5 1 .35 .9 .22 .95 .68 .44 760','poudre 70 -100 250 1900 1050 10 -4 .6 1.4 26 22 .75 .50 .24 0']
f_=np.fromfile('s14/p/fond.raw','f4').reshape(H,W,3)
C_,FU=json.load(open('s14/chutes.json'))
for (a,b,za),(c_,d,zb),t in C_:
    w=(17,14,12,10)[t-1];S.append(f'chute {a} {b} {c_} {d} {w*.7:.1f} {w*1.1:.1f} .6 {za/1000-.03:.4f} .95 .84 .72 .62 0')
for (a,b,za),q in FU:k=1537/q;S.append(f'fumee {a} {b} {min(b*.6,15*k):.0f} {.35*k:.1f} {2.0*k:.1f} {4.5*k:.1f} {.8*k:.1f} {q/1000-.01:.4f} .34 .92 .72 .56')
if __import__('os').path.exists('s14/b/w23.exr'):
    ecrit('s14','pigeon',np.stack([r_(f's14/b/w{i:02d}.exr') for i in range(24)]));ecrit('s14','cerf0',r_('s14/b/k0.exr'));ecrit('s14','cerf1',r_('s14/b/k1.exr'))
    S+=['sprite pigeon 240 160 24','sprite cerf0 300 520 1','sprite cerf1 300 520 1']
    R=np.random.default_rng(4)
    for t0,x0,y0,x1,y1,s0,s1,n,du in((18,-80,330,2010,250,.11,.13,7,34),(96,2000,420,-60,300,.09,.10,6,40),(170,260,600,2010,330,.06,.12,7,36)):
        for k in range(n):dx,dy=R.uniform(-130,130),R.uniform(-48,48);S.append(f'vol 0 {t0+R.uniform(0,1.6):.2f} {du} {x0+dx:.0f} {y0+dy:.0f} {x1+dx*.8:.0f} {y1+dy:.0f} {R.uniform(35,60):.0f} {s0*R.uniform(.9,1.1):.3f} {s1*R.uniform(.9,1.1):.3f} {int(x1<x0)} {R.uniform(.55,.75):.2f} .15 .10 .88 .66 .48 7 1 .4')
    S+=['vol 1 0 240 560 205 0 0 .12 .24 .24 0 9 .16 .12 .88 .66 .48 9 1 0','vol 2 0 240 742 292 0 0 -.10 .15 .15 0 9 .25 .2 .88 .66 .48 7 1 0','vol 1 0 240 1655 190 0 0 -.16 .13 .13 1 9 .30 .25 .88 .66 .48 6 1 0']
open('s14/scene.txt','w').write('\n'.join(S)+'\n')
