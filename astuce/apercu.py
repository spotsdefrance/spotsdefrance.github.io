"""aperçu sans voix : calage fictif (0,38 s par mot) ; apercu.py n [cols]"""
import sys,json
from astuce import *
import astuces_scenes as Z
def faux(n):
    A_=json.load(open("a.json"))[str(n)]; t=.5; P=[];M=[]
    for p in A_["phrases"]:
        w=p.split(); a=t; L=[]
        for x in w: L.append([x,round(t,2),round(t+.36,2)]); t+=.38
        P.append([p,a,t]); M.append(L); t+=.2
    return dict(titre=A_["titre"],lecon="",phrases=P,mots=M,fin=t)
R=[]
for n in map(int,sys.argv[1].split(",")):
    ep=json.load(open("eps.json")); e=ep.get(str(n)) or faux(n); E=A(n,e); E.build([(0,'stand')]); getattr(Z,f"h{n}")(E); M=groupes(E); ts=[]
    for i in range(1,len(E.ph)+1): ts+=[E.T(i,.3),E.T(i,.9)]
    L=[]
    for t in ts:
        s=K.ImageSurface(K.FORMAT_RGB24,W,H); c=image_h(E,t,s); titres(c,t,M); s.flush(); L.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[200:1520,:,:3],None,fx=.2,fy=.2,interpolation=cv2.INTER_AREA))
    L+= [np.zeros_like(L[0])]*(18-len(L)); R+=[np.hstack(L[:9]),np.hstack(L[9:18])]
cv2.imwrite("ap.png",np.vstack(R))
