"""film30.py p|v : montage de l'astuce 30 (clou émoussé) à partir des images de s30.py. IM = dossier des images."""
import sys,json,subprocess,math,os,glob,functools,numpy as np,cv2
sys.path.insert(0,os.environ.get('KIT','/home/claude/gus/kit')); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('eps.json'))['30']; PH=e['phrases']; MO=e['mots']; DUR=round(PH[-1][2]+.55,2)
# la ponctuation isolée ( : ? ! ) est rattachée au mot d'avant
for (p,_,_),L in zip(PH,MO):
    k=-1
    for x in p.split():
        if any(c.isalnum() for c in x): k+=1
        else: L[k][0]+='\u00a0'+x
DI=os.environ.get('IM','im')
@functools.lru_cache(40)
def im(n): a=cv2.imread(f'{DI}/{n}.jpg'); assert a is not None,n; return a if a.shape[1]>900 or a.shape[0]==1536 else cv2.resize(a,(1792,1792) if a.shape[0]==a.shape[1] else (864,1536))
def noms(p): return sorted([os.path.basename(f)[:-4] for f in glob.glob(f'{DI}/{p}_*.jpg') if 'vide' not in f and 'fin' not in f and 'zone' not in f],key=lambda s:float(s.split('_')[1]))
S_={p:noms(p) for p in ['aig','plat']}
@functools.lru_cache(8)
def flot(a,b):
    A,B=[cv2.cvtColor(cv2.resize(im(n),None,fx=.5,fy=.5),cv2.COLOR_BGR2GRAY) for n in(a,b)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); up=lambda f:cv2.resize(f,(864,1536))*2; return up(d.calc(A,B,None)),up(d.calc(B,A,None))
YY,XX=np.mgrid[0:1536,0:864].astype('f4')
def suite(p,x,mvt=True):
    L=S_[p]; x=max(0,min(len(L)-1,x)); i=max(0,min(int(x),len(L)-2)); u=x-i
    if len(L)<2: return im(L[0])
    if u<.02: return im(L[i])
    if u>.98: return im(L[i+1])
    a,b=im(L[i]),im(L[i+1])
    if not mvt: return mel(a,b,u)
    f,g=flot(L[i],L[i+1]); return mel(cv2.remap(a,XX-u*f[...,0],YY-u*f[...,1],1,borderMode=1),cv2.remap(b,XX-(1-u)*g[...,0],YY-(1-u)*g[...,1],1,borderMode=1),u)
def pose(p,k,lisse=True):   # k de 0 à 1 le long du plan
    L=S_[p]; x=cl(k)*(len(L)-1); return suite(p,x) if lisse else im(L[round(x)])
cl=lambda x:max(0,min(1,x)); ez=lambda x:cl(x)**2*(3-2*cl(x))
def mel(a,b,k): return cv2.addWeighted(a,1-k,b,k,0)
def mt(p,w,nb=1):
    for x,a,b in MO[p-1]:
        if x.lower().startswith(w):
            nb-=1
            if nb==0: return a
    raise KeyError(w)
def vue(img,cx,cy,z,dx=0,dy=0):
    h,w=img.shape[:2]; s=W/w*z; x0=min(max(cx*w-W/2/s,0),w-W/s); y0=min(max(cy*h-H/2/s,0),h-H/s); M=np.float32([[s,0,-x0*s+dx],[0,s,-y0*s+dy]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:((x*w-x0)*s+dx,(y*h-y0)*s+dy))
T=dict(mac=mt(1,"c'est")-.04,aig=PH[1][1]-.10,pose=PH[2][1]-.10,env=mt(3,'et')-.06,plate=PH[3][1]-.08,plat=mt(4,'elle')-.06,bon=mt(4,'et')-.06,vis=PH[4][1]-.06)
# coups : instant de l'impact ; une pose par image de film
FR=dict(ouv=[.20,.86],env=[mt(3,'deux')+.12,mt(3,'coups')+.10],bon=[mt(4,'bois')-.12,mt(4,'beaucoup')+.10]); CY=dict(ouv=(6,1,8),env=(6,1,8),bon=(6,1,8))
def coup(p,t):   # numéro de pose à l'instant t : descente, impact tenu 2 images, remontée, attente en haut
    d,b,m=CY[p]; n=d+b+m; k=0
    for j,x in enumerate(FR[p]):
        if t>=x-d/FPS-1e-6: k=j
    f=int(round((t-FR[p][k])*FPS)); q=d+f
    if f>=0: q=d+max(0,f-1)*.72
    return im(f'{p}_{k*n+int(max(0,min(n-1,q)))}')
def pas(t,L):    # le clou descend par à-coups : (instant, niveau atteint)
    v=L[0][1]
    for (x,y),(_,y0) in zip(L[1:],L): v+=(y-y0)*ez((t-x)/.24)
    return v
PA=[(0,.0),(T['aig']+.18,.42),(mt(2,'fibres')-.05,.68),(mt(2,"s'ouvrir")-.05,1)]
PP=[(0,.10),(mt(4,'coupe'),.44),(mt(4,'fibres')+.02,.72),(mt(4,'écarter')-.02,1)]
TETE=mt(3,'pose')-.25+33/FPS; SER=mt(3,'dure')+.10
POINTE=(.345,.335); PLATE=(.383,.400); CLOUB=(.56,.57); CURE=(.50,.515); VIS=(.42,.34)
FD=[(mt(3,'pose')-.1,'vent'),(SER-.05,'vent'),(mt(3,'pointe')-.05,'pop'),(T['plate']+.05,'ding'),(mt(4,"s'ouvrir")-.05,'ding'),(mt(5,'cure')-.05,'pop')]
def anneau(c,x,y,r,k,col=(1,1,1)):
    if k<=0: return
    c.save(); c.new_path(); c.set_line_cap(1); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*k); c.set_source_rgba(0,0,0,.25); c.set_line_width(19); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(12); c.stroke(); c.restore()
def etiq(c,txt,y,k,col=(1,.86,.22),fg=(.07,.07,.09),size=78):
    if k<=0: return
    c.save(); c.select_font_face("Poppins",0,1); c.set_font_size(size); w=c.text_extents(txt)[4]; s=.7+.3*k*(1+.10*math.sin(k*math.pi)); c.translate(W/2,y); c.scale(s,s); r=34; a,b,ww,hh=-w/2-44,-size*.86,w+88,size*1.42; c.new_path(); c.arc(a+ww-r,b+r,r,-math.pi/2,0); c.arc(a+ww-r,b+hh-r,r,0,math.pi/2); c.arc(a+r,b+hh-r,r,math.pi/2,math.pi); c.arc(a+r,b+r,r,math.pi,1.5*math.pi); c.close_path(); c.set_source_rgba(*col,min(1,k*2)); c.fill(); c.move_to(-w/2,size*.2); c.set_source_rgba(*fg,min(1,k*2)); c.show_text(txt); c.restore()
def cote(c,p,q,k):   # double flèche entre le clou et les doigts
    if k<=0: return
    (x0,y0),(x1,y1)=p,q; m=(x0+x1)/2; x0,x1=m+(x0-m)*k,m+(x1-m)*k; c.save(); c.set_line_cap(1); c.set_line_join(1); c.new_path()
    for x,d in((x0,1),(x1,-1)): c.move_to(x+d*30,y0-26); c.line_to(x,y0); c.line_to(x+d*30,y0+26)
    c.move_to(x0,y0); c.line_to(x1,y0); c.set_source_rgba(0,0,0,.3); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(1,.86,.22); c.set_line_width(12); c.stroke(); c.restore()
G=[]
for L in MO:
    ch=[]
    for x,a,b in L:
        if ch and (len(ch)>=4 or sum(len(z[0])+1 for z in ch)+len(x)>19): G.append(ch); ch=[]
        ch.append((x,a,b))
        if x[-1] in ',:?.!': G.append(ch); ch=[]
    if ch: G.append(ch)
def sous(c,t):
    cur=None
    for g in G:
        if g[0][1]-.06<=t: cur=g
    if not cur or t>cur[-1][2]+.45: return
    c.select_font_face("Poppins",0,1); size=88
    while 1:
        c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+22*(len(ws)-1)
        if tot<=940: break
        size-=3
    x=W/2-tot/2; k=ez((t-cur[0][1]+.06)/.10) if cur is not G[0] else 1; y=1450+16*(1-k); c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws): on=a-.04<=t<b+.05; c.move_to(x,y); c.text_path(w); c.set_source_rgba(0,0,0,.6*k); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(*((1,.86,.22) if on else (1,1,1)),k); c.fill(); x+=l+22
def image(t):
    ov=[]; choc=lambda L,g=4,d=14:g*math.sin(t*80)*max([math.exp(-(t-x)*d) for x in L if t>=x],default=0)
    if t<T['mac']: f,P=vue(coup('ouv',t),.54,.47,1.12+.10*ez(t/1.6),choc(FR['ouv'],6,9))
    elif t<T['aig']: a=T['mac']; f,P=vue(im('mac_0'),.5,.42,1.02+.20*ez((t-a)/1.9))
    elif t<T['pose']:
        a=T['aig']; L=[x for x,_ in PA[1:]]; f,P=vue(pose('aig',pas(t,PA),False),.5,.48,1.02+.10*(t-a)/3.7,choc(L,4)); ov+=[lambda c:etiq(c,"Clou pointu",215,cl((t-a-.15)/.22))]
    elif t<T['env']:
        a=T['pose']; q=mt(3,'pose')-.25; n=round((t-q)*FPS) if t<SER-.34 else 40+round((t-SER+.34)*FPS*1.4); n=min(33,max(0,n)) if t<SER-.34 else min(60,n); f,P=vue(im(f'pose_{round(n/60,3):g}'),.47,.52,1.16+.06*ez((t-a)/3))
    elif t<T['plate']:
        k=ez((t-FR['env'][1]-.35)/.5); f,P=vue(coup('env',t),.47-.06*k,.44-.06*k,1.12+.45*k,choc(FR['env'],3)); R_=ez((t-mt(3,'pointe')+.05)/.3); ov+=[lambda c:anneau(c,*P(*PLATE),95,R_)]
    elif t<T['plat']: a=T['plate']; f,P=vue(im('mac_1'),.5,.46,1.08+.16*ez((t-a)/1.4))
    elif t<T['bon']:
        a=T['plat']; L=[x for x,_ in PP[1:]]; f,P=vue(pose('plat',pas(t,PP),False),.5,.48,1.02+.10*(t-a)/2.1,choc(L,4)); ov+=[lambda c:etiq(c,"Clou aplati",215,cl((t-a-.10)/.22))]
    elif t<T['vis']:
        a=T['bon']; f,P=vue(coup('bon',t),.54,.47,1.12+.14*ez((t-a)/2.6),choc(FR['bon'],5)); R_=ez((t-mt(4,"s'ouvrir")+.05)/.3); ov+=[lambda c:anneau(c,*P(*CLOUB),100,R_)]
    else:
        a=T['vis']; k=ez((t-mt(5,'il')+.1)/.7); f,P=vue(im(f'vis_{int(t*20)%12}'),VIS[0]+.06*k,VIS[1]+.07*k,1.45-.27*k+.05*(t-a)/5); R_=ez((t-mt(5,'cure')+.05)/.35); ov+=[lambda c:anneau(c,*P(*CURE),150,R_)]
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[float(x) for x in sys.argv[2:]] or [DUR*i/27.5 for i in range(28)]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('voix/30.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,PH[-1][2]+9,DUR+10,'malin',len(PH),30,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    R_=np.random.default_rng(3)
    def bruit(a,b,f0,f1,g,mod):   # frottement : bruit filtré entre f0 et f1
        n=int((b-a)*SR); F=np.fft.rfft(R_.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); F[(fr<f0)|(fr>f1)]=0; w=np.fft.irfft(F,n); w/=np.abs(w).max(); u=np.arange(n)/SR; w*=g*mod(u)*np.minimum(1,np.minimum(u,(b-a)-u)/.05); i=int(a*SR); x[i:i+n]+=w[:max(0,N-i)]
    def clac(a,g,f=1900):
        u=np.arange(int(.12*SR))/SR; w=(np.sin(2*np.pi*f*u)*np.exp(-u*70)+.6*np.sin(2*np.pi*f*.37*u)*np.exp(-u*45)+.5*R_.standard_normal(len(u))*np.exp(-u*160))*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    def frap(a,g,f):   # coup de marteau : métal qui sonne et bois sourd
        u=np.arange(int(.35*SR))/SR; w=(np.sin(2*np.pi*f*u)*np.exp(-u*32)+.6*np.sin(2*np.pi*f*2.71*u)*np.exp(-u*48)+1.3*np.sin(2*np.pi*140*u)*np.exp(-u*38)+.7*R_.standard_normal(len(u))*np.exp(-u*190))*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    for p,g,f0 in(('ouv',.13,1500),('env',.08,2300),('bon',.22,1700)): [frap(t,g,f0-90*j) for j,t in enumerate(FR[p])]
    for L,g in((PA,.10),(PP,.13)): [frap(t+.05,g,900) for t,_ in L[1:]]
    def craque(t0,g,n):   # bois qui se fend
        for j in range(n): clac(t0+.045*j*(1+.1*(j%3)),g*(1-j/(n+3)),420+97*(j*5%7))
        bruit(t0,t0+.42,300,3500,g*.7,lambda u:np.exp(-u*6))
    craque(FR['ouv'][0]+.02,.08,4); craque(FR['ouv'][1]+.02,.17,10); craque(PA[3][0]+.04,.18,7)
    clac(TETE,.24,2600); clac(SER+.12,.22,900)
    for j in range(int((PH[4][2]-T['vis'])/.4)): bruit(T['vis']+.4*j+.03,T['vis']+.4*j+.30,1800,6000,.035,lambda u:np.sin(np.pi*u/.27)**2)
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','film.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
