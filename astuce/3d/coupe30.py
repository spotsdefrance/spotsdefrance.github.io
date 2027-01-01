"""raccourcit les silences de la voix 30, l'accélère de 4 % et recale les mots"""
import json,subprocess,soundfile as sf,numpy as np
C=[(0,.34),(2.0,2.14),(3.86,4.0),(6.5,6.66),(8.28,8.5),(11.78,11.88),(14.78,14.92),(21.16,21.38),(23.54,23.86),(25.26,25.4)]; V=1.04
x,s=sf.read('voix_brute.wav'); f=int(.006*s); o=np.zeros(0); prev=0
for a,b in C+[(len(x)/s,len(x)/s)]:
    p=x[int(prev*s):int(a*s)].copy()
    if len(p)>2*f: p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f)
    o=np.concatenate([o,p]); prev=b
g=lambda t:round((t-sum(max(0,min(t,b)-a) for a,b in C))/V,3)
E=json.load(open('eps_brut.json')); e=E['30']; e['phrases']=[[p,g(a),g(b)] for p,a,b in e['phrases']]; e['mots']=[[[w,g(a),g(b)] for w,a,b in L] for L in e['mots']]; e['fin']=g(e['fin'])
json.dump(E,open('eps.json','w'),ensure_ascii=False,indent=0); sf.write('/tmp/v30.wav',o,s); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v30.wav','-af',f'atempo={V}','voix/30.wav'],check=True); print(len(o)/s/V)
for L in e['mots']: print(L[0][1],' '.join(f'{w}@{a}' for w,a,b in L))
