"""film.py n : v (vidéo) | p échelle [temps…] (planche)"""
import sys,json,os,subprocess
KIT="/root/w/gus/kit"; sys.path.insert(0,KIT if os.path.isdir(KIT) else "../kit"); from lib import *
import soundfile as sf
N_=sys.argv[1]; E=json.load(open(os.environ.get("EPS","eps.json")))[N_]; PH=E["phrases"]; MO=E["mots"]; FIN=E["fin"]; DUR=round(FIN+1.2,2)
for (p,_,_),L in zip(PH,MO):      # remet ? ! : seuls sur le mot d'avant
    i=0
    if any(w[0][-2:] in(" ?"," !"," :") for w in L): continue
    for w in p.split():
        if w in("?","!",":"): L[i-1][0]+=" "+w
        elif any(ch.isalnum() for ch in w): i+=1
def T(i,f=0): a,b=PH[i-1][1:]; return a+f*(b-a)
def mt(i,m,k=0):
    L=[q for q in MO[i-1] if m in q[0].lower()]; assert L,(i,m); return L[k][1]
def cam(c,z,x=540,y=960,cx=540,cy=960): c.translate(cx,cy); c.scale(z,z); c.translate(-x,-y)
def flou(c,t,a,b): gv(c,-200,2200,[(0,a),(1,b)]); [el(c,rn(i,3)*1200-60,200+rn(i,4)*1100,50+60*rn(i,5),50+60*rn(i,5),hx("FFD27A") if i%3 else hx("9FB4FF"),.13) for i in range(16)]
def poudre(c,t,n=26,a=.45,col=(1,.95,.8)): [el(c,rn(i,1)*1080+20*sin(t+i),(rn(i,2)*1500-t*18)%1500,3+3*rn(i,3),3+3*rn(i,3),col,a*rn(i,4)) for i in range(n)]
def fin(q): 
    def f(c,u,d,t): flou(c,t,hx("120E22"),hx("2C1E38")); poudre(c,t); txt(c,q,540,900,70,(1,1,1),a=ez(u/.3))
    return f
AMB=[]; FX=[]; MUS=dict(style='tendre',g=.15,creux=[],lecon=max(2,len(PH)-1)); TITRE=None
exec(open("scenes2.py").read()); exec(open("scenes3.py").read()); exec(open("scenes4.py").read()); exec(open("scenes5.py").read()); exec(open("scenes6.py").read()); exec(open("scenes7.py").read()); exec(open("scenes8.py").read()); PL=globals()["s"+N_]()+[(DUR,None)]
assert all(a[0]<b[0] for a,b in zip(PL,PL[1:])),[p[0] for p in PL]
G=[]
for L in MO:
    ch=[]
    for x,a,b in L:
        if ch and (len(ch)>=4 or sum(len(z[0])+1 for z in ch)+len(x)>19 or ch[-1][0][-1] in '.?!:'): G.append(ch); ch=[]
        ch.append((x,a,b))
    if ch: G.append(ch)
def sous(c,t):
    cur=None
    for g in G:
        if g[0][1]-.06<=t: cur=g
    if not cur or t>cur[-1][2]+.4 or t>=PL[-2][0]: return   # dernier plan : la phrase est déjà dans la pastille
    c.select_font_face("Poppins",0,1); size=78; c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+20*(len(ws)-1)
    if tot>940: size*=940/tot; c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+20*(len(ws)-1)
    x=540-tot/2; c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws):
        c.move_to(x,1452); c.text_path(w); src(c,(.05,.04,.12),.85); c.set_line_width(22); c.stroke_preserve(); src(c,OCRE if a-.04<=t<b+.05 else (1,1,1)); c.fill(); x+=l+20
VIG=K.ImageSurface(K.FORMAT_ARGB32,W,H); _c=K.Context(VIG); _g=K.RadialGradient(540,960,620,540,960,1240); _g.add_color_stop_rgba(0,0,0,.05,0); _g.add_color_stop_rgba(1,0,0,.05,.5); _c.set_source(_g); _c.paint()
def image(s,t):
    i=max(j for j in range(len(PL)-1) if PL[j][0]<=t or j==0); a,f=PL[i]; c=K.Context(s); c.set_line_cap(1); c.set_line_join(1); c.save(); f(c,t-a,PL[i+1][0]-a,t); c.restore(); c.set_operator(K.OPERATOR_OVER); c.set_source_surface(VIG,0,0); c.paint(); sous(c,t)
    if t>DUR-.25: src(c,(0,0,0),cl((t-DUR+.25)/.25)); c.paint()
    s.flush(); return s.get_data()
S_=K.ImageSurface(K.FORMAT_RGB24,W,H)
if sys.argv[2]=="p":
    import cv2; L=[]; e=float(sys.argv[3])
    ts=[float(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else [a+(b-a)*q for (a,_),(b,_) in zip(PL,PL[1:]) for q in((.2,.85))]
    for t in ts: L.append(cv2.resize(np.frombuffer(image(S_,t),np.uint8).reshape(H,W,4)[:,:,:3],None,fx=e,fy=e,interpolation=cv2.INTER_AREA))
    n=min(12,len(L)); L+=[np.zeros_like(L[0])]*(-len(L)%n); cv2.imwrite(f"pl{N_}.png",np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
else:
    import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read(f"voix/{N_}.wav"); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; R=np.random.default_rng(int(N_)); tt=np.arange(N)/SR
    def bruit(n,k): return np.convolve(R.normal(0,1,n),np.ones(k)/k,'same')*k**.5
    def met(t,w,g=1): a=int(max(0,t)*SR); w=w[:max(0,N-a)]; x[a:a+len(w)]+=w*g
    def fen_(a,b,p=3): return np.clip((tt-a)*p,0,1)*np.clip((b-tt)*p,0,1)
    mu=musique.jouer(PH,FIN,DUR+.4,MUS['style'],MUS['lecon'],int(N_),f"/tmp/mu{N_}.wav")[:N]; mu=mu/np.abs(mu).max(); env=np.full(N,MUS['g'])
    for a,b,g in MUS['creux']: q=fen_(a,b,2); env=env*(1-q)+g*q
    x[:len(mu)]+=(mu*env[:len(mu)]*np.minimum(1,(DUR-tt[:len(mu)])/.8))
    for k,a,b,g in AMB:
        e=fen_(a,b)*g
        if k=='vent': x+=bruit(N,90)*e*(.012+.007*np.sin(tt*1.3))
        if k=='feu': cr=np.zeros(N); n=int(DUR*22); cr[R.integers(0,N,n)]=R.uniform(.2,1,n); x+=np.convolve(cr,np.exp(-np.arange(300)/50)*R.normal(0,1,300),'same')*e*.07
        if k=='mer': x+=bruit(N,30)*e*(.012+.011*np.sin(tt*1.1-1.2))
        if k=='train': 
            x+=bruit(N,160)*e*.012; q=np.arange(int(.09*SR))/SR; cl_=np.sin(2*pi*95*q)*np.exp(-q*45)+.25*R.normal(0,1,len(q))*np.exp(-q*110); u=a
            while u<b: [met(u+d,cl_,.10*g) for d in(0,.16)]; u+=.78
        if k=='drone': x+=(np.sin(2*pi*55*tt)+.6*np.sin(2*pi*82.6*tt+.8*np.sin(tt*.9))+.25*np.sin(2*pi*116.5*tt))*np.clip((tt-a)/3,0,1)*np.clip((DUR-tt)*2,0,1)*.035
        if k=='coeur':
            u=a; q=np.arange(int(.22*SR))/SR; w=np.sin(2*pi*(62*q-40*q*q))*np.exp(-q*17)*np.minimum(1,q*200); w=w+.5*np.sin(2*pi*(124*q-80*q*q))*np.exp(-q*22)*np.minimum(1,q*200)
            while u<b: met(u,w,.22); met(u+.24,w,.15); u+=max(.72,1.05-.05*(u-a))
        if k=='tic': u=a; q=np.arange(int(.03*SR))/SR; w=np.sin(2*pi*2100*q)*np.exp(-q*180); 
        if k=='tic':
            while u<b: met(u,w,.09*g); u+=.5
    for t_,k in FX:
        q=np.arange(int(1.6*SR))/SR; clo=lambda f:np.sin(2*pi*f*q)*np.exp(-q*3.2)+.4*np.sin(2*pi*2.76*f*q)*np.exp(-q*7)
        if k=='toc': w=(np.sin(2*pi*210*q)+.6*np.sin(2*pi*430*q))*np.exp(-q*42); [met(t_+d,w[:9000],.32) for d in(0,.32,.62)]
        elif k=='clo': [met(t_+i*.09,clo(f),.05) for i,f in enumerate((784,988,1175))]
        elif k=='myst': [met(t_+i*.16,clo(f),.05) for i,f in enumerate((1175,1109,880))]
        elif k=='page': w=bruit(int(.22*SR),6)*np.sin(pi*np.arange(int(.22*SR))/(.22*SR)); met(t_,w,.045)
        elif k=='porte': w=np.sin(2*pi*(170*q+40*np.sin(q*21)/21))*np.sign(np.sin(2*pi*31*q))*np.minimum(1,q*9)*np.exp(-q*3); met(t_,w,.05)
        elif k=='clac': met(t_,(np.sin(2*pi*320*q)+.5*R.normal(0,1,len(q)))[:5000]*np.exp(-q[:5000]*80),.22)
        elif k=='frein': w=np.sin(2*pi*(1500*q-260*q*q))*np.minimum(1,q*4)*np.exp(-q*1.6); met(t_,w,.022)
        elif k=='tuut': [met(t_+d,np.sin(2*pi*440*q[:int(.7*SR)])*np.minimum(1,np.minimum(q[:int(.7*SR)]*60,(.7-q[:int(.7*SR)])*60)),.05) for d in(0,)]
        elif k=='guit': [met(t_+j*.34,sum(np.sin(2*pi*f*2**(h/12)*q)*np.exp(-q*3)*.5+.3*np.sin(4*pi*f*2**(h/12)*q)*np.exp(-q*5) for h in(0,4,7)),.045) for j,f in enumerate((196,196,262,262,294,294,196))]
    x[:len(vv)]+=vv*.95; sf.write(f"/tmp/f{N_}.wav",(np.tanh(x*1.02)*.97).astype('f4'),SR)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-i",f"/tmp/f{N_}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709","-c:a","aac","-b:a","192k","-af","loudnorm=I=-15:TP=-1.5","-ar","48000","-movflags","+faststart","-shortest",f"tmp{N_}.mp4"],stdin=subprocess.PIPE)
    for f in range(int(DUR*30)): p.stdin.write(image(S_,f/30))
    p.stdin.close(); assert p.wait()==0; os.replace(f"tmp{N_}.mp4",f"{N_}.mp4"); print(N_,DUR,"ok",flush=True)
