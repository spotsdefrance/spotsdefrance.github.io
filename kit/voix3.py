"""voix3.py scen.json n [n...] : voix naturelle (Qwen3-TTS 1.7B, Apache 2.0). Voix de référence : $REF.wav + $REF.txt (voix inventée par description, personne de réel). GUS = dossier de travail. Même sortie que voix2.py."""
import torch,sys,json,re,difflib,unicodedata,os,hashlib,pickle,time,numpy as np,soundfile as sf,librosa
from types import SimpleNamespace as NS
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2); G=os.environ.get("GUS","."); REF=os.environ.get("REF","voix_pote"); SR=24000; os.makedirs("cache",exist_ok=True); os.makedirs(G+"/voix",exist_ok=True)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.bfloat16); W=WhisperModel("small",device="cpu",compute_type="int8")
P_=m.create_voice_clone_prompt(ref_audio=REF+".wav",ref_text=open(REF+".txt").read().strip())
CH={"%":" pour cent ","0":"zéro","1":"un","2":"deux","3":"trois","4":"quatre","5":"cinq","6":"six","7":"sept","8":"huit","9":"neuf","10":"dix","15":"quinze","16":"seize","20":"vingt","25":"vingt-cinq","30":"trente","40":"quarante","50":"cinquante","100":"cent"}   # l'écoute écrit « 8 % », le texte dit « huit pour cent »
N=lambda s:re.sub(r"[^a-z0-9]+","",unicodedata.normalize("NFD",re.sub(r"\d+|%",lambda k:CH.get(k[0],k[0]),s.lower()).replace("œ","oe")).encode("ascii","ignore").decode())
def ecoute(x): return [NS(word=w.word,start=w.start,end=w.end) for a in W.transcribe(librosa.resample(x.astype('f4'),orig_sr=SR,target_sr=16000),language="fr",word_timestamps=True)[0] for w in a.words]
def rogne(x): z=np.where(np.abs(x)>.01)[0]; return x[max(0,z[0]-600):z[-1]+2600]
def groupe(ph):
    txt=" ".join(ph); key="cache/"+hashlib.md5((REF+txt).encode()).hexdigest()+".pkl"
    if os.path.exists(key): return pickle.load(open(key,"rb"))
    best=None; att=sum(len(p.split()) for p in ph)/3.1
    for g in range(3):
        torch.manual_seed(5+g*11); w_,sr=m.generate_voice_clone(text=txt,language="French",voice_clone_prompt=P_,max_new_tokens=int((att*1.8+2)*12.5)); a=np.asarray(w_[0],'f4'); a=librosa.resample(a,orig_sr=sr,target_sr=SR) if sr!=SR else a; a=rogne(a); w=ecoute(a)
        r=difflib.SequenceMatcher(None,N(txt),N("".join(q.word for q in w)),False).ratio(); d=len(a)/SR; sc=r-.3*max(0,d/att-1.4); print("   essai",g,round(r,2),round(d,1),"s /",round(att,1),"|"," ".join(q.word.strip() for q in w)[:160],flush=True)
        if best is None or sc>best[0]: best=(sc,a,w)
        if r>.92 and d<att*1.4: break
    pickle.dump(best,open(key,"wb")); return best
def cale(ph,a,w):
    M=[(i,x) for i,p in enumerate(ph) for x in p.split() if N(x)]; T="".join(N(x) for _,x in M); H="".join(N(q.word) for q in w); tm=[]
    for q in w: k=max(1,len(N(q.word))); tm+=[(q.start+(q.end-q.start)*j/k,q.start+(q.end-q.start)*(j+1)/k) for j in range(len(N(q.word)))]
    xs=[];ys=[]
    for b in difflib.SequenceMatcher(None,T,H,False).get_matching_blocks():
        for j in range(b.size): xs.append(b.a+j); ys.append(tm[b.b+j][0])
    pos=lambda c:float(np.interp(c,xs+[len(T)],ys+[len(a)/SR-.08])); out=[[] for _ in ph]; c=0
    for i,x in M: n=len(N(x)); out[i].append([x,pos(c),pos(c+n)]); c+=n
    return out
S=json.load(open(sys.argv[1])); EP=G+"/eps.json"
for n in sys.argv[2:]:
    e=S[n]; ph=e["phrases"]; gr=[]; k=0
    for p in ph:      # morceaux longs : l'intonation reste naturelle d'une phrase à l'autre
        if gr and k+len(p.split())<=42: gr[-1]+=1; k+=len(p.split())
        else: gr.append(1); k=len(p.split())
    t=.35; bufs=[np.zeros(int(.35*SR),'f4')]; P=[]; MO=[]; i=0; t0=time.time()
    for g in gr:
        s,a,w=groupe(ph[i:i+g]); L=cale(ph[i:i+g],a,w)
        for q,l in zip(ph[i:i+g],L): P.append([q,round(t+l[0][1],3),round(t+l[-1][2],3)]); MO.append([[x,round(t+u,3),round(t+v,3)] for x,u,v in l])
        bufs+=[a/np.abs(a).max()*.89,np.zeros(int(.22*SR),'f4')]; t+=len(a)/SR+.22; i+=g
    sf.write(f"{G}/voix/{int(n):02d}.wav",np.concatenate(bufs),SR); eps=json.load(open(EP)) if os.path.exists(EP) else {}; eps[n]={**{k:v for k,v in e.items() if k!="phrases"},"style":e.get("style","malin"),"phrases":P,"mots":MO,"fin":round(t,3)}; json.dump(eps,open(EP,"w"),ensure_ascii=False,indent=0); print(n,round(t,1),"s de voix en",round(time.time()-t0),"s",flush=True)
