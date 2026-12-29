from prep import *
import json
sky=deg([(0,(.10,.25,.58)),(330,(.24,.45,.78)),(640,(.62,.74,.86)),(1080,(.7,.8,.9))])+tache(300,560,900,330,(.35,.25,.10))
hc=np.array([.50,.64,.84],'f4')+tache(260,600,900,360,(.25,.17,.05))
prep('s9',sky,hc,2.6,.70,.05,1.0,seuil=1.0,halo=(.18,14),sat=1.06)
h=r_('s9/b/helice.exr');ecrit('s9','helice',h)
n=r_('s9/b/nuages.exr');nh=n.shape[0];g=n.copy()
wb=lambda a,s:cv2.GaussianBlur(np.concatenate([a[:,-90:],a,a[:,:90]],1),(0,0),s)[:,90:-90]
def bz(e,s):
    R=np.random.default_rng(s);o=0;a=1
    for k in range(4):q=R.normal(size=(int(nh/e*2**k)+3,int(1920/e*2**k))).astype('f4');q=np.concatenate([q,q[:,:3]],1);o=o+a*cv2.resize(q,(1920+int(3*e/2**k),nh),interpolation=cv2.INTER_CUBIC)[:,:1920];a*=.55
    return o/o.std()
yy,xx=np.mgrid[0:nh,0:1920].astype('f4');mx=((xx+5*bz(40,1))%1920).astype('f4');my=yy+5*bz(40,2).astype('f4');w_=cv2.remap(n,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
g=.3*w_+.7*wb(w_,3.5);bas=ss(.35,1.,yy/nh)[...,None];g=g*(1-bas*.35)+wb(g,9)*bas*.35;ecrit('s9','nuages',g*.92)
E_=lambda y0:' '.join('%.3f'%v for v in hc[min(1079,int(y0)),1000])
S=['expo .8','nuees nuages 1920 640 -40 1 1 .10 .60 .74 .92'.replace(' -40 1 ',' 0 1 ')]
S+=['sprite helice 1100 1100 1']
for i,(a,b,z,kx,sh,s) in enumerate(json.load(open('s9/moyeux.json'))):
    f=960/np.tan(np.radians(33));sc=s*38*f/z/540;hz=1-np.exp(-((z/1000-.05)/2.6)**.70);S.append(f'helice 0 {a} {b} {sc:.4f} {kx} {sh} {[12,-16,16,-12,16,-16,20,12][i]} {i*.61+.35:.2f} {z/1000-.012*s:.4f} {hz:.3f} {E_(b)}')
X,Y,Z,yh=monde_('s9',8,66,.075);m=(np.abs(Z+36.5)<.35)&(Y>60)&(Y<1500);m=cv2.GaussianBlur(m.astype('f4'),(0,0),1.2);ecrit('s9','eau',m*ss(684,1000,y)*7)
pr=(Y<70)*ss(684+90,1080,y);ecrit('s9','herbe',cv2.GaussianBlur(pr.astype('f4'),(0,0),4)*5)
S+=[f'eau {yh} 1 1 .5 .16','herbe 170 1.2','poudre 34 -200 500 1900 1000 26 5 .9 2.0 30 26 .9 .62 .70 0','poudre 40 0 300 1920 1000 9 -3 .7 1.4 24 20 .5 .45 .28 0']
open('s9/scene.txt','w').write('\n'.join(S)+'\n')
