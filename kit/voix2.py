"""voix2.py scen.json n [n...] : voix expressive. scen.json = {"n":{"titre","lecon","phrases":[...],"groupes":[3,3,...] facultatif}} -> voix/NN.wav + eps.json (calage mot à mot)"""
import torch
_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,"map_location":"cpu"})
import sys,json,re,difflib,unicodedata,os,numpy as np,soundfile as sf,librosa,time
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
torch.set_num_threads(2); m=C.from_pretrained(torch.device("cpu")); W=WhisperModel("small",device="cpu",compute_type="int8"); SR=24000
if os.environ.get("BF","1")=="1":   # transformeur en bfloat16 (processeurs AMX) : 2 fois plus rapide, 1 Go de mémoire en moins
    _tf=m.t3.tfmr.to(torch.bfloat16); _fw=_tf.forward
    def _bf(*a,inputs_embeds=None,**k):
        o=_fw(*a,inputs_embeds=inputs_embeds.to(torch.bfloat16),**k)
        for z in ("last_hidden_state",):
            if getattr(o,z,None) is not None: o[z]=o[z].float()
        if o.hidden_states is not None: o["hidden_states"]=tuple(h.float() for h in o.hidden_states[-1:])
        return o
    _tf.forward=_bf
import gc,ctypes; gc.collect(); ctypes.CDLL("libc.so.6").malloc_trim(0)
LIM=[1000]; _inf=m.t3.inference
def _lim(*a,**k): k["max_new_tokens"]=min(k.get("max_new_tokens") or 1000,LIM[0]); return _inf(*a,**k)
m.t3.inference=_lim
G=os.environ.get("GUS","/home/claude/gus")
from num2words import num2words
def lettres(s): return re.sub(r"\d+",lambda m:" "+num2words(int(m[0]),lang="fr")+" ",s.replace(" h"," heures")) if re.search(r"\d",s) else s
N0=lambda s:re.sub(r"[^a-z0-9]+","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
N=lambda s:N0(lettres(s))
def ecoute(x):
    s,_=W.transcribe(librosa.resample(x.astype('f4'),orig_sr=SR,target_sr=16000),language="fr",word_timestamps=True); return [w for a in s for w in a.words]
def rogne(x):
    z=np.where(np.abs(x)>.012)[0]; return x[max(0,z[0]-500):z[-1]+2200]
def groupe(ph,ex):
    import hashlib,pickle; key="cache/"+hashlib.md5((" ".join(ph)+str(ex)).encode()).hexdigest()+".pkl"
    if os.path.exists(key): return pickle.load(open(key,"rb"))
    txt=" ".join(ph); best=None; att=sum(len(p.split()) for p in ph)/2.9
    LIM[0]=int((att*1.5+1.2)*25)
    for g in range(4):
        torch.manual_seed(11+g*7); a=rogne(m.generate(txt,"fr",audio_prompt_path="fabien.wav",exaggeration=ex,cfg_weight=.4,temperature=.7).squeeze().numpy()); w=ecoute(a)
        # couper ce qui est dit après la fin du texte
        T=N(txt); H=""; fin=[]; 
        for q in w: H+=N(q.word); fin.append(len(H))
        B=[z for z in difflib.SequenceMatcher(None,T,H,False).get_matching_blocks() if z.size>=3]
        if B:
            f=B[-1].b+B[-1].size; j=next((i for i,x in enumerate(fin) if x>=f),len(w)-1); w=w[:j+1]; a=a[:int((w[-1].end+.18)*SR)]; a=a*np.minimum(1,(len(a)-np.arange(len(a)))/1200)
        r=difflib.SequenceMatcher(None,T,N("".join(q.word for q in w)),False).ratio(); d=len(a)/SR; sc=r-.25*max(0,d/att-1.45); print("   essai",g,round(r,2),round(d,1),"s /",round(att,1),"|"," ".join(q.word.strip() for q in w)[:110],flush=True)
        if best is None or sc>best[0]: best=(sc,a,w)
        if r>.9 and d<att*1.5: break
    from types import SimpleNamespace as NS
    best=(best[0],best[1],[NS(word=q.word,start=q.start,end=q.end) for q in best[2]]); pickle.dump(best,open(key,'wb')); return best
def cale(ph,a,w):
    """début/fin de chaque mot du texte par alignement avec les mots entendus"""
    M=[(i,x) for i,p in enumerate(ph) for x in p.split() if N(x)]; T="".join(N(x) for _,x in M); H="".join(N(q.word) for q in w); tm=[]
    for q in w: k=max(1,len(N(q.word))); tm+=[(q.start+(q.end-q.start)*j/k,q.start+(q.end-q.start)*(j+1)/k) for j in range(len(N(q.word)))]
    xs=[];ys=[]
    for b in difflib.SequenceMatcher(None,T,H,False).get_matching_blocks():
        for j in range(b.size): xs.append(b.a+j); ys.append(tm[b.b+j][0])
    pos=lambda c:float(np.interp(c,xs+[len(T)],ys+[len(a)/SR-.05])) ; out=[[] for _ in ph]; c=0
    for i,x in M: n=len(N(x)); out[i].append([x,pos(c),pos(c+n)]); c+=n
    return out
S=json.load(open(sys.argv[1])); EP=G+"/eps.json"
for n in sys.argv[2:]:
    e=S[n]; ph=e["phrases"]; gr=e.get("groupes")
    if not gr:
        gr=[];k=0
        for p in ph:
            if gr and k+len(p.split())<=17: gr[-1]+=1; k+=len(p.split())
            else: gr.append(1); k=len(p.split())
    t=.5; bufs=[np.zeros(int(.5*SR),'f4')]; P=[]; MO=[]; i=0; t0=time.time()
    for gi,g in enumerate(gr):
        s,a,w=groupe(ph[i:i+g],.75 if gi==0 else .7); L=cale(ph[i:i+g],a,w)
        for q,l in zip(ph[i:i+g],L): P.append([q,round(t+l[0][1],3),round(t+l[-1][2],3)]); MO.append([[x,round(t+u,3),round(t+v,3)] for x,u,v in l])
        bufs+=[a/np.abs(a).max()*.89,np.zeros(int(.3*SR),'f4')]; t+=len(a)/SR+.3; i+=g
    sf.write(f"{G}/voix/{int(n):02d}.wav",np.concatenate(bufs),SR); eps=json.load(open(EP)); eps[n]={"titre":e["titre"],"lecon":e.get("lecon",""),"age":e.get("age"),"style":e.get("style","malin"),"phrases":P,"mots":MO,"fin":round(t,3)}; json.dump(eps,open(EP,"w"),ensure_ascii=False,indent=0); print(n,round(t,1),"s de voix en",round(time.time()-t0),"s",flush=True)
