"""film28.py p|v : montage de l'astuce 28 (mètre ruban accroché à une vis) à partir des images de s28.py. IM = dossier des images."""
import sys,json,subprocess,math,os,glob,functools,numpy as np,cv2
sys.path.insert(0,os.environ.get('KIT','/home/claude/gus/kit')); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('eps.json'))['28']; PH=e['phrases']; MO=e['mots']; DUR=round(PH[-1][2]+.75,2)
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
S_={p:noms(p) for p in ['ouv','tour','fente','acc','plan','cray','pa','pb']}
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
T=dict(tour=mt(1,'et')-.10,fente=PH[1][1]-.12,acc=PH[2][1]-.12,plan=mt(3,'et')-.06,cray=PH[3][1]-.12,haut=mt(4,'ton')-.10,pa=PH[4][1]-.12,pb=PH[4][1]+2.95,fin=PH[5][1])
T['pb']=mt(5,'tes')-.12; CLAC=T['acc']+1.12; GR=T['plan']+.25,T['plan']+2.25
FD=[(mt(2,'fente'),'pop'),(mt(2,'exprès')-.35,'pop'),(T['plan'],'vent'),(GR[1],'ding'),(mt(4,'compas'),'ding'),(T['pa'],'vent'),(mt(5,'à',2),'pop')]
@functools.lru_cache(1)
def metre_(): a=cv2.imread(f'{DI}/haut_metre.png',-1); a=(a if a.shape[0]==1792 else cv2.resize(a,(1792,1792))).astype('f4'); a[...,3]/=255; a[...,:3]*=a[...,3:]; return a
def haut(a,a0):   # vue de dessus : le ruban tourne autour de la vis, le trait se referme quand a = a0+360
    A,B=im('haut_fond'),im('haut_trait'); m=np.zeros(A.shape[:2],'u1'); DA=math.degrees(math.atan2(-.86,3.7)); n=90; P=[(896,896)]+[(896+1300*math.cos(math.radians(a0+DA+(a-a0)*k/n)),896-1300*math.sin(math.radians(a0+DA+(a-a0)*k/n))) for k in range(n+1)]
    cv2.fillPoly(m,[np.int32(P)],255); f=np.where(m[...,None]>0,B,A).astype('f4'); q=cv2.warpAffine(metre_(),cv2.getRotationMatrix2D((895.5,895.5),a,1),(1792,1792)); return np.clip(f*(1-q[...,3:])+q[...,:3],0,255).astype('u1')
FENTE=(.425,.487)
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
    x=W/2-tot/2; k=ez((t-cur[0][1]+.06)/.10); y=1450+16*(1-k); c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws): on=a-.04<=t<b+.05; c.move_to(x,y); c.text_path(w); c.set_source_rgba(0,0,0,.6*k); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(*((1,.86,.22) if on else (1,1,1)),k); c.fill(); x+=l+22
OUV=lambda t,l:abs(math.sin(math.pi*min(1,max(0,t)/l)))
def image(t):
    ov=[]; q=lambda a,b:(t-a)/(b-a); ROUGE=(.80,.16,.12)
    if t<T['tour']:
        f,P=vue(pose('ouv',t/T['tour'],False),.5,.40,1.14-.10*ez(t/2.2)); ov+=[lambda c:etiq(c,"Qui tient l'autre bout ?",215,1 if t<.02 else cl(.6+t/.3))]
    elif t<T['fente']:
        a=T['tour']; f,P=vue(pose('tour',q(a,T['fente'])),.52,.44,1.02+.12*ez((t-a)/2.2)); ov+=[lambda c:etiq(c,"Qui tient l'autre bout ?",215,1)]
    elif t<T['acc']:
        a=T['fente']; b=mt(2,'exprès')-.35; k=.10*ez((t-a)/2.4)+.42*ez((t-b)/.22); z=1.02+k; f,P=vue(pose('fente',ez((t-a)/1.9)),.5+(FENTE[0]-.5)*k,.42,z); R_=ez((t-mt(2,'fente')+.15)/.4)*(1-ez((t-b+.05)/.15)); ov+=[lambda c:anneau(c,*P(*FENTE),185*z,R_)]
    elif t<T['plan']:
        a=T['acc']; k=(t-a-.2)/(CLAC-a-.2); f,P=vue(pose('acc',k),.52,.42,1.03+.10*ez((t-a)/1.6),7*math.sin((t-CLAC)*75)*math.exp(-(t-CLAC)*12)*(t>CLAC))
    elif t<T['cray']:
        a=T['plan']; k=cl((t-GR[0])/(GR[1]-GR[0])); k=1-(1-k)**2 if k>.5 else 1.5*k; k=ez((t-GR[0])/(GR[1]-GR[0])); f,P=vue(pose('plan',k),.5,.42,1.02+.06*ez((t-a)/3)); n=int(round((3+21.6*k)/.16)); ov+=[lambda c:etiq(c,f"{n} cm",215,cl((t-a)/.2),ROUGE if 0 else (1,.86,.22),(.07,.07,.09),104)]
    elif t<T['haut']:
        a=T['cray']; f,P=vue(pose('cray',q(a,T['haut'])),.5,.50,1.02+.12*ez((t-a)/2.6))
    elif t<T['pa']:
        a=T['haut']; b=mt(4,'compas'); k=cl((t-a)/(b+.25-a)); g=haut(-62+124*(k*(1.6-.6*k)),62-360); z=(1.23-.05*ez((t-a)/1.6)); M=np.float32([[z,0,540-895.5*z],[0,z,800-895.5*z]]); f=cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        if t>b: ov+=[lambda c:etiq(c,"Compas géant",215,cl((t-b)/.22))]
    else:
        w=T['pa'] if t<T['pb'] else T['pb']; p='pa' if t<T['pb'] else 'pb'; o=max([OUV(t-x,.55) for x in(mt(5,'pince'),mt(5,'pince')+.62,T['pb']+.35,T['pb']+.97,T['fin']+.35) if 0<=t-x<=.55],default=0)
        f,P=vue(pose(p,o),.5,.45,1.03+(.10*ez((t-w)/3.4) if p=='pa' else .13*(t-w)/(DUR-w)))
        if t>mt(5,'à',2): ov+=[lambda c:etiq(c,"Quel rapport ?",215,cl((t-mt(5,'à',2))/.25))]
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[float(x) for x in sys.argv[2:]] or [DUR*i/27.5 for i in range(28)]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('voix/28.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,PH[-1][2]+9,DUR+10,'malin',len(PH),28,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    R_=np.random.default_rng(3)
    def bruit(a,b,f0,f1,g,mod):   # frottement : bruit filtré entre f0 et f1
        n=int((b-a)*SR); F=np.fft.rfft(R_.standard_normal(n)); fr=np.fft.rfftfreq(n,1/SR); F[(fr<f0)|(fr>f1)]=0; w=np.fft.irfft(F,n); w/=np.abs(w).max(); u=np.arange(n)/SR; w*=g*mod(u)*np.minimum(1,np.minimum(u,(b-a)-u)/.05); i=int(a*SR); x[i:i+n]+=w[:max(0,N-i)]
    gr=lambda u:.65+.35*np.sin(2*np.pi*5.3*u+np.sin(u*9))
    bruit(0,T['tour'],1800,5200,.10,gr); bruit(T['cray'],T['haut'],1800,5200,.13,gr); bruit(T['haut'],mt(4,'compas')+.25,1800,5200,.09,gr); bruit(*GR,900,4200,.12,lambda u:.35+.65*(np.sin(2*np.pi*46*u)>0))
    def clac(a,g,f=1900):
        u=np.arange(int(.12*SR))/SR; w=(np.sin(2*np.pi*f*u)*np.exp(-u*70)+.6*np.sin(2*np.pi*f*.37*u)*np.exp(-u*45)+.5*R_.standard_normal(len(u))*np.exp(-u*160))*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    clac(CLAC,.40); [clac(b+.53,.22,900) for b in(mt(5,'pince'),mt(5,'pince')+.62,T['pb']+.35,T['pb']+.97,T['fin']+.35)]
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','film.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
