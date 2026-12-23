"""voix.py n [n...] : lit scenarios.json ({"n":{"titre","lecon","voix"}}), fabrique voix/NN.wav et complète eps.json"""
import re,json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
SC=json.load(open("scenarios.json")); eps=json.load(open("eps.json")) if os.path.exists("eps.json") else {}
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin"); tk=Tokenizer(); os.makedirs("voix",exist_ok=True)
DIRE={"dos":"dau"}   # mots lus en anglais par la voix : écrire ici comment les dire
for n in sys.argv[1:]:
    e=SC[n]; t=.6; bufs=[np.zeros(int(.6*24000),'f4')]; ph=[]
    for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀÉÊÔ«])",e["voix"].strip()):
        say=re.sub(r"[«»]","",s).replace("  "," ").strip()
        for a,b in DIRE.items(): say=re.sub(rf"\b{a}\b",b,say)
        if "(en)" in tk.phonemize(say,"fr-fr"): print("ATTENTION mot lu en anglais :",say,tk.phonemize(say,"fr-fr"))
        a,sr=k.create(say,voice="ff_siwis",speed=.92,lang="fr-fr"); nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-400):nz[-1]+1200]; d=len(a)/sr
        ph.append([s,round(t,3),round(t+d,3)]); gap=.22 if len(say)<22 else .32; bufs+=[a,np.zeros(int(gap*sr),'f4')]; t+=d+gap
    x=np.concatenate(bufs); sf.write(f"voix/{int(n):02d}.wav",x/np.abs(x).max()*.89,24000)
    eps[n]={"titre":e["titre"],"lecon":e.get("lecon",""),"phrases":ph,"fin":round(t,3)}; json.dump(eps,open("eps.json","w"),ensure_ascii=False,indent=0); print(n,e["titre"],len(ph),"phrases",round(t,1),"s")
