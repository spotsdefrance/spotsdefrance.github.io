"""film21.py p|v : montage de l'astuce 21 (cadenas) à partir des images 3D animées de im/ (voir lot.sh). Modèle pour les suivantes : suite() lit une séquence rendue à 15 i/s et calcule les images intermédiaires."""
import sys,json,subprocess,math,os,glob,functools,numpy as np,cv2
sys.path.insert(0,os.environ.get('KIT','/home/claude/gus/kit')); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('eps.json'))['21']; PH=e['phrases']; MO=e['mots']; DUR=round(PH[-1][2]+.75,2)
# la ponctuation isolée ( : ? ! ) est rattachée au mot d'avant
for (p,_,_),L in zip(PH,MO):
    k=-1
    for x in p.split():
        if any(c.isalnum() for c in x): k+=1
        else: L[k][0]+='\u00a0'+x
@functools.lru_cache(40)
def im(n): a=cv2.imread(f'im/{n}.jpg'); assert a is not None and a.shape[0]==1536,n; return a
def noms(p): return sorted([os.path.basename(f)[:-4] for f in glob.glob(f'im/{p}_*.jpg')],key=lambda s:float(s.split('_')[1]))
S_={p:noms(p) for p in ['ouv','vide','plein','ronge','table','cle']}
@functools.lru_cache(8)
def flot(a,b):
    A,B=[cv2.cvtColor(cv2.resize(im(n),None,fx=.5,fy=.5),cv2.COLOR_BGR2GRAY) for n in(a,b)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); up=lambda f:cv2.resize(f,(864,1536))*2; return up(d.calc(A,B,None)),up(d.calc(B,A,None))
YY,XX=np.mgrid[0:1536,0:864].astype('f4')
def suite(p,x,mvt=True):
    L=S_[p]; x=max(0,min(len(L)-1,x)); i=min(int(x),len(L)-2); u=x-i
    if u<.02: return im(L[i])
    if u>.98: return im(L[i+1])
    a,b=im(L[i]),im(L[i+1])
    if not mvt: return mel(a,b,u)
    f,g=flot(L[i],L[i+1]); return mel(cv2.remap(a,XX-u*f[...,0],YY-u*f[...,1],1,borderMode=1),cv2.remap(b,XX-(1-u)*g[...,0],YY-(1-u)*g[...,1],1,borderMode=1),u)
def monte(k):   # l'eau monte : on découpe entre l'image « presque vide » et l'image « pleine », avec une surface qui ondule un peu
    a,b=im('plein_3'),im('plein_16'); y=957-236*k; w=y+2.5*np.sin(XX[0]*.035+k*22)*min(1,k*6)*(1-k); m=np.clip(YY-w[None]+.5,0,1)[...,None]; o=a*(1-m)+b*m
    l=np.exp(-((YY-w[None])/2.2)**2)[...,None]*((XX>167)&(XX<679))[...,None]*.45*min(1,k*8); return (o*(1-l)+np.array([255,235,205],'f4')*l).astype('u1')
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
A=PH[0][1]; T=dict(trou=mt(1,'il')-.10,sert=PH[1][1]-.12,sans=PH[2][1]-.10,rou=mt(3,'finirait')-.1,cle=PH[3][1]-.12,huile=mt(4,"c'est")-.1,goutte=mt(4,'goutte'),table=PH[4][1]-.1,sta=mt(5,'on')-.1,rien=mt(5,'sans'),fin=PH[5][1])
FD=[(T['trou']+.1,'pop'),(T['sans']+.05,'boum'),(mt(4,'forcer'),'boum'),(T['goutte']+.1,'pop'),(T['goutte']+.42,'ding'),(T['rien']+.3,'pop'),(T['table'],'vent')]
def goutte(c,x,y,r,col): c.new_path(); c.move_to(x,y-r*1.9); c.curve_to(x+r*.3,y-r*1.1,x+r,y-r*.5,x+r,y); c.arc(x,y,r,0,math.pi); c.curve_to(x-r,y-r*.5,x-r*.3,y-r*1.1,x,y-r*1.9); c.close_path(); c.set_source_rgba(*col,.95); c.fill(); c.arc(x-r*.35,y+r*.05,r*.22,0,7); c.set_source_rgba(1,1,1,.8); c.fill()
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
def image(t):
    ov=[]; q=lambda a,b:(t-a)/(b-a); VERT,ROUGE=(.16,.55,.34),(.80,.16,.12)
    if t<T['trou']:
        z=1.75-.67*ez(t/1.5)+.06*q(0,T['trou']); f,P=vue(suite('ouv',t*15),.51,.60-.12*ez(t/1.5),z); ov+=[lambda c:etiq(c,"À quoi sert ce trou ?",250,1 if t<.02 else cl(.6+t/.3))]
    elif t<T['sert']:
        a=T['trou']; z=1.0+.75*ez((t-a)/1.9); f,P=vue(im('macrob'),.615,.52,z); ov+=[lambda c:anneau(c,*P(.615,.523),130*z,ez((t-a-.35)/.45))]
    elif t<T['sans']:
        a=T['sert']; f,P=vue(suite('vide',(len(S_['vide'])-1)*(1-q(a,T['sans']))),.5,.44,1.10+.10*q(a,T['sans']),0,-250); ov+=[lambda c:etiq(c,"Avec le trou",215,cl((t-a)/.2),VERT,(1,1,1))]
    elif t<T['rou']:
        a=T['sans']; f,P=vue(monte(ez((t-a-.1)/2.2)),.5,.44,1.20-.06*q(a,T['rou']),0,-250); ov+=[lambda c:etiq(c,"Sans le trou",215,cl((t-a)/.2),ROUGE,(1,1,1))]
    elif t<T['cle']:
        a=T['rou']; g=suite('ronge',(len(S_['ronge'])-1)*cl((t-a)/1.35),False); g=mel(im(S_['plein'][-1]),g,ez((t-a)/.3)) if t<a+.3 else g; f,P=vue(g,.5,.44+.14*ez((t-a)/1.6),1.14+.55*ez((t-a)/1.6),0,-250+90*ez((t-a)/1.6)); ov+=[lambda c:etiq(c,"Sans le trou",215,1,ROUGE,(1,1,1))]
    elif t<T['huile']:
        a=T['cle']; b=mt(4,'forcer'); x=2.2+2.2*math.sin((t-a)*6.5) if t<b else 4.4*math.exp(-(t-b)*3)*abs(math.sin((t-b)*14)); sh=9*math.sin(t*75)*(t>b)*math.exp(-(t-b)*4) if t>b else 0; f,P=vue(suite('cle',x),.52,.52,1.05+.30*ez((t-a)/1.6),sh,-240)
    elif t<T['table']:
        a=T['huile']; z=1.15+.85*ez((t-a)/.9); f,P=vue(im('huile'),.62,.45,z)
        def hu(c):
            x,y=P(.665,.398); x2,y2=P(.652,.462); g=T['goutte']; k=cl((t-g+.45)/.4)
            if t<g: k>0 and goutte(c,x,y+14*k*z,11*k*z,(.98,.72,.10))
            else: u=(t-g)/.25; u<1 and goutte(c,x+(x2-x)*u*u,y+14*z+(y2-y-14*z)*u*u,11*z,(.98,.72,.10))
            anneau(c,x2,y2,44*z/1.5,ez((t-g-.25)/.3))
        ov+=[hu]
    else:
        a=T['table']; x=4+4*math.sin((t-a)*7); k=ez((t-T['rien']+.25)/.7)*(1-ez((t-T['fin']+.15)/.6)); f,P=vue(suite('table',x),.5+.10*k,.47+.20*k,1.10+.9*k+.05*q(a,DUR),0,-250+90*k)
        if T['rien']+.25<t<T['fin']-.1:
            def cr(c):
                x,y=P(.655,.713); r=ez((t-T['rien']-.25)/.2)*78; c.set_line_cap(1); c.set_line_width(24); c.set_source_rgb(.93,.18,.14); c.move_to(x-r,y-r); c.line_to(x+r,y+r); c.stroke(); c.move_to(x+r,y-r); c.line_to(x-r,y+r); c.stroke()
            ov+=[cr]
        if t>T['fin']-.35: ov+=[lambda c:etiq(c,"Alors, comment ?",165,cl((t-T['fin']+.35)/.25))]
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
def ruisseau(n,SR,g):
    r=np.random.default_rng(g); x=np.fft.rfft(r.normal(0,1,n)); f=np.fft.rfftfreq(n,1/SR); x*=np.exp(-((np.log(f+1)-np.log(900))/.75)**2); x=np.fft.irfft(x,n); x/=np.abs(x).max(); tt=np.arange(n)/SR
    for _ in range(int(n/SR*22)): a=r.uniform(0,n/SR); u=tt-a; f0=r.uniform(450,1300); x+=(u>0)*.35*np.sin(2*np.pi*(f0*u+f0*2.2*u*u))*np.exp(-np.maximum(u,0)*55)
    return x*np.minimum(1,tt/.04)*np.minimum(1,(n/SR-tt)/.15)
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[float(x) for x in sys.argv[2:]] or [0,.5,1.2,2.4,3.4,4.0,5.0,5.6,6.6,7.4,7.9,9,9.9,10.8,11.8,12.6,13.6,14.2,15,15.65,16.2,17.2,18.3,19.9,20.6,21.2,21.8,22.9]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('voix/21.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,PH[-1][2]+9,DUR+10,'malin',len(PH),21,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    for a,b,g in[(0,T['trou'],.13),(T['sert'],T['sans'],.13)]: i=int(a*SR); w=ruisseau(int((b-a)*SR),SR,int(a)+3); x[i:i+len(w)]+=w*g
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','film.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
