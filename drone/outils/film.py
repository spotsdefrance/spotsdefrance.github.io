import json,sys,os,subprocess,wave,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from cam import cam
R=48000;S='/home/claude/shorts/'
def ar(s,w):
    f=ImageFont.truetype(S+'archivo.ttf',s);f.set_variation_by_axes([w]);return f
be=lambda s:ImageFont.truetype(S+'besley.ttf',s)
def voix(n,P):
    """P['dit'] : phrases (texte dit, [morceaux affichés]) -> piste, sous-titres"""
    from kokoro_onnx import Kokoro
    k=Kokoro('/home/claude/voix/kokoro.onnx','/home/claude/voix/voices.bin');t=.12;out=np.zeros(int(40*R));sub=[]
    for q in P['dit']:
        a,r=k.create(q[0],voice='ff_siwis',speed=P.get('vit',1.08),lang='fr-fr');a=np.trim_zeros(np.where(np.abs(a)<.004,0,a));a=np.interp(np.arange(int(len(a)*R/r))*r/R,np.arange(len(a)),a);i=int(t*R);out[i:i+len(a)]+=a;D=len(a)/R;m=q[1];w=np.array([len(x)+3 for x in m],float);c=np.r_[0,np.cumsum(w)/w.sum()]*D+t
        sub+= [(c[j],c[j+1]+(.18 if j==len(m)-1 else 0),m[j]) for j in range(len(m))];t+=D+(q[2] if len(q)>2 else .22)
    v=out[:int(t*R)];v/=np.abs(v).max();return v,sub,t
def mix(n,P,v,TT,T0):
    N=int(TT*R);rg=np.random.default_rng(5);w=wave.open(S+f"son-{P.get('mus','sombre')}.wav");m=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768.;m=np.concatenate([m,m[int(5*R):]])[:N]
    vv=np.zeros(N);vv[:min(N,len(v))]=v[:N];e=np.abs(vv);K=int(.12*R);e=np.convolve(e,np.ones(K)/K,'same');du=1-.55*np.clip(e*9,0,1);du=np.convolve(du,np.ones(K)/K,'same')
    t=np.arange(N)/R
    def band(x,a,b):
        F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F*np.exp(-(np.log(np.maximum(q,1)/np.sqrt(a*b))/np.log(b/a)*1.6)**2),len(x))
    y=m*.42*du[:,None]
    for c in(0,1):
        z=band(rg.normal(size=N),200,2200);z/=z.std();g=np.clip(t/(T0*.8),0,1)**2*np.clip((T0+.35-t)/.7,0,1);y[:,c]+=z*g*.10
        lo=band(rg.normal(size=N),120,500);lo/=lo.std();y[:,c]+=lo*.012
    u=np.clip(t-T0,0,None);y+=(np.sin(2*np.pi*(38*u+2.5*(1-np.exp(-u/.05))))*np.exp(-u/.5)*(t>=T0)*.40)[:,None]
    y+=(vv*.80)[:,None];y*=np.clip((TT-t)/.12,0,1)[:,None];y=np.tanh(y*1.15);y*=.86/np.abs(y).max();sf.write(f'd/{n}/son.wav',y,R)
def cadre(txt,W=1080,H=1920,y=1240,s=84):
    f=ar(s,800);L=[];c=''
    for m in txt.split():
        q=(c+' '+m).strip()
        if f.getlength(q)>880 and c:L.append(c);c=m
        else:c=q
    L.append(c)
    if len(L)==2: # deux lignes équilibrées, jamais un mot seul
        w=txt.split();L=min(([' '.join(w[:i]),' '.join(w[i:])] for i in range(1,len(w))),key=lambda l:max(f.getlength(l[0]),f.getlength(l[1])))
    a=Image.new('L',(W,H),0);d=ImageDraw.Draw(a);P=[((W-f.getlength(l))/2,y+i*int(s*1.18),l) for i,l in enumerate(L)]
    for x,yy,l in P:d.text((x,yy),l,font=f,fill=255,stroke_width=9,stroke_fill=255)
    sh=a.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).point(lambda v:int(v*.75));o=Image.new('RGBA',(W,H),(8,10,16,0));o.putalpha(sh);d=ImageDraw.Draw(o)
    for x,yy,l in P:d.text((x,yy),l,font=f,fill=(255,250,240,255),stroke_width=5,stroke_fill=(12,14,20,255))
    return np.array(o)
def nom(P,W=1080,H=1920):
    a=Image.new('L',(W,H),0);d=ImageDraw.Draw(a);f=be(118 if be(118).getlength(P['nom'])<930 else int(118*930/be(118).getlength(P['nom'])));g=ar(46,680);T=[((70,200),P['nom'],f),((74,368),P['dep'],g)]
    for p,l,q in T:d.text(p,l,font=q,fill=255,stroke_width=6,stroke_fill=255)
    sh=a.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(6)).resize((W,H)).point(lambda v:int(v*.6));o=Image.new('RGBA',(W,H),(8,10,16,0));o.putalpha(sh);d=ImageDraw.Draw(o)
    for p,l,q in T:d.text(p,l,font=q,fill=(255,250,240,255))
    d.text((74,1850),P.get('credit','Images : IGN, NASA'),font=ar(24,520),fill=(255,250,240,170));return np.array(o)
def carte(W=1080,H=1920):
    o=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(o);c=(250,241,222,255);ro=(155,28,34,255)
    m=lambda y,t,f,q=c:d.text(((W-f.getlength(t))/2,y),t,font=f,fill=q)
    d.rounded_rectangle((70,520,1010,1290),44,fill=ro);x,y=540,640
    d.polygon([(x-58,y+22),(x+58,y+22),(x,y+112)],fill=c);d.ellipse((x-66,y-66,x+66,y+66),fill=c);d.ellipse((x-25,y-25,x+25,y+25),fill=ro)
    m(778,'Lien sur ma chaîne',ar(82,800));m(895,'spots-de-france.fr',ar(94,800))
    d.rounded_rectangle((150,1035,930,1235),26,fill=c);m(1055,'-30 % avec le code',ar(44,650),(40,30,30,255));m(1115,'YTBSHORT30',ar(98,850),ro)
    return np.array(o)
def pose(F,I,a=1.):
    ys=np.where(I[...,3].any(1))[0]
    if not len(ys):return
    y0,y1=ys[0],ys[-1]+1;A=I[y0:y1,:,3:4].astype(np.uint16);
    if a<1:A=(A*a).astype(np.uint16)
    F[y0:y1]=((I[y0:y1,:,:3]*A+F[y0:y1]*(255-A))//255).astype(np.uint8)
def film(n,seul=None):
    P=json.load(open('lieux.json'))[n];I=json.load(open(f'd/{n}/info.json'));z=P.get('z',I['z'])+P.get('dz',0);v,sub,tv=voix(n,P);TT=round(tv+P.get('fin',1.5),2);tc=sub[-1][0]-.1;K=dict(P.get('cam',{}));K['TT']=TT;T0=K.get('T0',4.0);N=cam(f'd/{n}/cam.bin',I['la'],I['lo'],z,**K)-1;mix(n,P,v,N/30,T0)
    json.dump([sub,TT],open(f'd/{n}/sub.json','w'));print(n,'durée',TT,'images',N)
    if seul=='son':return
    C=[(a,b,cadre(x)) for a,b,x in sub];NM=nom(P);CA=carte();ENV={**os.environ,**{k:str(x) for k,x in P.get('env',{}).items()}};W,H=1080,1920
    p=subprocess.Popen(['./'+P.get('bin','t'),f'd/{n}',f'd/{n}/cam.bin',str(W),str(H),str(P.get('spp',4)),'0',str(N),'1',str(I['la']),str(I['lo']),str(z)]+[str(x) for x in P.get('mur',(.42,.40,.36))],stdout=subprocess.PIPE,env=ENV)
    o=f'd/{n}/film.mp4';e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'd/{n}/son.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-c:a','aac','-b:a','192k',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    nu=P.get('nuit',0);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vg=(1-.55*(((xx/W-.5)**2)*1.3+((yy/H-.5)**2)*1.5))[...,None]
    for i in range(N):
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        F=np.frombuffer(b,np.uint8).reshape(H,W,3).copy();t=i/30
        if P.get('leve') and t>T0-1.2:
            a=P['leve']*min(1,(t-T0+1.2)/1.2);F=cv2.LUT(F,np.clip(255*(np.arange(256)/255.)**(1-a),0,255).astype(np.uint8))
        if nu and t>T0-.5:
            k=min(max((t-T0+.5)/(TT-T0-1.2),0),1);k=k*k*(3-2*k)*nu
            if k>.004:
                lut=[np.clip(255*((np.arange(256)/255.)**(1+.22*k))*(1-k*q),0,255).astype(np.uint8) for q in(.66,.56,.34)];G=cv2.merge([cv2.LUT(F[...,c],lut[c]) for c in range(3)]);F=(G*(1-k+k*vg)).astype(np.uint8)
        if t>T0-.3 and t<tc:pose(F,NM,min(1,(t-T0+.3)/.3))
        for a,b_,q in C:
            if a<=t<b_ and t<tc:pose(F,q);break
        if t>=tc:
            q=min(1,(t-tc)/.22);F=(F*(1-.45*q)).astype(np.uint8);q=1-(1-q)**3;pose(F,np.roll(CA,int((1-q)*260),0),q)
        e.stdin.write(F.tobytes())
    e.stdin.close();assert e.wait()==0;os.rename(o+'.tmp.mp4',o)
if __name__=='__main__':film(*sys.argv[1:])
