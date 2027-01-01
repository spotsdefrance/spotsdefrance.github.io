from prep import *
from voir import r as r_
import json,os
yh=540-.055*1920;J=json.load(open('s17/pts.json'))
ci=bruit(150,17,6,7.);ci=ss(.0,1.9,ci)[...,None]*(ss(120,260,y)*(1-ss(400,470,y)))[...,None]
sky=deg([(0,(.030,.060,.165)),(150,(.070,.095,.245)),(280,(.20,.155,.33)),(380,(.52,.28,.34)),(450,(.86,.43,.29)),(1080,(.45,.28,.33))])+tache(210,440,640,190,(.55,.26,.04))+etoiles(900,5,.22,330)*(1-ss(150,330,y))[...,None]
sky=sky*(1-.5*ci)+(np.array([.72,.30,.27],'f4')+tache(210,420,700,260,(.45,.22,.06)))*.5*ci
bas=ss(462,500,y)[...,None];sky=sky*(1-bas)+deg([(0,(.30,.19,.25)),(600,(.27,.17,.245)),(800,(.20,.13,.23)),(1080,(.15,.11,.22))])*bas
hc=deg([(0,(.12,.11,.26)),(300,(.24,.17,.31)),(460,(.40,.245,.33)),(1080,(.18,.14,.27))])+tache(210,440,680,300,(.32,.13,.02))
prep('s17',sky,hc,1.75,1.0,.06,1.0,seuil=.9,halo=(.30,10),sat=1.06)
S=['expo 1.02','mer 458 50 80 24 1 1200 .97 .5 1.0 0 0.515 0.281 0.257 0.101 0.078 0.195 210 560 .42 .17 .0','mer 540 75 130 14 1 1200 .97 .25 .46 0 0.421 0.226 0.242 0.066 0.058 0.164 210 640 .34 .13 .0','mer 665 95 210 10 -1 1200 .97 .13 .22 0 0.328 0.183 0.234 0.047 0.045 0.136 210 640 .24 .09 .0','mer 850 110 320 7 1 1200 .96 .075 .12 0 0.234 0.148 0.226 0.035 0.039 0.121 210 640 .12 .05 .0']
z=np.fromfile('s17/p/prof.raw','f4').reshape(H,W);e=cv2.erode(z,np.ones((3,3)));z=np.where(e<.16,e,z);ecrit('s17','prof',z);z=z*1000
if os.path.exists('s17/b/masque2.exr'):
    m=r('s17/b/masque.exr')
    for k,(P,ph,a) in enumerate(((9.6,.4,2.4),(7.7,2.1,1.5),(8.9,4.0,1.0))):ecrit('s17',f'houle{k}',cv2.GaussianBlur(cv2.dilate(np.clip(m[...,k],0,1),np.ones((7,7))),(0,0),4)*a);S.append(f'houle {P} {ph}')
    m=r('s17/b/masque2.exr');pr=np.clip(60/np.maximum(z,18),0,1.8);ecrit('s17','herbe',np.minimum(cv2.GaussianBlur(cv2.dilate(m[...,0]*.55+m[...,1],np.ones((5,5))),(0,0),3)*2.2*pr*(z<150),3));S.append('herbe 180 .7')
n=0
for a,b,d in sorted(J['chem'],key=lambda q:q[2]):
    if not(1000<a<1940 and 40<b<900) or n>=10 or int(a*3)%3==0 and d>60:continue
    k=1478/d;h=min(b*.8,12*k);S.append(f'fumee {a} {b} {h:.0f} {.42*k:.1f} {2.0*k:.1f} {-3.5*k:.1f} {.8*k:.1f} {d/1000-.004:.4f} {min(.5,.26+d/500):.2f} .30 .24 .36');n+=1
if os.path.exists('s17/b/nef1.exr'):
    for k in(0,1):ecrit('s17',f'nef{k}',r_(f's17/b/nef{k}.exr'))
    S+=['sprite nef0 720 440 1','sprite nef1 720 440 1','vol 0 8 190 1500 262 -130 205 0 .15 .22 0 9 .46 .26 .46 .29 .35 5 1 0','vol 1 70 165 -60 352 1330 318 0 .085 .065 1 9 1.05 .48 .50 .30 .36 3 1 0']
S+=['poudre 16 -60 560 1100 1000 5 -9 1.0 2.0 20 24 .95 .46 .14 1']
open('s17/scene.txt','w').write('\n'.join(S)+'\n')
