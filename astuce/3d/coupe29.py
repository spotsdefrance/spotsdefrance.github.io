"""raccourcit les silences de la voix 29 et recale les mots"""
import json,soundfile as sf,numpy as np
C=[(0,.76),(5.02,5.26),(8.98,9.22),(12.88,13.05),(16.86,17.02),(17.28,17.44),(21.4,21.72),(23.0,23.36)]
x,s=sf.read('voix_brute.wav'); f=int(.006*s); o=np.zeros(0)
prev=0
for a,b in C+[(len(x)/s,len(x)/s)]:
    p=x[int(prev*s):int(a*s)].copy()
    if len(p)>2*f: p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f)
    o=np.concatenate([o,p]); prev=b
g=lambda t:round(t-sum(max(0,min(t,b)-a) for a,b in C),3)
E=json.load(open('eps_brut.json')); e=E['29']; e['phrases']=[[p,g(a),g(b)] for p,a,b in e['phrases']]; e['mots']=[[[w,g(a),g(b)] for w,a,b in L] for L in e['mots']]; e['fin']=g(e['fin'])
json.dump(E,open('eps.json','w'),ensure_ascii=False,indent=0); sf.write('voix/29.wav',o,s); print(len(o)/s,e['phrases'])
