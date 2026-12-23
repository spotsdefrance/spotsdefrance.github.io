"""astuce.py n : vidéo coupée en deux. Haut : dessin animé de l'astuce (scène hN(E)). Bas : vidéos libres (bas/*.mp4). Sous-titres au milieu."""
import sys,json,os,subprocess,random,glob
sys.path.insert(0,os.environ.get("KIT","/home/claude/gus")); from moteur import *; import musique, cv2
HH=930   # hauteur de la moitié haute
class A(Ep):
    def __init__(s,n,e): super().__init__(n,{**e,'fin':e['fin']}); s.dur=round(s.fin+.5,2); s.mots=e['mots']; s.hint=False
def groupes(E):
    out=[]
    for L in E.mots:
        ch=[]
        for x,a,b in L:
            if ch and (len(ch)>=3 or sum(len(z[0])+1 for z in ch)+len(x)>17): out.append(ch); ch=[]
            ch.append((x,a,b))
        if ch: out.append(ch)
    return out
def titres(c,t,M):
    cur=None
    for ch in M:
        if ch[0][1]-.05<=t: cur=ch
    if cur is None or t>cur[-1][2]+.5: return
    c.select_font_face(FT,0,1); size=82; c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; sp=24; tot=sum(ws)+sp*(len(ws)-1)
    if tot>980: size=int(size*980/tot); c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+sp*(len(ws)-1)
    x=CX-tot/2; y=HH+28; c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws):
        on=a-.05<=t<b+.03; c.save(); k=1+(.1*max(0,1-abs(t-a)/.12) if on else 0); c.translate(x+l/2,y); c.scale(k,k); c.move_to(-l/2,0); c.text_path(w); c.set_source_rgb(.06,.06,.08); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*((1,.84,.2) if on else WH)); c.fill(); c.restore(); x+=l+sp
def fond(n,dur,liste):
    """enchaîne des vidéos du dossier bas/, cadrées sur 1080x990"""
    R=random.Random(n); fs=[f"bas/{f}" for f in liste] if liste else sorted(glob.glob("bas/*.mp4")); 
    if not liste: R.shuffle(fs)
    for f in fs*3:
        cap=cv2.VideoCapture(f); fps=cap.get(5) or 30; N=int(cap.get(7)); w,h=int(cap.get(3)),int(cap.get(4)); th=H-HH; k=max(W/w,th/h); i=-1; im=None; t=0
        while True:
            j=int(t*fps)
            if j>=N-2: break
            while i<j: ok=cap.grab(); i+=1
            ok,im=cap.retrieve()
            if not ok: break
            z=k*(1+.012*t); cw,chh=W/z,th/z; x0,y0=(w-cw)/2,(h-chh)/2; yield cv2.resize(im[int(y0):int(y0+chh),int(x0):int(x0+cw)],(W,th),interpolation=cv2.INTER_LINEAR); t+=1/FPS
def image_h(E,t,s):
    c=K.Context(s); c.set_source_rgb(*E.tint); c.paint(); c.set_line_cap(1); c.set_line_join(1); c.save(); c.rectangle(0,0,W,HH); c.clip(); d=D(c,E,t,int(t*30)); E.back(d); c.restore(); return c
def faire(n,seul=None):
    import astuces_scenes as Z
    e=json.load(open("eps.json"))[str(n)]; E=A(n,e); E.build([(0,'stand')]); getattr(Z,f"h{n}")(E); M=groupes(E); s=K.ImageSurface(K.FORMAT_RGB24,W,H); g=fond(n,E.dur,getattr(E,'bas',None)); buf=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4) if False else None
    def img(t,b):
        c=image_h(E,t,s); s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); a[HH:,:,:3]=b; s.mark_dirty(); c.set_source_rgb(1,1,1); c.rectangle(0,HH-5,W,10); c.fill(); titres(c,t,M); return s.get_data()
    if seul:
        L=[]; ts=set(int(E.dur*(i+.5)/seul*30) for i in range(seul))
        for f in range(int(E.dur*FPS)):
            b=next(g)
            if f in ts: L.append(cv2.resize(np.frombuffer(img(f/FPS,b),np.uint8).reshape(H,W,4)[:,:,:3],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
        cv2.imwrite("planche.png",np.hstack(L)); return
    v,sr=sf.read(f"voix/{n:02d}.wav"); N_=int(E.dur*SR); x=np.zeros(N_); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N_]; x[:len(vv)]+=vv*.95
    m=musique.jouer(E.ph,E.fin+9,E.dur+10,'joyeux',len(E.ph)+0,n,"/tmp/ma.wav")[:N_]; m=m/np.abs(m).max(); x[:len(m)]+=m*.11*np.minimum(1,(E.dur-np.arange(len(m))/SR)/.6)
    for t,k in E.fx:
        a=int(t*SR)
        if a<N_: w=fxs(k)[:N_-a]; x[a:a+len(w)]+=w*.7
    sf.write("/tmp/as.wav",(np.tanh(x)*.97).astype('f4'),SR); os.makedirs("out",exist_ok=True); tmp=f"out/tmp{n}.mp4"
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/as.wav"]+ENC+["-shortest",tmp],stdin=subprocess.PIPE)
    for f in range(int(E.dur*FPS)): p.stdin.write(img(f/FPS,next(g)))
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f"out/{n:02d}.mp4"); print(n,E.dur,"ok")
if __name__=="__main__": faire(int(sys.argv[2]),6) if sys.argv[1]=="p" else [faire(int(x)) for x in sys.argv[1:]]
