# planche rapide : images basse définition le long du film
import json,sys,subprocess,os,numpy as np,cv2;from film import *
n=sys.argv[1];pas=int(sys.argv[2]) if len(sys.argv)>2 else 22;P=json.load(open('lieux.json'))[n];film(n,'son');I=json.load(open(f'd/{n}/info.json'));z=P.get('z',I['z'])+P.get('dz',0);W,H=360,640
b=subprocess.run(['./t',f'd/{n}',f'd/{n}/cam.bin',str(W),str(H),'4','0','9999',str(pas),str(I['la']),str(I['lo']),str(z),'.42','.40','.36'],capture_output=True,env={**os.environ,**{k:str(x) for k,x in P.get('env',{}).items()}}).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,H,W,3)[...,::-1];print(len(F));c=8 if len(F)>12 else 6
while len(F)%c:F=np.r_[F,F[-1:]*0]
cv2.imwrite(f'pl-{n}.jpg',np.vstack([np.hstack(F[i:i+c]) for i in range(0,len(F),c)]),[1,88])
