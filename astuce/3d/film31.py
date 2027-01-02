"""film30.py p|v : montage de l'astuce 31 (vis et cure-dents) à partir des images de s31.py. IM = dossier des images."""
import sys,json,subprocess,math,os,glob,functools,numpy as np,cv2
sys.path.insert(0,os.environ.get('KIT','/home/claude/gus/kit')); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('eps.json'))['31']; PH=e['phrases']; MO=e['mots']; DUR=round(PH[-1][2]+.55,2)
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
S_={p:noms(p) for p in ['tient']}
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
T=dict(cd=mt(1,'va')-.06,trou=PH[1][1]-.06,vid=mt(2,'alors')-.06,col=PH[2][1]-.06,enf=mt(3,'enfonce')-.05,cas=mt(3,'et')-.06,sec=PH[3][1]-.10,mord=mt(3+1,'puis')-.06,tient=mt(4,'et')-.06,bou=PH[4][1]-.06)
CHU=.10                                  # la vis commence à lâcher
SNAP=mt(3,'casse')-.02                   # les cure-dents cassent
def seq(p,x,n): return im(f'{p}_{int(max(0,min(n-1,x)))}')
def balance(u): return 6.4*math.exp(-1.1*u)*math.cos(2*math.pi*u/1.15)
TROU=(.475,.195); TROUH=(.480,.588); TETE=(.495,.20)   # places dans les images
FD=[(CHU+.10,'pop'),(T['enf'],'vent'),(T['sec']+.1,'ding'),(mt(4,'mordre'),'ding'),(mt(5,'bougie')-.05,'pop')]
def anneau(c,x,y,r,k,col=(1,1,1)):
    if k<=0: return
    c.save(); c.new_path(); c.set_line_cap(1); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*k); c.set_source_rgba(0,0,0,.25); c.set_line_width(19); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(12); c.stroke(); c.restore()
def etiq(c,txt,y,k,col=(1,.86,.22),fg=(.07,.07,.09),size=78):
    if k<=0: return
    c.save(); c.select_font_face("Poppins",0,1); c.set_font_size(size); w=c.text_extents(txt)[4]; s=.7+.3*k*(1+.10*math.sin(k*math.pi)); c.translate(W/2,y); c.scale(s,s); r=34; a,b,ww,hh=-w/2-44,-size*.86,w+88,size*1.42; c.new_path(); c.arc(a+ww-r,b+r,r,-math.pi/2,0); c.arc(a+ww-r,b+hh-r,r,0,math.pi/2); c.arc(a+r,b+hh-r,r,math.pi/2,math.pi); c.arc(a+r,b+r,r,math.pi,1.5*math.pi); c.close_path(); c.set_source_rgba(*col,min(1,k*2)); c.fill(); c.move_to(-w/2,size*.2); c.set_source_rgba(*fg,min(1,k*2)); c.show_text(txt); c.restore()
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
    if t<T['cd']: k=(t-CHU)*FPS; f,P=vue(im('ouv_vide') if k>25 else seq('ouv',k,26),.5,.44,1.04+.12*ez(t/1.5),choc([CHU+.1],4,9))
    elif t<T['trou']: a=T['cd']; f,P=vue(seq('cd',2+(t-a)*26,20),.5,.56,1.10+.10*ez((t-a)/1.6),choc([a+.27,a+.40,a+.54],3))
    elif t<T['vid']:
        a=T['trou']; f,P=vue(im('ouv_vide'),.475,.235,2.0+.5*ez((t-a)/1.1)); R_=ez((t-a-.15)/.35); ov+=[lambda c:anneau(c,*P(*TROU),128,R_)]
    elif t<T['col']:
        a=T['vid']; f,P=vue(im(f'vid_{int((t-a)*24)%24}'),.5,.68,1.16+.22*ez((t-a)/3)); ov+=[lambda c:etiq(c,"Trou trop large",230,cl((t-mt(2,'vide')+.1)/.22))]
    elif t<T['enf']:
        a=T['col']; f,P=vue(seq('col',(t-a)*24/(T['enf']-a),24),.5,.46,1.05+.10*ez((t-a)/2.2)); ov+=[lambda c:etiq(c,"Colle à bois",215,cl((t-mt(3,'colle')+.05)/.22))]
    elif t<T['cas']: a=T['enf']; f,P=vue(seq('enf',(t-a-.05)*24,20),.49,.50,1.10+.10*ez((t-a)/1.1),choc([a+.78],4))
    elif t<T['sec']: a=T['cas']; f,P=vue(seq('cas',(t-SNAP+6/FPS)*FPS if t>SNAP-.2 else 0,20) if t<SNAP+14/FPS else im('cas_fin'),.49,.50,1.20+.12*ez((t-a)/1.4),choc([SNAP],6))
    elif t<T['mord']:
        a=T['sec']; f,P=vue(im('cas_fin'),.482,.56,1.75+.35*ez((t-a)/1.4)); R_=cl((t-a-.1)/max(.5,T['mord']-a-.25)); ov+=[lambda c:anneau(c,*P(*TROUH),170,R_,(1,.86,.22))]
    elif t<T['tient']:
        a=T['mord']; f,P=vue(seq('mord',(t-a-.12)*19,48),.49,.68,1.16+.24*ez((t-a)/2.6),choc([a+.12+47/19],4)); ov+=[lambda c:etiq(c,"Ça mord !",230,cl((t-mt(4,'bois')+.05)/.22))]
    elif t<T['bou']:
        a=T['tient']; f,P=vue(suite('tient',7+balance(t-a)),.5,.44,1.16-.10*ez((t-a)/1.4)); R_=ez((t-mt(4,'tient')+.05)/.3); ov+=[lambda c:anneau(c,*P(*TETE),105,R_)]
    else:
        a=T['bou']; f,P=vue(seq('bou',(t-mt(5,'refuse')+.1)*19,24),.49,.52,1.28-.16*ez((t-a)/2.4)+.10*ez((t-mt(5,'bougie'))/1.6))
        f=cv2.convertScaleAbs(f,alpha=1-.22*ez((t-mt(5,'pense')+.2)/1.2))
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[float(x) for x in sys.argv[2:]] or [DUR*i/27.5 for i in range(28)]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('voix/31.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,PH[-1][2]+9,DUR+10,'malin',len(PH),30,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    R_=np.random.default_rng(3)
    def bruit(a,b,f0,f1,g,mod):   # frottement : bruit filtré entre f0 et f1
        n=int((b-a)*SR); F=np.fft.rfft(R_.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); F[(fr<f0)|(fr>f1)]=0; w=np.fft.irfft(F,n); w/=np.abs(w).max(); u=np.arange(n)/SR; w*=g*mod(u)*np.minimum(1,np.minimum(u,(b-a)-u)/.05); i=int(a*SR); x[i:i+n]+=w[:max(0,N-i)]
    def clac(a,g,f=1900):
        u=np.arange(int(.12*SR))/SR; w=(np.sin(2*np.pi*f*u)*np.exp(-u*70)+.6*np.sin(2*np.pi*f*.37*u)*np.exp(-u*45)+.5*R_.standard_normal(len(u))*np.exp(-u*160))*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    def frap(a,g,f):   # coup de marteau : métal qui sonne et bois sourd
        u=np.arange(int(.35*SR))/SR; w=(np.sin(2*np.pi*f*u)*np.exp(-u*32)+.6*np.sin(2*np.pi*f*2.71*u)*np.exp(-u*48)+1.3*np.sin(2*np.pi*140*u)*np.exp(-u*38)+.7*R_.standard_normal(len(u))*np.exp(-u*190))*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    def chute(t,g):   # poêle qui sonne en tombant
        u=np.arange(int(.8*SR))/SR; w=sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*d) for f,a,d in((410,1,6),(1130,.6,8),(1870,.45,11),(2950,.25,15)))+.8*R_.standard_normal(len(u))*np.exp(-u*90); i=int(t*SR); w=w*g/2; x[i:i+len(w)]+=w[:max(0,N-i)]
    chute(CHU+.92,.15); bruit(CHU+.15,CHU+.85,300,1600,.05,lambda u:u/.7)
    for j,d in enumerate((.27,.40,.54)): clac(T['cd']+d,.09,1500+170*j)
    for j in range(int((T['col']-T['vid'])/.5)): bruit(T['vid']+.5*j+.03,T['vid']+.5*j+.36,1800,6000,.035,lambda u:np.sin(np.pi*u/.33)**2)
    bruit(mt(3,'colle')-.2,mt(3,'colle')+.15,200,900,.05,lambda u:np.sin(np.pi*u/.35)**2)
    clac(T['enf']+.78,.12,700); [clac(SNAP+.07*j,.15,900+260*j) for j in(0,1)]; bruit(SNAP,SNAP+.15,800,5000,.08,lambda u:np.exp(-u*20))
    for j in range(5): bruit(T['mord']+.12+.48*j,T['mord']+.12+.48*j+.40,250,1400,.055,lambda u:np.sin(np.pi*u/.40)**2)
    clac(T['tient']+.03,.10,1200)
    bruit(mt(5,'refuse')-.1,mt(5,'refuse')+1.1,120,700,.05,lambda u:np.sin(np.pi*u/1.2)); clac(mt(5,'refuse')+1.1,.08,500)
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','film.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
