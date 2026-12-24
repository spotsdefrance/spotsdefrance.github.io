"""astuce.py n : astuce en plein écran : titre en haut, dessin animé (scène hN(E)), sous-titres dessous. Plus de vidéo du bas (demande d'Eliott, 24/12)."""
import sys,json,os,subprocess,random,glob
sys.path.insert(0,os.environ.get("KIT","/home/claude/gus")); from moteur import *; import musique, cv2, math
HH=930   # hauteur de la moitié haute
class A(Ep):
    def __init__(s,n,e): super().__init__(n,{**e,'fin':e['fin']}); s.dur=round(s.fin+.5,2); s.mots=e['mots']; s.hint=False; s.titre=e['titre']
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
    x=CX-tot/2; y=1430; c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws):
        on=a-.05<=t<b+.03; c.save(); k=1+(.1*max(0,1-abs(t-a)/.12) if on else 0); c.translate(x+l/2,y); c.scale(k,k); c.move_to(-l/2,0); c.text_path(w); c.set_source_rgb(.06,.06,.08); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*((1,.84,.2) if on else WH)); c.fill(); c.restore(); x+=l+sp
Y0=430   # haut de la carte ; titre au-dessus, sous-titres dessous
def rrect(c,x,y,w,h,r): c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def entete(c,E):
    c.select_font_face(FT,0,1); size=92; mots=E.titre.split(); 
    while True:
        c.set_font_size(size); L=[]; cur=""
        for m in mots:
            z=(cur+" "+m).strip()
            if cur and c.text_extents(z)[4]>900: L.append(cur); cur=m
            else: cur=z
        L.append(cur)
        if len(L)<=2 and max(c.text_extents(q)[4] for q in L)<=920: break
        size-=4
    y=300-(len(L)-1)*size*.55+size*.35; c.set_line_join(1)
    for q in L: c.move_to(CX-c.text_extents(q)[4]/2,y); c.text_path(q); c.set_source_rgb(*((1,1,1) if sum(E.tint)<1.3 else (.06,.06,.08))); c.fill(); y+=size*1.1
def image_h(E,t,s):
    """plein écran : fond teinté, titre, dessin de l'astuce (1080x930 dans une carte), sous-titres dessous"""
    c=K.Context(s); c.identity_matrix(); c.reset_clip(); r=E.tint; c.set_source_rgb(*[v*.86 for v in r]); c.paint(); entete(c,E); k=1000/W
    c.save(); c.translate(40,Y0); c.scale(k,k); rrect(c,0,0,W,HH,48); c.set_source_rgb(*r); c.fill_preserve(); c.clip(); c.set_line_cap(1); c.set_line_join(1); E.back(D(c,E,t,int(t*30))); c.restore()
    c.save(); c.translate(40,Y0); c.scale(k,k); rrect(c,0,0,W,HH,48); c.set_source_rgb(.06,.06,.08); c.set_line_width(9); c.stroke(); c.restore(); return c
def faire(n,seul=None):
    import astuces_scenes as Z
    e=json.load(open("eps.json"))[str(n)]; E=A(n,e); E.build([(0,'stand')]); getattr(Z,f"h{n}")(E); M=groupes(E); s=K.ImageSurface(K.FORMAT_RGB24,W,H); 
    def img(t): c=image_h(E,t,s); titres(c,t,M); s.flush(); return s.get_data()
    if seul:
        L=[cv2.resize(np.frombuffer(img(E.dur*(i+.5)/seul),np.uint8).reshape(H,W,4)[:,:,:3],None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA) for i in range(seul)]
        cv2.imwrite("planche.png",np.hstack(L)); return
    v,sr=sf.read(f"voix/{n:02d}.wav"); N_=int(E.dur*SR); x=np.zeros(N_); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N_]; x[:len(vv)]+=vv*.95
    m=musique.jouer(E.ph,E.fin+9,E.dur+10,'joyeux',len(E.ph)+0,n,"/tmp/ma.wav")[:N_]; m=m/np.abs(m).max(); x[:len(m)]+=m*.11*np.minimum(1,(E.dur-np.arange(len(m))/SR)/.6)
    for t,k in E.fx:
        a=int(t*SR)
        if a<N_: w=fxs(k)[:N_-a]; x[a:a+len(w)]+=w*.7
    sf.write("/tmp/as.wav",(np.tanh(x)*.97).astype('f4'),SR); os.makedirs("out",exist_ok=True); tmp=f"out/tmp{n}.mp4"
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/as.wav"]+ENC+["-shortest",tmp],stdin=subprocess.PIPE)
    for f in range(int(E.dur*FPS)): p.stdin.write(img(f/FPS))
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f"out/{n:02d}.mp4"); print(n,E.dur,"ok")
if __name__=="__main__": faire(int(sys.argv[2]),6) if sys.argv[1]=="p" else [faire(int(x)) for x in sys.argv[1:]]
