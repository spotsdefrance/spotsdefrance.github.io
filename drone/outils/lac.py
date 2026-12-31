# lac.py nom [marge 2] : creuse le lac central (6 m sous son niveau), même si le laser y a laissé des facettes. Affiche le niveau à mettre dans env MER, et le rayon pour env LAC (eau recréée seulement dans ce rayon).
import sys,shutil,os,numpy as np,cv2
n=sys.argv[1];q=float(sys.argv[2]) if len(sys.argv)>2 else 2;p=f'd/{n}/alt.bin'
if not os.path.exists(p+'.0'):shutil.copy(p,p+'.0')
a=np.fromfile(p+'.0',np.float32);N=int(a[1]);s=a[2:2+N*N].reshape(N,N);g=a[2+N*N:2+2*N*N].reshape(N,N)
z=float(np.percentile(g[N//2-200:N//2+200,N//2-200:N//2+200],20));E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
w=(g<z+q).astype(np.uint8);w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,E(21));w=cv2.morphologyEx(w,cv2.MORPH_OPEN,E(81));_,l=cv2.connectedComponents(w);w=(l==l[N//2,N//2])
D=cv2.distanceTransform(w.astype(np.uint8),cv2.DIST_L2,5)/2;lisse=cv2.blur(cv2.absdiff(s,cv2.blur(s,(5,5))),(7,7))<.12
e=w&((D>14)|lisse);e=cv2.morphologyEx(e.astype(np.uint8),cv2.MORPH_OPEN,E(7))>0;c=cv2.morphologyEx(e.astype(np.uint8),cv2.MORPH_CLOSE,E(161))>0;e|=c&(g<z+11)&(lisse|(D>14));e=cv2.morphologyEx(e.astype(np.uint8),cv2.MORPH_CLOSE,E(9))>0;s[e]=z-6;g[e]=z-6;a.tofile(p);y,x=np.where(e);print('MER',round(z,2),'LAC',round(float(np.hypot(x-N/2,y-N/2).max()/2+3)),'ha',e.sum()/4e4)
