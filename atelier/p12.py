from prep import *
from voir import r as r_
import json
sky=deg([(0,(.16,.40,.74)),(240,(.40,.63,.84)),(430,(.86,.80,.70)),(1080,(.8,.8,.75))])+tache(250,420,900,240,(.30,.18,.05))
ci=bruit(260,4,6,3.2);ci=ss(.1,2.2,ci)[...,None]*(1-ss(330,430,y))[...,None];sky=sky*(1-.5*ci)+np.array([1.,.93,.86],'f4')*.5*ci
hc=np.array([.56,.68,.80],'f4')+tache(300,430,1000,330,(.22,.14,.03))
prep('s12',sky,hc,3.3,1.0,.05,1.0,seuil=1.0,halo=(.16,13),sat=1.08)
X,Y,Z,yh=monde_('s12',52.5,66,-.062);m=(np.abs(Z)<.12)&(Y>100);m=cv2.GaussianBlur(cv2.medianBlur(m.astype('u1'),3).astype('f4'),(0,0),.8);ecrit('s12','eau',m*(1.2+5*ss(yh,1000,y)))
f_=np.fromfile('s12/p/fond.raw','f4').reshape(H,W,3);cm=np.fromfile('s12/p/cielm.raw','f4').reshape(H,W);zz=np.fromfile('s12/p/prof.raw','f4').reshape(H,W)
ch=[]
for a,b,c_,d,w,z in json.load(open('s12/chutes.json')): # la chute part du bord ; voile d'eau et embruns au pied
    b=int(np.argmax(cm[:,int(a)]<.5))+5
    k=cv2.GaussianBlur((zz>z/1000-.05).astype('f4'),(0,0),1.2);pied=int(d);ch.append((a,b,a+2,pied,w,z));k=k[...,None]
    f_+=tache(c_,int(np.max(np.nonzero(zz[:560,int(c_)]>z/1000-.05)[0]))+4,w*1.7,15,(.40,.43,.44))+(tache(c_,d-14,w*1.7,24,(.30,.32,.33))+tache(c_,d+4,w*2.4,10,(.22,.24,.24))+tache(a,(b+d)/2,w*.9,(d-b)*.5,(.05,.06,.07)))*k
f_.astype('f4').tofile('s12/p/fond.raw')
S=['expo .80',f'eau {yh} 1 1 .5 .16']
for a,b,c_,d,w,z in ch:S.append(f'chute {a} {b} {c_} {d+4} {w*.40:.1f} {w*.75:.1f} .8 {z/1000-.045:.4f} .84 .92 .96 .95 0')
if __import__('os').path.exists('s12/b/voilier.exr'):
    v=r_('s12/b/voilier.exr');v=np.concatenate([v[:300],v[299::-1]*np.linspace(.42,.0,300)[:,None,None]*np.array([.55,.95,1.,1.])],0).astype('f4');v[300:]=cv2.GaussianBlur(v[300:],(0,0),sigmaX=2.2,sigmaY=5);ecrit('s12','voilier',v)
    g=np.stack([r_(f's12/b/w{i:02d}.exr') for i in range(24)]);ecrit('s12','mouette',g)
    S+=['sprite voilier 400 600 1','sprite mouette 240 160 24']
    S+=['vol 0 4 228 -90 742 2010 752 0 .26 .26 0 9 .238 .08 .56 .68 .80 .5 1 0','vol 0 60 170 1560 499 1370 501 0 .075 .075 1 9 .78 .30 .56 .68 .80 .1 1 0']
    for t0,x0,y0,x1,y1,s0,s1,cy,dt in((20,-60,330,1990,210,.17,.20,1.1,40),(22.5,-150,372,1900,262,.15,.18,1.0,40),(108,1990,470,-80,250,.12,.15,1.2,52),(172,300,640,2010,300,.09,.19,1.05,44)):S.append(f'vol 1 {t0} {dt} {x0} {y0} {x1} {y1} 50 {s0} {s1} {int(x1<x0)} {cy} .10 .06 .56 .68 .80 9 1 .5')
q=np.fromfile('s12/p/fond.raw','f4').reshape(H,W,3);mg=(q[...,0]>1.9*q[...,1])&(q[...,2]>1.25*q[...,1])&(Y<75);vg=(q[...,1]>1.12*q[...,0])&(q[...,1]>1.5*q[...,2])&(Y<75)
ecrit('s12','herbe',cv2.GaussianBlur(cv2.dilate((mg|vg).astype('f4'),np.ones((7,7))),(0,0),5)*2.4)
S+=['herbe 150 .9','poudre 30 300 500 1900 1000 8 -3 .7 1.3 24 20 .5 .45 .30 0']
open('s12/scene.txt','w').write('\n'.join(S)+'\n')
