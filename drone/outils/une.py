# une image nette : une.py nom image [VAR=val...]
import sys,json,subprocess,os,numpy as np,cv2
from cam import cam
n,i=sys.argv[1],sys.argv[2];P=json.load(open('lieux.json'))[n];I=json.load(open(f'd/{n}/info.json'));z=P.get('z',I['z'])+P.get('dz',0)
s=json.load(open(f'd/{n}/sub.json'));K=dict(P['cam']);K['TT']=s[1];cam(f'd/{n}/cam.bin',I['la'],I['lo'],z,**K)
E={**os.environ,**{k:str(x) for k,x in P.get('env',{}).items()}};E.update(a.split('=') for a in sys.argv[3:]);W,H=1080,1920
b=subprocess.run([os.environ.get('BIN','./t'),f'd/{n}',f'd/{n}/cam.bin',str(W),str(H),'4',i,str(int(i)+1),'1',str(I['la']),str(I['lo']),str(z)]+[str(x) for x in P.get('mur',(.42,.40,.36))],capture_output=True,env=E).stdout
cv2.imwrite(f'une-{n}-{i}.jpg',np.frombuffer(b,np.uint8).reshape(H,W,3)[...,::-1])
