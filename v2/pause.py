"""pause.py n secondes [avant] : ajoute un silence avant la dernière phrase (ou avant la phrase « avant »), là où la voix est la plus faible"""
import sys,json,numpy as np,soundfile as sf
n=sys.argv[1]; s=float(sys.argv[2]); E=json.load(open("eps.json")); e=E[n]; i=int(sys.argv[3])-1 if len(sys.argv)>3 else len(e["phrases"])-1; x,sr=sf.read(f"voix/{n}.wav")
b=e["phrases"][i][1]; a=e["mots"][i-1][-1][1]+.25; w=int(.03*sr); R=[(float(np.abs(x[k:k+w]).mean()),k) for k in range(int(a*sr),int((b+.12)*sr),w//3)]; m=min(R)[0]; L=[k for v,k in R if v<=m*1.5+.002]; k=L[len(L)//2]; t=k/sr; print("coupe à",round(t,2),"silence",len(L)*w/3/sr)
sf.write(f"voix/{n}.wav",np.concatenate([x[:k],np.zeros(int(s*sr)),x[k:]]),sr); f=lambda q:round(q+s,3) if q>=t-.12 else q
for j in range(len(e["phrases"])): p=e["phrases"][j]; p[1]=f(p[1]) if j>=i else p[1]; p[2]=f(p[2]) if j>=i else min(p[2],round(t,3)); e["mots"][j]=[[q,f(u),f(v)] if j>=i else [q,u,min(v,round(t,3))] for q,u,v in e["mots"][j]]
e["fin"]=round(e["fin"]+s,3); json.dump(E,open("eps.json","w"),ensure_ascii=False,indent=0); print(e["phrases"][-2:],e["fin"])
