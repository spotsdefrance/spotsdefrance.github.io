"""film27.py p|v : montage de l'astuce 27 (cuillère dans le trou du manche) à partir des images de s27.py. Même méthode que film21.py."""
import sys,json,subprocess,math,os,glob,functools,numpy as np,cv2
sys.path.insert(0,os.environ.get('KIT','/home/claude/gus/kit')); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('eps.json'))['27']; PH=e['phrases']; MO=e['mots']; DUR=round(PH[-1][2]+.75,2)
# la ponctuation isolée ( : ? ! ) est rattachée au mot d'avant
for (p,_,_),L in zip(PH,MO):
    k=-1
    for x in p.split():
        if any(c.isalnum() for c in x): k+=1
        else: L[k][0]+='\u00a0'+x
@functools.lru_cache(40)
def im(n): a=cv2.imread(f'im/{n}.jpg'); assert a is not None and a.shape[0]==1536,n; return a
def noms(p): return sorted([os.path.basename(f)[:-4] for f in glob.glob(f'im/{p}_*.jpg')],key=lambda s:float(s.split('_')[1]))
S_={p:noms(p) for p in ['ouv','cote','gliss','mur','metre']}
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
T=dict(large=mt(1,'et')-.12,trou=PH[1][1]-.12,mur=PH[2][1]-.12,gliss=PH[3][1]-.12,tombe=mt(4,'et')-.10,sale=mt(4,'lieu')-.22,metre=PH[4][1]-.12,fin=PH[5][1])
FD=[(T['trou']+.45,'pop'),(T['mur'],'vent'),(mt(4,'glisser')+.45,'pop'),(T['sale']+.05,'boum'),(T['metre'],'vent'),(mt(5,'elle'),'ding')]
TROU,RT,FENTE=(.58,.517),165,(.178,.635)
def boucle(p,t):   # goutte : 20 images à 15 i/s qui se répètent
    x=round(t*30)/2%20; i=int(x); u=x-i
    return im(f'{p}_{x:g}') if u==0 or 8<=i<=18 else mel(im(f'{p}_{i}'),im(f'{p}_{(i+1)%20}'),u) if i==19 else suite2(p,i,u)
def suite2(p,i,u):
    a,b=f'{p}_{i}',f'{p}_{(i+1)%20}'; f,g=flot(a,b); return mel(cv2.remap(im(a),XX-u*f[...,0],YY-u*f[...,1],1,borderMode=1),cv2.remap(im(b),XX-(1-u)*g[...,0],YY-(1-u)*g[...,1],1,borderMode=1),u)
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
    ov=[]; q=lambda a,b:(t-a)/(b-a); ROUGE=(.80,.16,.12)
    if t<T['large']:
        z=1.42-.27*ez(t/1.6); f,P=vue(boucle('cote',t+7/15),.47,.44,z); ov+=[lambda c:etiq(c,"Qui tient la cuillère ?",215,1 if t<.02 else cl(.6+t/.3))]
    elif t<T['trou']:
        a=T['large']; f,P=vue(boucle('ouv',t+7/15),.5,.45,1.02+.16*ez((t-a)/1.6)); ov+=[lambda c:etiq(c,"Qui tient la cuillère ?",215,1)]
    elif t<T['mur']:
        a=T['trou']; z=1.02+.38*ez((t-a)/1.5); f,P=vue(im('trou'),.53,.51,z); ov+=[lambda c:anneau(c,*P(*TROU),RT*z,ez((t-a-.35)/.45))]
    elif t<T['gliss']:
        a=T['mur']; x=2+2*math.cos((t-a)*3.4)*math.exp(-(t-a)*.35); f,P=vue(suite('mur',x*4),.5,.46,1.04+.10*ez((t-a)/2.5))
    elif t<T['tombe']:
        a=T['gliss']; b=mt(4,'glisser')+.5; f,P=vue(im(f"gliss_{round(48*cl((t-b+1.6)/1.6))/4:g}"),.60,.45,1.03+.10*ez((t-a)/2.2))
    elif t<T['sale']:
        a=T['tombe']; f,P=vue(boucle('cote',t-a+.35),.47,.46,1.06+.20*ez((t-a)/1.8))
    elif t<T['metre']:
        a=T['sale']; f,P=vue(im('sale'),.42,.45,1.12+.16*ez((t-a)/1.4),9*math.sin((t-a)*70)*math.exp(-(t-a)*9)); ov+=[lambda c:etiq(c,"Sans l'astuce",215,cl((t-a)/.2),ROUGE,(1,1,1))]
    else:
        a=T['metre']; b=mt(5,'elle'); k=ez((t-a-.5)/1.5); f,P=vue(im(f"metre_{round(25*cl((t-a)*1.2))/5:g}"),.5+(FENTE[0]-.5)*k,.45+(FENTE[1]-.40)*k,1.04+.75*k+.05*q(a,DUR)); R_=ez((t-b+.35)/.4); ov+=[lambda c:anneau(c,*P(*FENTE),150,R_)]
        if t>b: ov+=[lambda c:etiq(c,"Elle remplace qui ?",215,cl((t-b)/.25))]
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[float(x) for x in sys.argv[2:]] or [DUR*i/27.5 for i in range(28)]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]
        while len(R)%7: R.append(R[0]*0)
        cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[i:i+7]) for i in range(0,len(R),7)])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('voix/27.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,PH[-1][2]+9,DUR+10,'malin',len(PH),27,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    def ploc(a,g):
        u=np.arange(int(.22*SR))/SR; w=np.sin(2*np.pi*(330*u+1500*u*u))*np.exp(-u*24)*np.minimum(1,u*400)*g; i=int(a*SR); x[i:i+len(w)]+=w[:max(0,N-i)]
    for a,b,d in[(0,T['trou'],7/15),(T['tombe'],T['sale'],.35-T['tombe'])]:   # un « ploc » quand la goutte touche la sauce (image 14,7 de la boucle)
        for k in range(12): s=14.7/15-d+k*20/15; a<=s<b-.05 and ploc(s,.30)
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','film.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
