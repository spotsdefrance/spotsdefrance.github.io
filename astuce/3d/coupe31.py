"""raccourcit les silences de la voix 31 et recale les mots"""
import json,soundfile as sf,numpy as np
C=[(0,.30),(3.3,3.82),(5.08,5.34),(8.35,8.78),(11.14,11.38),(12.78,12.86),(14.62,15.12),(17.1,17.48),(20.9,21.42),(23.82,23.94),(25.15,25.46)]
x,s=sf.read('voix_brute.wav'); f=int(.006*s); o=np.zeros(0)
prev=0
for a,b in C+[(len(x)/s,len(x)/s)]:
    p=x[int(prev*s):int(a*s)].copy()
    if len(p)>2*f: p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f)
    o=np.concatenate([o,p]); prev=b
g=lambda t:round(t-sum(max(0,min(t,b)-a) for a,b in C),3)
E=json.load(open('eps_brut.json')); e=E['31']; e['phrases']=[[p,g(a),g(b)] for p,a,b in e['phrases']]; e['mots']=[[[w,g(a),g(b)] for w,a,b in L] for L in e['mots']]; e['fin']=g(e['fin'])
A=json.load(open('eps.json')); A['31']=e; json.dump(A,open('eps.json','w'),ensure_ascii=False,indent=0); sf.write('voix/31.wav',o,s); print(len(o)/s,e['phrases'])
for L in e['mots']: print(' '.join(f'{w}@{a}' for w,a,b in L))
