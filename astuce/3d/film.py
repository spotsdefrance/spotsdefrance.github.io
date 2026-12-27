import sys,json,subprocess,math,random,numpy as np,cv2,os
sys.path.insert(0,'/home/claude/gus/kit'); import cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30; e=json.load(open('fab/eps.json'))['1']; PH=e['phrases']; MO=e['mots']; FIN=e['fin']; DUR=round(FIN+.55,2)
im=lambda n:cv2.imread(f'im/{n}.jpg'); I={n:im(n) for n in ['dessous','macro','pluie','coupe_0','rouille','huile','table_0','table_1','table_2']}
CL=[im(f'cle_{i}') for i in range(8)]; CL=[c for c in CL if c is not None and c.shape[0]==1536]
ez=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x))); cl=lambda x:max(0,min(1,x))
def mt(p,w,nb=1):
    for x,a,b in MO[p-1]:
        if x.lower().startswith(w):
            nb-=1
            if nb==0: return a
    raise KeyError(w)
def vue(img,cx,cy,z,dx=0,dy=0):
    """cx,cy : point visé (0..1) ramené au centre selon le zoom"""
    h,w=img.shape[:2]; s=W/w*z; x0=min(max(cx*w-W/2/s,0),w-W/s); y0=min(max(cy*h-H/2/s,0),h-H/s); M=np.float32([[s,0,-x0*s+dx],[0,s,-y0*s+dy]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC if s<2.2 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:((x*w-x0)*s+dx,(y*h-y0)*s+dy)),s*w
T=dict(trou=mt(1,'trou'),non=PH[1][1],pluie=PH[2][1],inf=mt(3,'infiltrer') if 0 else mt(3,"s'infiltrer")-.35,sans=PH[3][1],rou=mt(4,'rouillerait')-.1,huile=PH[4][1]-.1,goutte=mt(5,'goutte')-.1,cle=PH[5][1]-.12,table=PH[6][1]-.08,serv=mt(7,'range')-.1,plus=mt(7,'beaucoup'),fin=PH[7][1])
FD=[(T['trou'],'pop'),(T['non']+.2,'pop'),(T['inf'],'plouf'),(T['sans']+.4,'plouf'),(mt(4,'bloquer'),'boum'),(T['goutte'],'pop'),(mt(6,'tourne'),'ding'),(T['serv'],'vent')]
BLEU=(.36,.70,.95)
def goutte(c,x,y,r,col): c.new_path(); c.move_to(x,y-r*1.9); c.curve_to(x+r*.3,y-r*1.1,x+r,y-r*.5,x+r,y); c.arc(x,y,r,0,math.pi); c.curve_to(x-r,y-r*.5,x-r*.3,y-r*1.1,x,y-r*1.9); c.close_path(); c.set_source_rgba(*col,.92); c.fill(); c.arc(x-r*.35,y+r*.05,r*.22,0,7); c.set_source_rgba(1,1,1,.8); c.fill()
def anneau(c,x,y,r,k,col=(1,1,1)): c.save(); c.set_line_width(13); c.set_line_cap(1); c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*k); c.set_source_rgba(0,0,0,.25); c.set_line_width(19); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(12); c.stroke(); c.restore()
def eau(c,P,niv,t):
    x0,y1=P(.200,.684); x1,_=P(.785,.684); _,y0=P(.2,.418); y=y1-(y1-y0)*niv; c.save(); c.new_path(); c.move_to(x0,y1)
    for i in range(41): u=i/40; c.line_to(x0+(x1-x0)*u,y+7*math.sin(u*11+t*5)+4*math.sin(u*23-t*7))
    c.line_to(x1,y1); c.close_path(); g=K.LinearGradient(0,y,0,y1); g.add_color_stop_rgba(0,.50,.82,1,.62); g.add_color_stop_rgba(1,.10,.42,.78,.72); c.set_source(g); c.fill()
    for i in range(41): u=i/40; (c.line_to if i else c.move_to)(x0+(x1-x0)*u,y+7*math.sin(u*11+t*5)+4*math.sin(u*23-t*7))
    c.set_source_rgba(1,1,1,.75); c.set_line_width(6); c.stroke(); c.restore()
def etiq(c,txt,y,k,col=(1,1,1),fg=(.07,.07,.09),size=74):
    if k<=0: return
    c.save(); c.select_font_face("Poppins",0,1); c.set_font_size(size); w=c.text_extents(txt)[4]; s=.7+.3*min(1.0,k)*(1+.10*math.sin(min(1,k)*math.pi)); c.translate(W/2,y); c.scale(s,s); r=34; a,b,ww,hh=-w/2-44,-size*.86,w+88,size*1.42; c.new_path(); c.arc(a+ww-r,b+r,r,-math.pi/2,0); c.arc(a+ww-r,b+hh-r,r,0,math.pi/2); c.arc(a+r,b+hh-r,r,math.pi/2,math.pi); c.arc(a+r,b+r,r,math.pi,1.5*math.pi); c.close_path(); c.set_source_rgba(*col,min(1,k*2)); c.fill(); c.move_to(-w/2,size*.2); c.set_source_rgba(*fg,min(1,k*2)); c.show_text(txt); c.restore()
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
    c.select_font_face("Poppins",0,1); size=84
    while 1:
        c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+22*(len(ws)-1)
        if tot<=940: break
        size-=3
    x=W/2-tot/2; y=1475; c.set_line_join(1); k=ez((t-cur[0][1]+.06)/.12); y+=18*(1-k)
    for (w,a,b),l in zip(cur,ws): on=t>=a-.04; c.move_to(x,y); c.text_path(w); c.set_source_rgba(0,0,0,.55); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(*((1,.86,.22) if on and t<b+.05 else (1,1,1)),k); c.fill(); x+=l+22
def mel(a,b,k): return cv2.addWeighted(a,1-k,b,k,0)
DR=[(random.Random(i).random(),random.Random(i+99).random(),.6+.8*random.Random(i+7).random()) for i in range(90)]
def image(t):
    ov=[]; q=lambda a,b:(t-a)/(b-a)
    if t<T['trou']-.25:
        k=ez(t/1.0); z=1.9-.75*k+.10*q(0,T['trou']); f,P,s=vue(I['dessous'],.55,.62-.08*k,z); ov+=[lambda c:etiq(c,"À quoi sert ce trou ?",330,cl(t/.25) if t<3.2 else cl((3.5-t)/.25),(1,.86,.22))]
        if t<3.4: ov+=[lambda c:anneau(c,*P(.585,.637),58*z/1.15,ez((t-.25)/.5))]
    elif t<T['pluie']-.05:
        a=T['trou']-.25; z=1.0+.30*ez((t-a)/3.6); f,P,s=vue(I['macro'],.60,.52,z); ov+=[lambda c:anneau(c,*P(.66,.527),150*z,ez((t-T['trou'])/.45))]; 
        if t>T['non']+.15: ov+=[lambda c:etiq(c,"C'est fait exprès",330,cl((t-T['non']-.15)/.25))]
    elif t<T['inf']:
        f,P,s=vue(I['pluie'],.5,.45,1.0+.16*q(T['pluie'],T['inf']))
        def pl(c):
            for x,y0,v in DR: y=((y0+t*1.5*v)%1.15-.08)*H; c.move_to(x*1200-40,y); c.line_to(x*1200-52,y+70*v); c.set_source_rgba(.80,.90,1,.42*v); c.set_line_width(4*v); c.stroke()
        ov+=[pl]
    elif t<T['rou']:
        a=T['inf']; z=1.12+.10*q(a,T['rou']); f,P,s=vue(I['coupe_0'],.5,.50,z,0,-120); sansT=t>=T['sans']-.15
        niv=.20+.05*math.sin(t*3) if not sansT else .20+.72*ez((t-T['sans']-.1)/2.7)
        ov+=[lambda c:eau(c,P,niv,t)]
        def det(c):
            x0,y=P(.692,.690)
            for i in range(3): goutte(c,P(.32,.0)[0]+i*0,P(0,.40)[1]+((t*1.6+i/3)%1)*(P(0,.684-.266*niv)[1]-P(0,.42)[1]),13,BLEU)
            if not sansT:
                for i in range(4): u=(t*1.25+i/4)%1; goutte(c,x0,y+30+u*u*520,19,BLEU)
            else: c.rectangle(P(.662,0)[0],P(0,.683)[1],P(.726,0)[0]-P(.662,0)[0],P(0,.727)[1]-P(0,.683)[1]); c.set_source_rgb(.72,.13,.10); c.fill()
        ov+=[det,lambda c:etiq(c,"Sans le trou" if sansT else "Avec le trou",215,cl((t-(T['sans']-.15 if sansT else a))/.22),(.80,.16,.12) if sansT else (.16,.55,.34),(1,1,1))]
    elif t<T['huile']:
        a=T['rou']; sh=0; b=mt(4,'bloquer'); sh=16*math.exp(-(t-b)*7)*math.sin((t-b)*70) if t>b else 0; f,P,s=vue(I['rouille'],.5,.46,1.0+.14*ez((t-a)/2.4),sh,0); f0,_,_=vue(I['coupe_0'],.5,.50,1.22,0,-120); f=mel(f0,f,ez((t-a)/.3)) if t<a+.3 else f
    elif t<T['cle']:
        z=1.05+.75*ez((t-T['huile']-.5)/1.5); f,P,s=vue(I['huile'],.62,.46,z)
        def hu(c):
            x,y=P(.665,.398); x2,y2=P(.652,.462); k=cl((t-T['goutte']+.5)/.45)
            if t<T['goutte']-.05: k>0 and goutte(c,x,y+14*k*z,11*k*z,(.98,.72,.10))
            else: u=(t-T['goutte']+.05)/.28; u<1 and goutte(c,x+(x2-x)*u*u,y+14*z+(y2-y-14*z)*u*u,11*z,(.98,.72,.10))
            if t>T['goutte']+.2: anneau(c,x2,y2,46*z/1.5,ez((t-T['goutte']-.2)/.35),(1,1,1))
        ov+=[hu,lambda c:etiq(c,"1 goutte d'huile",300,cl((t-T['goutte'])/.22))]
    elif t<T['table']:
        n=len(CL)-1; p=(1-math.cos((t-T['cle'])*3.4))/2*n; i=min(int(p),n-1); f,P,s=vue(CL[int(round(p))],.52,.50,1.05+.12*q(T['cle'],T['table']),0,-190)
    else:
        w=math.sin((t-T['table'])*7.5); g=I['table_1' if abs(w)<.28 or t>T['fin'] else ('table_0' if w<0 else 'table_2')]; k=ez((t-T['serv'])/.8)*(1-ez((t-T['plus']+.2)/.7)); f,P,s=vue(g,.5+.10*k,.5+.17*k,1.06+1.0*k+.05*q(T['table'],DUR),0,-210*(1-k))
        if T['serv']+.35<t<T['plus']: 
            def cr(c): x,y=P(.655,.713); r=ez((t-T['serv']-.35)/.2)*74; c.set_line_cap(1); c.set_line_width(24); c.set_source_rgb(.93,.18,.14); c.move_to(x-r,y-r); c.line_to(x+r,y+r); c.stroke(); c.move_to(x+r,y-r); c.line_to(x-r,y+r); c.stroke()
            ov+=[cr]
        if t>T['plus']: ov+=[lambda c:etiq(c,"La réponse au prochain épisode",170,cl((t-T['plus'])/.25),(1,.86,.22),size=56)]
    buf=np.empty((H,W,4),np.uint8); buf[:,:,:3]=f; buf[:,:,3]=255; s_=K.ImageSurface.create_for_data(memoryview(buf).cast("B"),K.FORMAT_RGB24,W,H,W*4); c=K.Context(s_)
    g=K.LinearGradient(0,1180,0,1920); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.paint()
    for o in ov: o(c); c.new_path()
    sous(c,t); s_.flush(); return buf
if __name__=='__main__':
    if sys.argv[1]=='p':
        ts=[.4,2.2,5.4,7.6,9.8,11.9,13.6,15.9,17.6,20.6,21.75,22.2,24,28,30.2,32,33.6]; R=[cv2.resize(image(t)[:,:,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for t in ts]; R+=[R[0]*0]*(18-len(R)); cv2.imwrite('planche.jpg',np.vstack([np.hstack(R[:9]),np.hstack(R[9:])])); sys.exit()
    from moteur import fxs; import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read('fab/voix/01.wav'); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]; x[:len(vv)]+=vv*.95
    m=musique.jouer(PH,FIN+9,DUR+10,'malin',len(PH),21,'/tmp/m.wav'); m=(m.mean(1) if m.ndim>1 else m)[:N]; m=m/np.abs(m).max(); x[:len(m)]+=m*.10*np.minimum(1,(DUR-np.arange(len(m))/SR)/.6)
    for t,k in FD: a=int(t*SR); w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.5
    sf.write('/tmp/a.wav',(np.tanh(x)*.97).astype('f4'),SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/a.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest','pilote.mp4'],stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(image(f/FPS).tobytes())
    p.stdin.close(); print(p.wait(),DUR)
