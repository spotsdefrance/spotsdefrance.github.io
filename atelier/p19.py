from prep import *
from voir import r as r_
import json,os
yh=540-.070*1920;J=json.load(open('s19/pts.json'))
sky=deg([(0,(.36,.46,.50)),(150,(.52,.61,.62)),(300,(.72,.77,.72)),(yh,(.86,.87,.78)),(1080,(.7,.75,.7))])+tache(1250,300,700,230,(.16,.13,.05))
ci=bruit(150,19,6,2.6);ci=ss(-1.,1.7,ci)[...,None]*(1-ss(yh-60,yh,y))[...,None];sky=sky*(1-.55*ci)+np.array([.50,.57,.59],'f4')*.55*ci
hc=deg([(0,(.40,.49,.52)),(150,(.50,.585,.59)),(300,(.68,.735,.69)),(yh+60,(.80,.82,.74)),(1080,(.56,.63,.60))])+tache(1250,300,700,230,(.14,.11,.04))
prep('s19',sky,hc,.95,1.25,.07,1.0,seuil=1.0,halo=(.30,12),sat=1.08)
S=['expo .92',f'brume 395 520 620 4 1 .22 .60 .40 .84 .87 .82 640',f'brume 470 600 420 3 -1 .12 .34 .30 .80 .84 .80 740']
f_=np.fromfile('s19/p/fond.raw','f4').reshape(H,W,3);zz=np.fromfile('s19/p/prof.raw','f4').reshape(H,W)
cm=np.fromfile('s19/p/cielm.raw','f4').reshape(H,W);co=np.argmax(cm[:,1235:1305]<.5,axis=0);a=1235+float(np.median(np.nonzero(co==co.max())[0]));b=float(co.max())+2;a2,b2=a-4,b+112;k=cv2.GaussianBlur((zz>1.2).astype('f4'),(0,0),1.)[...,None];f_+=tache(a2,b2,22,13,(.14,.15,.15))*k;f_.astype('f4').tofile('s19/p/fond.raw')
S.append(f'chute {a:.1f} {b:.1f} {a2:.1f} {b2:.1f} 5.5 11 .6 1.15 1.05 1.08 1.06 1.0 0')
if os.path.exists('s19/b/masque.exr'):
    m=r('s19/b/masque.exr');z=zz*1000;pr=np.clip(45/np.maximum(z,18),0,1.8)
    v=cv2.GaussianBlur(cv2.dilate(np.clip(m[...,0],0,1),np.ones((5,5))),(0,0),3)*1.5*pr;ecrit('s19','herbe',np.minimum(v*(z<170),3.));S.append('herbe 170 .8')
    e=cv2.GaussianBlur(cv2.medianBlur((m[...,2]>.4).astype('u1'),3).astype('f4'),(0,0),.8);ecrit('s19','eau',e*(.5+2.2*ss(yh+20,yh+420,y)));S.append(f'eau {yh:.1f} 1 1 .5 .07')
    for a,b,d,r0 in J['flq']:
        k=1663/d;S_=f'ronds {int(8+r0*10)} {a-r0*1.3*k:.0f} {b-r0*.34*k:.0f} {a+r0*1.3*k:.0f} {b+r0*.34*k:.0f} 13 .55 {yh:.0f}'
        if sum(q.startswith('ronds') for q in S)<4:S.append(S_)
n=0
for i,(a,b,d) in enumerate(J['chem']):
    if not(-20<a<1940 and 20<b<1000):continue
    k=1663/d;h=min(b*.85,(15 if i==0 else 12)*k);S.append(f'fumee {a} {b} {h:.0f} {(.55 if i==0 else .5)*k:.1f} {(2.3 if i==0 else 2.)*k:.1f} {-4.5*k:.1f} {.8*k:.1f} {d/1000-.003:.4f} {.5 if i==0 else .5} .66 .70 .69')
if os.path.exists('s19/b/w23.exr'):
    ecrit('s19','heron',np.stack([r_(f's19/b/w{i:02d}.exr') for i in range(24)]));S.append("sprite heron 240 160 24")
    for t0,x0,y0,x1,y1,s0,s1,du,cy,zz_ in((40,2000,560,-90,470,.24,.17,62,1.5,.12),(43,2110,590,20,500,.22,.155,62,1.6,.12),(165,420,520,2000,330,.10,.19,70,1.5,.20)):S.append(f'vol 0 {t0} {du} {x0} {y0} {x1} {y1} 34 {s0} {s1} {int(x1<x0)} {cy} {zz_} .16 .76 .80 .76 5 1 .4')
S+=['pluie 620 36 760 .045 .13 .78 .84 .84','pluie 620 17 470 .035 .075 .74 .80 .80']
open('s19/scene.txt','w').write('\n'.join(S)+'\n')
