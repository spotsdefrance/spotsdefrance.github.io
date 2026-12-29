# falaise.py nom [denivele] : repère les parois rocheuses dans le relief du sol (sans bâtiments ni arbres) et les marque 2 dans bat.bin
import sys,numpy as np,cv2
n=sys.argv[1];H=float(sys.argv[2]) if len(sys.argv)>2 else 7
f=open(f'd/{n}/alt.bin','rb');m,N=np.fromfile(f,np.float32,2);N=int(N);s=np.fromfile(f,np.float32,N*N).reshape(N,N);g=np.fromfile(f,np.float32,N*N).reshape(N,N)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));d=cv2.dilate(g,k)-cv2.erode(g,k);R=(d>H).astype(np.uint8);R=cv2.morphologyEx(R,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));R=cv2.dilate(R,np.ones((5,5),np.uint8))
c,l,st,_=cv2.connectedComponentsWithStats(R);R=np.isin(l,[i for i in range(1,c) if st[i,4]>400])
B=np.fromfile(f'd/{n}/bat.bin',np.uint8).reshape(N,N);B[B==2]=0
# un bâtiment posé contre la paroi reste un bâtiment s'il dépasse nettement du sol
haut=cv2.erode(cv2.GaussianBlur(s-g,(0,0),2),np.ones((3,3)))>3
B[R&~((B>0)&haut)]=2;SU=float(sys.argv[3]) if len(sys.argv)>3 else 99;S=cv2.dilate(cv2.morphologyEx((s-g>SU).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((7,7),np.uint8))>0;B[S]=2 # surplomb : rocher au-dessus de bâtiments
for h in(15,20,25,30,40):print(h,int((s-g>h).sum()/4),'m2')
B.tofile(f'd/{n}/bat.bin');G=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));E=cv2.erode(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));np.where(G-E>H,G-.6,-999).astype(np.float32).tofile(f'd/{n}/fal.bin') # sommet de la paroi voisine : en dessous, la face est de la roche
print(n,'falaise',round((B==2).mean(),4));cv2.imwrite(f'masque-{n}.png',(B==2)*np.uint8(255))
