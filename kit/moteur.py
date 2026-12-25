import json,math,subprocess,sys,os,random
import numpy as np, cairocffi as K, soundfile as sf
W,H,FPS=1080,1920,30
GY=1330; CX=540
INK=(.11,.11,.13); OR=(1,.42,.11); WH=(1,1,1)
sin,cos,pi=math.sin,math.cos,math.pi
NZ=[random.Random(5).uniform(-1.7,1.7) for _ in range(4099)]
def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def rnd(i,k=0): return random.Random(i*7919+k*104729+3).random()
def hexc(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
# ---------- dessin
class D:
    def __init__(s,c,E,t,f):
        s.c,s.E,s.t=c,E,t; s.b=int(t*6)%3; s.z=E.zoom(t); s.m=(1/s.z-1)*W; s.cam=E.X(t); s.alt=E.Y(t); s.bg=E.tint; s.f=f
        s.t2=mix(E.tint,(.35,.35,.42),.16); s.t3=mix(E.tint,(.25,.25,.33),.34); s.far=mix(INK,E.tint,.62); s.ink=INK; s.lw=7
    def n(s,x,y): 
        h=(int(x)*73+int(y)*151+s.b*911)%4099; return x+NZ[h],y+NZ[(h*7+13)%4099]
    def _p(s,fill,col,w):
        c=s.c
        if fill: c.set_source_rgb(*fill); c.fill_preserve() if col!=0 else c.fill()
        if col!=0: c.set_source_rgb(*(col or s.ink)); c.set_line_width(w or s.lw); c.stroke()
        c.new_path()
    def L(s,pts,w=None,col=None,close=False,fill=None):
        c=s.c; c.move_to(*s.n(*pts[0]))
        for p in pts[1:]: c.line_to(*s.n(*p))
        if close or fill: c.close_path()
        s._p(fill,col,w)
    def S(s,pts,w=None,col=None,close=False,fill=None):
        c=s.c; P=[s.n(*p) for p in pts]; n=len(P)
        c.move_to(*P[0]); cyc=close or bool(fill and close)
        for i in range(n if close else n-1):
            g=(lambda j:P[j%n]) if close else (lambda j:P[max(0,min(n-1,j))])
            a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
            c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        s._p(fill,col,w)
    def O(s,x,y,r,fill=None,col=None,w=None,ry=None):
        c=s.c; x,y=s.n(x,y); c.save(); c.translate(x,y); c.scale(1,(ry or r)/r); c.arc(0,0,r,0,2*pi); c.restore(); s._p(fill,col,w)
    def R(s,x,y,w,h,fill=None,col=None,lw=None): s.L([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],lw,col,True,fill)
    def T(s,txt,x,y,size=60,col=None,font="Comic Relief",bold=False):
        c=s.c; c.select_font_face(font,K.FONT_SLANT_NORMAL,K.FONT_WEIGHT_BOLD if bold else K.FONT_WEIGHT_NORMAL); c.set_font_size(size)
        e=c.text_extents(txt); c.move_to(x-e[4]/2,y); c.set_source_rgb(*(col or s.ink)); c.show_text(txt); c.new_path()
    def at(s,x,y,fn,k=1,flip=1,rot=0,*a,**q):
        if k<=0: return
        if -900-s.m<x<W+900+s.m and -1500-s.m<y<H+1500+s.m:
            k=max(k,.004); c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k*flip,k); lw=s.lw; s.lw=lw/max(k,.25)**.6; fn(s,*a,**q); s.lw=lw; c.restore()
    def wx(s,X,par=1): return CX+(X-s.cam)*par
    def wy(s,Y): return Y+s.alt
    def w(s,X,Y,fn,*a,**q): s.at(s.wx(X),s.wy(Y),fn,*a,**q)   # objet dans le monde
    def strip(s,par,sp,y,fn,jit=.3,k=1,far=False,x0=None,x1=None,alt=1):
        o=s.cam*par; ink=s.ink
        if far: s.ink=s.far
        for i in range(math.floor((o-800-s.m/2)/sp),math.ceil((o+800+s.m/2)/sp)+1):
            X=i*sp+(rnd(i,1)-.5)*jit*sp
            if (x0 is None or X>=x0*par) and (x1 is None or X<=x1*par):
                s.at(CX+X-o,y+s.alt*alt,lambda d,i=i:fn(d,i),k*(.85+.3*rnd(i,2)))
        s.ink=ink
    def ground(s,fill=None,tuft=True,Y=GY,x0=None,x1=None,amp=0):
        y=s.wy(Y)
        if y>H+60+s.m: return
        lo,hi=-40-s.m,W+40+s.m; a=max(lo,s.wx(x0)) if x0 is not None else lo; b=min(hi,s.wx(x1)) if x1 is not None else hi
        if b<=a: return
        s.L([(a,y),(b,y),(b,H+60+s.m),(a,H+60+s.m)],col=0,close=True,fill=fill or s.t2)
        s.L([(a,y),(b,y)],9)
        if tuft: s.strip(1,190,Y+95,lambda d,i:(d.L([(-22,0),(22,0)],6) if i%3 else d.L([(-14,-16),(-5,0),(0,-22),(6,0),(16,-14)],5)),1,x0=x0,x1=x1)
    def cloud(s,y=520,par=.12,sp=620): s.strip(par,sp,y,lambda d,i:(d.c.translate(0,140*rnd(i,5)),cloud(d)),.4,far=True,alt=.3)
# ---------- poses  (angles absolus en degrés, 0 = vers le bas, + = vers l'avant)
def pose(n,p):
    s,k=sin(p),cos(p); q=dict(l=3,a=[-8,4,10,22],g=[-5,-6,7,5],h=0,free=0)
    def legs(A,B): return [A*s,A*s-B*max(0,k)-4,-A*s,-A*s-B*max(0,-k)-4]
    if n=='stand': q['a']=[-8+2*s,4,10-2*s,22]
    elif n=='walk': q.update(l=5,g=legs(28,42),a=[-26*s,-26*s+18,26*s,26*s+18])
    elif n=='run': q.update(l=16,g=legs(48,80),a=[-50*s,-50*s+85,50*s,50*s+85])
    elif n=='tired': q.update(l=28,g=legs(16,20),a=[12,8,20,12],h=25)
    elif n=='push': q.update(l=30,g=legs(26,30),a=[78,86,86,92])
    elif n=='carry': q.update(l=2,g=legs(24,36),a=[165,178,-165,-178])
    elif n=='hold': q.update(l=3,g=legs(24,36),a=[-20*s,-20*s+15,60,165])
    elif n=='holdst': q.update(a=[-8,4,60,165])
    elif n=='phone': q.update(l=8,g=legs(24,36),a=[-18*s,-18*s+15,30,120],h=28)
    elif n=='jump': q.update(l=8,a=[150,165,120,150],g=[45,-35,-15,-60])
    elif n=='crawl': q.update(l=76,a=[8+26*s,14+26*s,8-26*s,14-26*s],g=[2-24*s,-88,2+24*s,-88],h=-55)
    elif n=='swim': q.update(l=80,a=[math.degrees(p)%360,math.degrees(p)%360+10,math.degrees(p+pi)%360,math.degrees(p+pi)%360+10],g=[-82+16*sin(3*p),-88+20*sin(3*p-1),-82-16*sin(3*p),-88-20*sin(3*p-1)],h=-50,free=1)
    elif n=='climb': q.update(l=8,a=[128+38*s,160+18*s,128-38*s,160-18*s],g=[48-32*s,-12-14*s,48+32*s,-12+14*s],h=-12)
    elif n=='stairs': q.update(l=9,g=[38+34*s,-6+8*s,38-34*s,-6-8*s],a=[-26*s,-26*s+18,26*s,26*s+18])
    elif n=='sit': q.update(l=-8,g=[118,28,128,38],a=[35,48,28,40])
    elif n=='chair': q.update(l=2,g=[84,4,90,12],a=[35,60,28,55])
    elif n=='sad': q.update(l=16,g=[118,28,128,38],a=[60,75,55,70],h=35)
    elif n=='lie': q.update(l=-88,g=[88,90,70,30],a=[-120,-60,100,95])
    elif n=='flat': q.update(l=89,g=[-86,-90,-92,-90],a=[120,95,60,90])
    elif n=='think': q.update(a=[-10,30,25,152],h=8+3*s)
    elif n=='point': q.update(a=[-10,4,88,92])
    elif n=='up': q.update(l=-3,a=[-8,4,10,22],h=-28)
    elif n=='cheer': q.update(l=-2,a=[150+12*s,165+12*s,-150+12*s,-165+12*s])
    elif n=='wave': q.update(a=[-8,4,130,165+25*s])
    elif n=='hands': q.update(l=2,a=[-60,20,60,-20])
    elif n=='shake': q.update(l=8+2*s,a=[30,100+4*s,34,110-4*s],g=[-6+3*s,2,6-3*s,2],h=6)
    elif n=='slide': q.update(l=14,a=[-70+8*s,-80,75-8*s,85],g=[-18,-24,24,6])
    elif n=='spin': q.update(l=0,a=[95,100,-95,-100],g=[0,0,70,-50])
    elif n=='fall': q.update(l=-55+10*s,a=[-140+25*s,-150,130-25*s,140],g=[80,60,45,95],free=1)
    elif n=='dig': q.update(l=38+14*s,a=[40+30*s,60+30*s,60+30*s,80+30*s],g=[-24,-20,30,8],h=15)
    elif n=='hammer': q.update(l=22,g=[80,-88,95,0],a=[30,60,100+45*s,120+50*s],h=15)
    elif n=='lean': q.update(l=36,g=legs(22,26),a=[-10,30,60,130],h=14)
    elif n=='row': q.update(l=8+16*s,g=[92,60,96,64],a=[70+8*s,78,74+8*s,82],free=1)
    elif n=='bow': q.update(l=60,a=[70,60,-40,-30],h=20)
    elif n=='shout': q.update(l=10,a=[70,150,80,155],h=-10)
    elif n=='hug': q.update(l=10,a=[70,95,80,100])
    elif n=='tip': q.update(l=2,g=[4,4,6,6],a=[-20*s,-20*s+30,20*s,20*s+30],h=10)
    elif n=='geant': q.update(l=-10,g=legs(40,30),a=[-45*s,-45*s+20,45*s,45*s+20],h=-12)
    elif n=='trois': q.update(l=10*s,g=[50*s,-40+50*k,-50*s,-40-50*k],a=[60*s,100,-60*s,-20])
    return q
RATE=dict(walk=7,run=13,crawl=7,swim=5,climb=8,stairs=8,push=6,carry=7,hold=7,phone=6,tired=4,cheer=14,wave=14,shake=45,dig=7,hammer=14,fall=9,row=4,tip=12,geant=4.5,trois=7,lean=6,slide=5)
SPD=dict(walk=230,run=560,crawl=120,swim=240,push=170,carry=210,hold=220,phone=200,tired=80,slide=420,tip=110,geant=260,trois=200,lean=110,row=170)
def lerp(a,b,k):
    o={}
    for i in a:
        o[i]=[x+(y-x)*k for x,y in zip(a[i],b[i])] if isinstance(a[i],list) else a[i]+(b[i]-a[i])*k
    return o
def body(d,x,y,q,k=1,face=1,sock=None,acc=(),eyes='o',mouth=0,bare=False,rot=0,look=0,col=None):
    """x,y : point au sol (ou bassin si pose libre)"""
    c=d.c; T1,T2,TR,A1,A2,HR=84,84,128,64,66,60
    r=math.radians
    def go(p,a,l): return (p[0]+l*sin(r(a)),p[1]+l*cos(r(a)))
    hip=(0,0); nk=(TR*sin(r(q['l'])),-TR*cos(r(q['l']))); sh=(nk[0]*.88,nk[1]*.88)
    ha=q['l']+q['h']; hd=(nk[0]+(HR+3)*sin(r(ha)),nk[1]-(HR+3)*cos(r(ha)))
    k1=go(hip,q['g'][0],T1);f1=go(k1,q['g'][1],T2);k2=go(hip,q['g'][2],T1);f2=go(k2,q['g'][3],T2)
    e1=go(sh,q['a'][0],A1);h1=go(e1,q['a'][1],A2);e2=go(sh,q['a'][2],A1);h2=go(e2,q['a'][3],A2)
    low=max(0,k1[1],f1[1]+7,k2[1],f2[1]+7,hd[1]+HR,h1[1] if q['l']>40 else -99)*(1-q['free'])
    c.save(); c.translate(x,y); 
    if rot: c.translate(0,-low*k); c.rotate(rot); c.translate(0,low*k)
    c.scale(k*face,k); c.translate(0,-low)
    ink=d.ink; col=col or ink; w=13
    c.set_line_cap(K.LINE_CAP_ROUND); c.set_line_join(K.LINE_JOIN_ROUND)
    def foot(f,a): 
        d.L([f,(f[0]+26*cos(r(a)),f[1]-26*sin(r(a)))],w,col)
    def limb(a,b,e): d.L([a,b,e],w,col)
    limb(sh,e1,h1); limb(hip,k1,f1); foot(f1,q['g'][1]*.75)
    if 'robe' in acc: d.L([(nk[0]*.6,nk[1]*.6),(-52,52),(52,52)],8,col,True,WH)
    d.L([hip,nk],w,col)
    limb(hip,k2,f2)
    if sock is not None:    # chaussette au pied droit
        u=sock; top=(f2[0]+(k2[0]-f2[0])*(.22+.5*u),f2[1]+(k2[1]-f2[1])*(.22+.5*u))
        a=r(q['g'][3]*.75); toe=(f2[0]+30*cos(a),f2[1]-30*sin(a))
        c.set_line_width(27); c.set_source_rgb(*OR); c.move_to(*top); c.line_to(*f2); c.line_to(*toe); c.stroke()
        n=(math.cos(r(q['g'][3])),-math.sin(r(q['g'][3])))
        d.L([(top[0]-19*n[0],top[1]-19*n[1]),(top[0]+19*n[0],top[1]+19*n[1])],11,mix(OR,(0,0,0),.18))
    else: foot(f2,q['g'][3]*.75)
    d.hand=(x+face*k*h2[0],y+k*(h2[1]-low)); d.head=(x+face*k*hd[0],y+k*(hd[1]-low)); d.hip=(x,y-k*low); d.foot=(x+face*k*f2[0],y+k*(f2[1]-low))
    if 'cape' in acc: d.L([nk,(nk[0]-90,nk[1]+190),(nk[0]-10,nk[1]+175)],8,col,True,d.t3)
    if 'manteau' in acc: d.L([(nk[0]-34,nk[1]+8),(nk[0]+34,nk[1]+8),(52,40),(-52,40)],8,col,True,d.t2); d.L([nk,(0,38)],6,col)
    # tête
    c.save(); c.translate(*hd); c.rotate(r(ha)); 
    d.O(0,0,HR,WH,col,11)
    if 'cheveux' in acc: d.S([(-56,20),(-66,-20),(-40,-66),(10,-74),(52,-40)],16,col); d.S([(-56,-10),(-80,30),(-66,70)],14,col)
    if 'barbe' in acc: d.S([(-44,34),(-20,86),(20,96),(48,34)],8,col,False,WH)
    if 'lunettes' in acc: d.O(2,-4,15,None,col,6); d.O(38,-4,15,None,col,6)
    if 'chapeau' in acc: d.L([(-72,-44),(72,-44)],13,col); d.R(-42,-122,84,78,col,col)
    if 'chapeau2' in acc: d.L([(-60,-128),(60,-128)],11,col); d.R(-30,-184,60,56,d.t3,col)
    if 'bonnet' in acc: d.S([(-58,-24),(-40,-74),(0,-92),(42,-72),(58,-24)],9,col,False,d.t3); d.O(0,-98,13,WH,col,7)
    if 'casquette' in acc: d.S([(-56,-26),(-36,-72),(30,-72),(56,-30)],9,col,False,d.t3); d.L([(50,-30),(104,-24)],12,col)
    ex=look*8
    if eyes=='o' and int(d.t*30+x*.0)%104<4: eyes='-'
    for X in(6,38):
        if eyes=='o': c.arc(X+ex,-5,6.5,0,2*pi); c.set_source_rgb(*col); c.fill()
        elif eyes=='O': d.O(X+ex,-6,12,WH,col,6); c.arc(X+ex+2,-6,4.5,0,2*pi); c.set_source_rgb(*col); c.fill()
        elif eyes=='-': d.L([(X-8,-4),(X+8,-4)],6,col)
        elif eyes=='^': d.L([(X-9,0),(X,-11),(X+9,0)],6,col)
        elif eyes=='x': d.L([(X-8,-12),(X+8,4)],6,col); d.L([(X+8,-12),(X-8,4)],6,col)
        elif eyes=='g': c.arc(X+ex,-1,6.5,0,2*pi); c.set_source_rgb(*col); c.fill(); d.L([(X-11,-18 if X<20 else -10),(X+11,-10 if X<20 else -18)],6,col)
    if mouth: d.O(24,26,9*mouth,col,col,3,11*mouth)
    c.restore(); c.restore()
# ---------- Gus qui grandit : un vrai petit personnage, dont le corps, la coiffure et les habits changent avec l'âge
AGES=[(4,(.78,42,72,38,68)),(6,(.82,48,80,42,67)),(10,(.90,60,93,50,63)),(14,(.97,78,108,62,57)),(18,(1.02,88,121,67,54)),(30,(1.03,90,126,68,55)),(45,(1.02,88,127,67,56)),(65,(.97,82,120,64,57)),(80,(.92,76,114,61,58))]
def taille(age): return [float(np.interp(age,[a for a,_ in AGES],[v[i] for _,v in AGES])) for i in range(5)]
PEAU=(1,.86,.74)
def habits(age):
    for lim,h in ((8,((1,.86,.36),(.42,.60,.86),1)),(12,((.52,.80,.62),(.45,.50,.72),1)),(16,((.60,.55,.82),(.33,.38,.52),0)),(21,((.93,.95,.98),(.34,.44,.66),0)),(28,((.42,.66,.88),(.27,.31,.42),0)),(40,((.36,.62,.60),(.42,.40,.46),0)),(58,((.72,.38,.42),(.36,.38,.46),0)),(200,((.55,.62,.48),(.52,.46,.42),0))):
        if age<lim: return h
def perso(d,x,y,q,age,k=1,face=1,sock=.6,eyes='o',mouth=0,rot=0,look=0,acc=(),pied=1,haut=None,chev=None):
    """même interface que body() ; pied=1 : chaussette au pied droit, 0 : au pied gauche"""
    c=d.c; k0,LG,TR,AR,HR=taille(age); k=k*k0; r=math.radians; go=lambda p,a,l:(p[0]+l*sin(r(a)),p[1]+l*cos(r(a))); shirt,pant,short=habits(age); shirt=haut or shirt
    vieux=age>=62; l=q['l']+(9 if vieux and abs(q['l'])<40 else 0); hip=(0,0); nk=(TR*sin(r(l)),-TR*cos(r(l))); sh=(nk[0]*.84,nk[1]*.84); ha=l*.75+q['h']; hd=(nk[0]+(HR*.86)*sin(r(ha)),nk[1]-(HR*.86)*cos(r(ha)))
    k1=go(hip,q['g'][0],LG); f1=go(k1,q['g'][1],LG); k2=go(hip,q['g'][2],LG); f2=go(k2,q['g'][3],LG); e1=go(sh,q['a'][0],AR); h1=go(e1,q['a'][1],AR); e2=go(sh,q['a'][2],AR); h2=go(e2,q['a'][3],AR)
    low=max(0,k1[1],f1[1]+16,k2[1],f2[1]+16,hd[1]+HR,h1[1]+8 if q['l']>40 else -99)*(1-q['free'])
    c.save(); c.translate(x,y)
    if rot: c.translate(0,-low*k); c.rotate(rot); c.translate(0,low*k)
    c.scale(k*face,k); c.translate(0,-low); c.set_line_cap(1); c.set_line_join(1); O_=11
    def trait(pts,w,col):
        P=[d.n(*p) for p in pts]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    def bras(e,h):
        trait([sh,e,h],24+O_,INK); trait([e,h],20,PEAU); trait([sh,e,(e[0]+(h[0]-e[0])*(.12 if short or age<21 else .62),e[1]+(h[1]-e[1])*(.12 if short or age<21 else .62))],23,shirt); trait([h,h],25,PEAU)
    def jambe(kn,f,a,ch):
        a=r(a*.75); toe=(f[0]+27*cos(a),f[1]-27*sin(a)); trait([hip,kn,f],27+O_,INK); trait([f,toe],23+O_,INK); trait([kn,f,toe],23,PEAU); trait([hip,kn,(kn[0]+(f[0]-kn[0])*(-.25 if short else .78),kn[1]+(f[1]-kn[1])*(-.25 if short else .78))],27,pant); trait([f,toe],23,PEAU if pied!=2 else (.30,.28,.34))
        if ch and pied!=2:
            u=.25+.5*sock; top=(f[0]+(kn[0]-f[0])*u,f[1]+(kn[1]-f[1])*u); trait([top,f,toe],27+O_,INK); trait([top,f,toe],27,OR); n=(top[0]+(f[0]-top[0])*.16,top[1]+(f[1]-top[1])*.16); trait([top,n],31,mix(OR,(0,0,0),.18))
    bras(e1,h1); jambe(k1,f1,q['g'][1],pied==0); 
    if 'cape' in acc: d.L([nk,(nk[0]-90,nk[1]+190),(nk[0]-10,nk[1]+175)],8,None,True,d.t3)
    jambe(k2,f2,q['g'][3],pied==1)
    w=50 if age<8 else (46 if age<16 else (52 if age<40 else 62)); a_,b_=(nk[0]*.80,nk[1]*.80),(nk[0]*.10,nk[1]*.10); trait([a_,b_],w+O_,INK); trait([a_,b_],w,shirt)
    if 14<=age<21: trait([(a_[0]+9,a_[1]+4),(b_[0]+9,b_[1]-2)],4,mix(shirt,INK,.55))
    if age>=21: [trait([(a_[0]+(b_[0]-a_[0])*u+10,a_[1]+(b_[1]-a_[1])*u)]*2,8,mix(shirt,INK,.6)) for u in(.15,.5,.85)]
    if 'manteau' in acc: trait([a_,(b_[0],b_[1]+34)],w+24+O_,INK); trait([a_,(b_[0],b_[1]+34)],w+24,d.t2); trait([a_,(b_[0]+4,b_[1]+44)],6,INK)
    if 'robe' in acc: hb=(b_[0]*.5,LG*.72); d.L([(a_[0]-14,a_[1]+30),(a_[0]+18,a_[1]+30),(hb[0]+50,hb[1]),(hb[0]-50,hb[1])],8,None,True,shirt)
    # tête
    c.save(); c.translate(*hd); c.rotate(r(ha)); H=(.36,.24,.17) if age<48 else ((.62,.60,.58) if age<60 else (.95,.95,.96)); H=chev or H
    if 'cheveux' in acc: d.S([(-HR*.6,-HR*.7),(-HR*1.25,-HR*.1),(-HR*1.2,HR*.9),(-HR*.55,HR*.95),(-HR*.3,0)],8,None,True,H)
    if 16>age>=12: d.S([(-HR*.95,-4),(-HR*1.12,30),(-HR*.8,50),(-HR*.5,20)],8,None,True,H)
    d.O(0,0,HR,PEAU,None,10); d.O(-HR*.5,10,11,PEAU,None,6)
    q_=HR/60; Z=lambda L:[(a*q_,b*q_) for a,b in L]
    if age<8: d.S(Z([(-58,-6),(-64,-44),(-30,-74),(-4,-70),(6,-98),(16,-72),(46,-56),(58,-22),(36,-34),(14,-26),(-10,-38),(-34,-20)]),8,None,True,H)
    elif age<12: d.S(Z([(-60,4),(-66,-40),(-34,-78),(6,-84),(48,-62),(62,-24),(44,-20),(30,-34),(8,-22),(-14,-34),(-34,-10)]),8,None,True,H)
    elif age<16: d.S(Z([(-62,14),(-72,-34),(-40,-82),(10,-86),(56,-58),(64,-14),(50,2),(40,-26),(12,-16),(-18,-26),(-38,2)]),8,None,True,H)
    elif age<48: d.S(Z([(-60,2),(-64,-40),(-36,-74),(0,-78),(30,-92),(58,-60),(58,-34),(30,-42),(-6,-38),(-32,-26),(-40,0)]),8,None,True,H)
    elif 'femme' in acc: d.O(-HR*.75,-HR*.95,24,H); d.S(Z([(-60,10),(-66,-34),(-40,-72),(2,-78),(44,-60),(60,-24),(36,-34),(4,-44),(-26,-34),(-42,4)]),8,None,True,H)
    elif age<62: d.S(Z([(-60,6),(-64,-34),(-40,-66),(-4,-72),(34,-60),(10,-52),(-24,-42),(-38,-16),(-42,6)]),8,None,True,H)
    else: d.S(Z([(-58,16),(-68,-10),(-58,-34),(-44,-22),(-42,6)]),8,None,True,H)
    if 28<=age<34 or 'barbe' in acc and age<60: d.S(Z([(-40,30),(-24,58),(14,64),(46,42),(52,22),(28,34),(0,34)]),7,None,True,H)
    if age>=60 and 'femme' not in acc: d.S(Z([(-44,26),(-34,66),(8,84),(48,56),(54,24),(30,32),(0,36)]),8,None,True,H); d.S(Z([(12,27),(22,21),(30,26),(38,21),(48,27)]),10,H)
    if age>=58 or 'lunettes' in acc: d.O(4*q_,-6,17,None,None,6); d.O(42*q_,-6,17,None,None,6); d.L([(21*q_,-6),(25*q_,-6)],6)
    if 'chapeau' in acc: d.L([(-72,-50),(72,-50)],13); d.R(-42,-128,84,78,INK,INK)
    if 'chapeau2' in acc: d.L([(-60,-134),(60,-134)],11); d.R(-30,-190,60,56,d.t3)
    if 'casquette' in acc: d.S(Z([(-60,-20),(-46,-66),(0,-84),(46,-66),(60,-26)]),9,None,True,d.t3); d.L([(50,-30),(108,-22)],13)
    if 'bonnet' in acc: d.S(Z([(-62,-20),(-50,-70),(0,-96),(50,-70),(62,-20)]),9,None,True,(.62,.42,.62)); d.O(0,-104,15,WH,None,7)
    ex=look*8+3; col=INK
    if eyes=='o' and int(d.t*30)%104<4: eyes='-'
    for X in(6*q_,42*q_):
        if eyes=='o': c.arc(X+ex,-5,7.5,0,2*pi); c.set_source_rgb(*col); c.fill()
        elif eyes=='O': d.O(X+ex,-6,14,WH,col,6); c.arc(X+ex+2,-6,5,0,2*pi); c.set_source_rgb(*col); c.fill()
        elif eyes=='-': d.L([(X-7,-3),(X+9,-3)],6)
        elif eyes=='^': d.L([(X-8,1),(X+1,-10),(X+10,1)],6)
        elif eyes=='x': d.L([(X-7,-12),(X+8,3)],6); d.L([(X+8,-12),(X-7,3)],6)
        elif eyes=='g': c.arc(X+ex,0,7.5,0,2*pi); c.set_source_rgb(*col); c.fill(); d.L([(X-10,-20 if X<20 else -11),(X+12,-11 if X<20 else -20)],7)
    if age<60:
        m=(28*q_,27*q_)
        if eyes=='O': d.O(m[0],m[1]+2,7,(.55,.2,.2),col,5,9)
        elif eyes=='^': d.S([(m[0]-14,m[1]-5),(m[0],m[1]+7),(m[0]+15,m[1]-7)],6)
        elif eyes in('g','x'): d.S([(m[0]-12,m[1]+5),(m[0],m[1]-3),(m[0]+12,m[1]+5)],6)
        else: d.L([(m[0]-8,m[1]),(m[0]+8,m[1]-1)],6)
        if age<12: c.set_source_rgba(1,.45,.4,.35); c.arc(-2*q_,18*q_,9,0,7); c.fill(); c.arc(50*q_,16*q_,7,0,7); c.fill()
    c.restore(); bras(e2,h2)
    if vieux and 'canne' in acc: d.L([h2,(h2[0]+8,-low*0+max(f1[1],f2[1])+12)],10)
    c.restore(); T_=lambda p:(x+face*k*p[0],y+k*(p[1]-low)); d.hand,d.head,d.hip,d.foot=T_(h2),T_(hd),T_(hip),T_(f2)
def etiquette(d,age,t):
    """« Gus, 6 ans » au début de la vidéo"""
    if t<2.6: 
        z=ez(t/.25)*(1-ez((t-2.35)/.25)); d.at(CX,560,lambda d:(d.R(-190,-62,380,92,WH),d.T(f"Gus, {age} ans",0,4,64)),max(.01,z))
AUTRES={'chapeau':(52,(.45,.44,.60),None),'cheveux':(26,(.86,.52,.62),(.55,.30,.18)),'casquette':(19,(.45,.68,.55),(.80,.62,.32)),'bonnet':(33,(.50,.60,.78),(.20,.17,.18)),'lunettes':(27,(.88,.74,.44),(.16,.14,.17)),'barbe':(41,(.55,.50,.44),(.50,.28,.16)),'manteau':(38,(.5,.5,.6),None)}
def P(d,x,y,name='stand',ph=None,**q):
    po=pose(name,(d.t*RATE.get(name,2)) if ph is None else ph); a=q.get('acc') or ()
    if getattr(d.E,'age',None) and q.get('col') is None:
        cle=next((z for z in('chapeau','barbe','casquette','bonnet','lunettes','cheveux','manteau') if z in a),'lunettes'); ag,ha,ch=AUTRES[cle]; so=q.pop('sock',None); q.pop('eyes',None) if False else None
        ko=q.pop('k',1); 
        if ko<.75 and cle=='bonnet' and d.E.n==21: ag=9; ko=1; ha=(.95,.75,.40); q['acc']=()
        if d.E.n==16 and d.t<d.E.T(11): ag=9; ko=1
        perso(d,x,y,po,ag,k=ko,pied=1 if so is not None else 2,sock=so or .6,haut=ha,chev=ch,**{z:w for z,w in q.items() if z in('face','eyes','mouth','rot','look','acc')})
    else: body(d,x,y,po,**q)
# ---------- objets (0,0 = pied de l'objet)
def cloud(d,fill=None): d.S([(-110,20),(-120,-20),(-70,-46),(-30,-80),(30,-74),(66,-40),(116,-24),(112,20)],None,None,True,fill or WH)
def imm(d,i=0,h=None,sockw=None):
    h=h or 380+int(rnd(i,3)*5)*90; w=230; d.R(-w/2,-h,w,h,WH if i%2 else d.t2)
    n=0
    for yy in range(-h+45,-90,90):
        for xx in(-75,-18,39):
            d.R(xx,yy,38,46,d.t3 if rnd(i*50+n,4)>.6 else None,None,5); n+=1
    d.R(-22,-62,44,62,d.t3,None,5)
    if i%3==0: d.L([(-40,-h),(-40,-h-60)],5); d.L([(-62,-h-50),(-18,-h-50)],5)
def arbre(d,i=0,h=190): d.L([(-12,0),(-9,-h),(9,-h),(12,0)],None,None,False,WH); d.S([(-95,-h+10),(-110,-h-70),(-60,-h-150),(10,-h-175),(80,-h-130),(108,-h-60),(80,-h+15)],None,None,True,d.t2)
def sapin(d,i=0): d.L([(0,0),(0,-60)],12); [d.L([(-90+22*j,-50-75*j),(0,-170-75*j),(90-22*j,-50-75*j)],None,None,True,d.t2) for j in range(3)]
def mont(d,i=0,h=520): d.L([(-420,0),(-60,-h),(40,-h+90),(110,-h+30),(430,0)],None,None,True,mix(d.bg,d.t2,.6)); d.L([(-135,-h+110),(-85,-h+150),(-50,-h+105),(0,-h+160),(38,-h+95)],5)
def maison(d,i=0): d.R(-110,-170,220,170,WH); d.L([(-140,-165),(0,-290),(140,-165)],None,None,True,d.t3); d.R(-30,-95,60,95,d.t2); d.R(50,-130,40,40,None,None,5)
def rocher(d,i=0,s=1): d.L([(-90*s,0),(-100*s,-60*s),(-40*s,-120*s),(40*s,-110*s),(95*s,-50*s),(85*s,0)],None,None,True,d.t2); d.L([(-30*s,-80*s),(0,-50*s),(-10*s,-20*s)],5)
def caillou(d,i=0): d.L([(-24,0),(-28,-20),(-6,-36),(22,-26),(28,0)],None,None,True,d.t3)
def fleur(d,i=0): d.L([(0,0),(4,-60)],6); [d.O(4+15*cos(a),-72+15*sin(a),11,WH,None,5) for a in(0,1.26,2.5,3.77,5)]; d.O(4,-72,8,d.t3,None,5)
def herbe(d,i=0): d.L([(-24,-34),(-8,0),(0,-50),(8,0),(26,-30)],6)
def chauss(d,up=1): 
    c=d.c; c.set_line_cap(1); c.set_line_join(1); c.move_to(0,-52); c.line_to(0,-10); c.line_to(26,0); c.set_line_width(26); c.set_source_rgb(*OR); c.stroke(); d.L([(-17,-56),(17,-56)],9,mix(OR,(0,0,0),.18))
def chien(d,i=0):
    s=sin(d.t*16)*14; [d.L([(x,-46),(x+o,0)],9) for x,o in((-48,s),(-34,-s),(34,s),(48,-s))]
    d.S([(-62,-48),(-60,-84),(0,-90),(50,-86),(56,-48)],None,None,True,WH); d.L([(-60,-78),(-88,-112-s*.6)],9); d.O(76,-104,28,WH); d.L([(60,-124),(48,-96)],12); d.O(84,-108,3,INK); d.O(104,-100,6,INK)
def requin(d,i=0): d.S([(-150,0),(-60,-55),(60,-50),(140,0),(60,38),(-60,34)],None,None,True,d.t3); d.L([(-30,-50),(10,-120),(40,-50)],None,None,False,d.t3); d.L([(-145,0),(-200,-50),(-190,45)],None,None,True,d.t3); d.O(88,-14,6,INK); d.L([(70,16),(84,8),(96,18),(110,8),(122,12)],5)
def poisson(d,i=0): d.S([(-34,0),(0,-20),(36,0),(0,20)],6,None,True,WH); d.L([(-32,0),(-56,-18),(-56,18)],6,None,True,WH); d.O(18,-4,3,INK)
def coffre(d,i=0,o=0): d.R(-80,-80,160,80,WH); d.S([(-80,-80),(-76,-122),(0,-138),(76,-122),(80,-80)],None,None,False,d.t3); d.R(-14,-94,28,34,(1,.85,.4)); d.L([(-80,-80),(80,-80)])
def bateau(d,i=0,sail=True): 
    d.L([(-130,-60),(130,-60),(90,0),(-90,0)],None,None,True,WH)
    if sail: d.L([(0,-60),(0,-300)],9); d.L([(12,-285),(12,-90),(115,-90)],None,None,True,d.t2)
def velo(d,i=0): [d.O(x,-45,45) for x in(-75,75)]; d.L([(-75,-45),(-20,-110),(50,-110),(0,-45),(-75,-45)]); d.L([(75,-45),(45,-135),(75,-145)]); d.L([(0,-45),(-26,-125)])
def os_(d,i=0): d.L([(-40,0),(40,0)],16); d.L([(-38,0),(38,0)],7,WH); [d.O(x,y,12,WH,None,6) for x in(-46,46) for y in(-9,9)]
def panneau(d,txt="",s=52,w=None,bas=170): 
    w=w or 40+len(txt)*s*.46; d.L([(0,0),(0,-bas)],12); d.R(-w/2,-bas-90,w,92,WH); d.T(txt,0,-bas-28,s)
def fleche(d,txt,dr=1,bas=170): d.L([(0,0),(0,-bas-90)],12); d.L([(-110,-bas-90),(110,-bas-90),(155,-bas-45),(110,-bas),(-110,-bas)] if dr>0 else [(110,-bas-90),(-110,-bas-90),(-155,-bas-45),(-110,-bas),(110,-bas)],None,None,True,WH); d.T(txt,0,-bas-27,54)
def vache(d,i=0): [d.L([(x,-60),(x,0)],10) for x in(-70,-45,50,72)]; d.S([(-92,-70),(-88,-150),(0,-160),(84,-150),(90,-70),(0,-54)],None,None,True,WH); d.O(-30,-118,24,d.t3,0); d.O(38,-96,20,d.t3,0); d.S([(80,-150),(130,-180),(165,-140),(140,-110),(95,-120)],None,None,True,WH); d.O(126,-150,4,INK); d.L([(100,-176),(92,-200)],7); d.L([(124,-182),(132,-206)],7); d.L([(-90,-140),(-118,-90)],7)
def chaise(d,i=0): d.L([(-35,0),(-35,-150)]); d.L([(-35,-70),(35,-70),(35,0)]); d.L([(-35,-115),(-35,-150)])
def bus(d,i=0): 
    d.S([(-330,-60),(-330,-270),(-300,-290),(300,-290),(332,-260),(332,-60)],None,None,True,d.t2); [d.R(x,-250,88,90,WH) for x in(-300,-195,-90,15)]; d.R(140,-250,80,190,WH); d.R(250,-250,70,100,WH); [(d.O(x,-45,45,d.t3),d.O(x,-45,14,WH)) for x in(-200,190)]
def voiture(d,i=0,fill=None): d.S([(-230,-50),(-225,-115),(-130,-125),(-70,-190),(60,-190),(120,-125),(220,-110),(235,-50)],None,None,True,fill or WH); d.L([(-115,-125),(-62,-172),(0,-172),(0,-125)],6,None,True,d.t2); d.L([(16,-125),(16,-172),(56,-172),(100,-125)],6,None,True,d.t2); [(d.O(x,-45,42,d.t3),d.O(x,-45,13,WH)) for x in(-135,140)]
def porte(d,txt="",o=0): d.R(-120,-440,240,440,WH); d.R(-95,-410,190,410,d.t2); d.O(66,-200,10,d.t3); d.T(txt,0,-300,52)
def carton(d,i=0,txt=""): d.R(-60,-90,120,90,WH); d.L([(-60,-62),(60,-62)],5); d.L([(0,-90),(0,-62)],5); txt and d.T(txt,0,-18,36)
def lampad(d,i=0): d.L([(0,0),(0,-380),(60,-410)],10); d.L([(40,-420),(95,-412),(84,-380),(46,-386)],None,None,True,WH)
def vagues(d,y,par=1,fill=None,amp=22,sp=.9,bas=True):
    o=d.cam*par; pts=[(x,y+amp*sin((x+o)*.012+d.t*sp*2)+amp*.5*sin((x+o)*.027-d.t*2)) for x in range(-40-int(d.m//40)*40,W+80+int(d.m),40)]
    if bas: d.L(pts+[(W+80+d.m,H+60+d.m),(-60-d.m,H+60+d.m)],None,0,True,fill or d.t2)
    d.S(pts,8)
def soleil(d,r=70): d.O(0,0,r,WH); [d.L([((r+22)*cos(a),(r+22)*sin(a)),((r+55)*cos(a),(r+55)*sin(a))],7) for a in [i*pi/5+d.t*.3 for i in range(10)]]
def lune(d,r=70): d.L([(r*cos(a),r*sin(a)) for a in [math.radians(60+20*i) for i in range(13)]]+[(r*.55+r*.78*cos(a),r*.78*sin(a)) for a in [math.radians(285-19*i) for i in range(1,11)]],None,None,True,WH)
def oiseau(d,i=0): s=sin(d.t*12+i)*16; d.L([(-34,-s),(0,0),(34,-s)],6)
def pigeon(d,i=0): b=6*max(0,sin(d.t*8)); [d.L([(x,-20),(x,0)],5) for x in(-6,10)]; d.S([(-60,-44),(-20,-70),(30,-62),(34,-30),(0,-16),(-34,-26)],6,None,True,d.t3); d.O(38+b,-82,18,d.t3,None,6); d.L([(54+b,-84),(68+b,-78),(54+b,-74)],5); d.O(42+b,-86,3,INK)
def chevre(d,i=0): [d.L([(x,-56),(x,0)],8) for x in(-44,-28,30,46)]; d.S([(-60,-60),(-56,-106),(50,-108),(58,-60)],None,None,True,WH); d.S([(46,-104),(70,-160),(110,-150),(104,-124),(70,-100)],None,None,True,WH); d.S([(70,-158),(56,-196),(34,-200)],7); d.O(88,-142,3,INK); d.L([(98,-122),(94,-98)],6)
def canard(d,i=0): d.S([(-62,-34),(-30,-28),(8,-60),(6,-96),(34,-112),(56,-92),(48,-66),(56,-30),(20,-6),(-34,-8)],None,None,True,WH); d.L([(54,-96),(84,-88),(54,-80)],6,None,True,d.t3); d.O(36,-96,3,INK); d.L([(28,-108),(44,-102)],5); d.L([(-6,-8),(-6,0)],6);d.L([(16,-8),(16,0)],6)
def baleine(d,i=0): d.S([(-330,-40),(-250,-170),(-40,-230),(180,-190),(290,-90),(300,0),(-260,0)],None,None,True,d.t3); d.S([(-320,-40),(-400,-110),(-440,-200),(-380,-180),(-350,-230),(-310,-120)],None,None,True,d.t3); d.O(200,-84,8,INK); d.S([(300,-46),(220,-30),(150,-50)],6); s=sin(d.t*6)*12; d.S([(60,-225),(54,-300),(10,-330+s)],7); d.S([(60,-225),(66,-300),(110,-330-s)],7)
def singe(d,i=0): d.O(0,60,36,d.t3); d.O(0,6,34,d.t3); d.O(-34,0,12,WH,None,6); d.O(34,0,12,WH,None,6); d.O(0,14,20,WH,None,5); d.O(-8,6,3,INK); d.O(8,6,3,INK); d.L([(-20,40),(-24,-60)],9); d.L([(20,40),(24,-60)],9); d.S([(10,92),(40,130),(20,170),(50,190)],8)
def girafe(d,i=0): [d.L([(x,-190),(x,0)],10) for x in(-60,-40,40,60)]; d.L([(-75,-270),(40,-290),(110,-620),(160,-620),(90,-250),(75,-185),(-70,-185)],None,None,True,WH); d.S([(105,-600),(110,-670),(160,-680),(220,-640),(160,-610)],None,None,True,WH); [d.O(x,y,13,d.t3,0) for x,y in((-30,-235),(20,-225),(66,-300),(90,-380),(112,-460),(128,-540))]; d.O(160,-652,4,INK); d.L([(122,-676),(116,-710)],7); d.L([(144,-682),(148,-714)],7)
def phare(d,i=0,on=0):
    if on: d.c.set_source_rgba(1,.93,.55,.55*on); d.c.move_to(0,-620); d.c.line_to(-1300,-800+120*sin(d.t)); d.c.line_to(-1300,-400+120*sin(d.t)); d.c.fill()
    d.L([(-80,0),(-50,-560),(50,-560),(80,0)],None,None,True,WH); [d.L([(-80+7*j,-80*j),(80-7*j,-80*j),(75-7*j,-80*j-52),(-75+7*j,-80*j-52)],0,0,True,d.t3) for j in(1,3,5)]; d.R(-42,-650,84,90,(1,.93,.55) if on else WH); d.L([(-60,-650),(0,-710),(60,-650)],None,None,True,d.t3)
def parapluie(d,k=1): d.L([(0,0),(0,-190)],8); d.S([(-190*k,-150),(-150*k,-240),(0,-300),(150*k,-240),(190*k,-150)],None,None,False,WH); d.S([(-190*k,-150),(-126*k,-178),(-63*k,-150),(0,-178),(63*k,-150),(126*k,-178),(190*k,-150)],6)
def engr(d,r=150,n=12,fill=None):
    p=[]
    for i in range(n): 
        a=2*pi*i/n; w=pi/n
        p+=[((r+(28 if j in(1,2) else 0))*cos(a+w*o),(r+(28 if j in(1,2) else 0))*sin(a+w*o)) for j,o in enumerate((-.6,-.4,.4,.6))]
    d.L(p,None,None,True,fill or WH); d.O(0,0,r*.25,d.bg); [d.O(r*.62*cos(a),r*.62*sin(a),r*.13,d.bg,None,5) for a in(0,1.57,3.14,4.71)]
def puits(d,i=0): d.R(-90,-100,180,100,WH); d.L([(-90,-66),(90,-66)],5); d.L([(-90,-33),(90,-33)],5); d.L([(-80,-100),(-80,-270)],10); d.L([(80,-100),(80,-270)],10); d.L([(-120,-262),(0,-340),(120,-262)],None,None,True,d.t3); d.L([(0,-262),(0,-120)],5)
def seau(d,k=1,eau=1): d.L([(-34*k,0),(-44*k,-66*k),(44*k,-66*k),(34*k,0)],None,None,True,WH); d.S([(-44*k,-66*k),(0,-120*k),(44*k,-66*k)],5)
def bneige(d,nez=True): d.O(0,-85,88,WH); d.O(0,-225,64,WH); [d.O(x,-238,5,INK) for x in(-18,18)]; [d.O(0,y,5,INK) for y in(-110,-80)]; d.L([(-80,-110),(-150,-170)],8); d.L([(80,-110),(150,-180)],8)
def tel(d): d.R(-22,-80,44,80,WH); d.R(-15,-70,30,52,d.t2,None,4)
def bulle(d,txt,s=64,dr=1): 
    d.c.select_font_face("Comic Relief",0,0); d.c.set_font_size(s); w=d.c.text_extents(txt)[4]/2+44
    d.S([(-w,-20),(-w-14,-90),(-w+30,-138),(0,-146),(w-30,-138),(w+14,-90),(w,-20),(0,-8)],None,None,True,WH); d.L([(-24*dr,-12),(-44*dr,42),(14*dr,-9)],None,None,False,WH); d.T(txt,0,-54,s)
def crepe(d): d.S([(-50,-12),(0,-34),(52,-14),(0,2)],7,None,True,(1,.88,.6))
def stand(d,txt): d.R(-150,-130,300,130,WH); d.L([(-140,-130),(-140,-330)],10); d.L([(140,-130),(140,-330)],10); d.L([(-175,-320),(-140,-400),(140,-400),(175,-320)],None,None,True,d.t3); d.T(txt,0,-50,60)
def epouv(d,i=0): d.L([(0,0),(0,-230)],12); d.L([(-110,-180),(110,-180)],12); d.O(0,-265,38,WH); d.L([(-60,-292),(60,-292)],10); d.L([(-32,-292),(0,-350),(32,-292)],None,None,False,d.t3)
def montgf(d,i=0): d.S([(-30,-50),(-120,-190),(-90,-310),(0,-350),(90,-310),(120,-190),(30,-50)],None,None,True,WH); d.R(-28,-30,56,42,d.t3); d.L([(-28,-50),(-24,-30)],4); d.L([(28,-50),(24,-30)],4)
# ---------- épisode
class Ep:
    tint=hexc("F6EFE0")
    def __init__(s,n,e):
        s.n,s.titre,s.ph,s.fin=n,e['titre'],e['phrases'],e['fin']; s.dur=round(s.fin+4.6,2); s.age=e.get('age'); s.mots=e.get('mots'); s.style=e.get('style','malin'); s.lecon=e.get('n_lecon') or max(2,len(s.ph)-2); s.mood=[]; s.eyes=[]; s.fx=[]; s.J=[]; s.hint=True; s.front=lambda d:None; s.back=lambda d:None; s.zoom=lambda t:1
    def T(s,i,fr=0): 
        if i>len(s.ph): return s.fin+fr
        a,b=s.ph[i-1][1:]; return a+fr*(b-a)
    def build(s,G,J=(),Y0=0):
        """G: (t,pose[,vx[,vy[,face]]])  J: (t,hauteur[,durée])"""
        s.G=[(g+(None,)*5)[:5] for g in G]; s.J=[(j+(.7,))[:3] for j in J]; N=int((s.dur+3)*FPS)+2; s.cx=np.zeros(N); s.ay=np.zeros(N); s.pha=np.zeros(N); v=u=r=None
        for f in range(1,N):
            g=s.key(f/FPS); V=g[2] if g[2] is not None else SPD.get(g[1],0); U=g[3] or 0
            v=V if v is None else v+(V-v)*.22; u=U if u is None else u+(U-u)*.22
            s.cx[f]=s.cx[f-1]+v/FPS; s.ay[f]=s.ay[f-1]+u/FPS; s.pha[f]=s.pha[f-1]+RATE.get(g[1],2)/FPS*(1 if v>=0 or g[4]==-1 else -1)
        for t,h,dd in s.J: s.fx+= [(t,'boing')]
    def key(s,t):
        g=s.G[0]
        for k in s.G:
            if k[0]<=t: g=k
        return g
    def _i(s,a,t): return float(np.interp(max(0,t)*FPS,np.arange(len(a)),a))
    def X(s,t): return s._i(s.cx,t)
    def Y(s,t): return s._i(s.ay,t)
    def val(s,tr,t,df):
        v=df
        for a,b in tr:
            if a<=t: v=b
        return v
    def gus(s,d,x=CX,y=GY,**q):
        t=d.t; g=s.key(t); i=s.G.index(g); p=s._i(s.pha,t); po=pose(g[1],p)
        if i and t-g[0]<.24: po=lerp(pose(s.G[i-1][1],p),po,ez((t-g[0])/.24))
        dy=0
        for a,h,dd in s.J:
            k=(t-a)/dd
            if 0<k<1: dy=4*h*k*(1-k); m=min(1,min(k,1-k)*6); po=lerp(po,pose('jump',p),m) if g[1]!='swim' else po
        md=s.val(s.mood,t,.6); a=[m for m in s.mood if m[0]<=t]
        if len(a)>1: md=a[-2][1]+(a[-1][1]-a[-2][1])*ez((t-a[-1][0])/.4)
        elif a: md=.6+(a[-1][1]-.6)*ez((t-a[-1][0])/.4)
        o=dict(sock=md,eyes=s.val(s.eyes,t,'o'),face=g[4] or 1); o.update(q); age=o.pop('age',None) or s.age; (perso(d,x,y-dy,po,age,**{w:z for w,z in o.items() if w not in('bare','col')}) if age else body(d,x,y-dy,po,**o))
FT="Poppins"
def mots(E):
    out=[]
    if getattr(E,'mots',None):      # calage mot à mot de la nouvelle voix
        for L in E.mots:
            ch=[]
            for x,a,b in L:
                if ch and (len(ch)>=4 or sum(len(z[0])+1 for z in ch)+len(x)>21): out.append(ch); ch=[]
                ch.append((x,a,b))
            if ch: out.append(ch)
        return out
    for tx,a,b in E.ph:
        w=[]
        for m in tx.split():
            if m in '!?;:»' or m in('!»,','»,','».','».'): w[-1]+="\u00a0"+m if m[0]!='.' else m
            elif w and w[-1]=='«': w[-1]="«\u00a0"+m
            else: w.append(m)
        tot=sum(len(x)+2.5 for x in w); t=a; ch=[]
        for x in w:
            u=(len(x)+2.5)/tot*(b-a)
            if ch and (len(ch)>=4 or sum(len(z[0])+1 for z in ch)+len(x)>21): out.append(ch); ch=[]
            ch.append((x,t,t+u)); t+=u
        out.append(ch)
    return out
def sous(d,M,E):
    c,t=d.c,d.t; cur=None
    for ch in M:
        if ch[0][1]-.04<=t: cur=ch
    if cur is None or t>cur[-1][2]+.35: return
    c.select_font_face(FT,0,1); size=74; c.set_font_size(size); sp=22
    ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+sp*(len(ws)-1)
    if tot>960: size=int(size*960/tot); c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+sp*(len(ws)-1)
    x=CX-tot/2; y=330; c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws):
        if t>=a-.04:
            on=t<b; c.save(); k=1+.12*max(0,1-(t-a+.04)/.12); c.translate(x+l/2,y); c.scale(k,k); c.move_to(-l/2,0); c.text_path(w)
            c.set_source_rgb(*mix(d.bg,WH,.55)); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*(INK if on else (.47,.47,.5))); c.fill(); c.restore()
        x+=l+sp
def frame(E,M,t,surf,f):
    c=K.Context(surf); c.set_source_rgb(*E.tint); c.paint(); c.set_line_cap(1); c.set_line_join(1)
    d=D(c,E,t,f); c.save(); c.translate(CX,GY); c.scale(d.z,d.z); c.translate(-CX,-GY); E.back(d)
    if not getattr(E,'nogus',None) or not E.nogus(t): E.gus(d,**(E.gq(d) if hasattr(E,'gq') else {}))
    E.front(d); c.restore(); E.age and etiquette(d,E.age,t); sous(d,M,E)
    if E.hint and t>E.fin+1.1:
        k=ez((t-E.fin-1.1)/.3); c.push_group(); c.select_font_face(FT,0,1); c.set_font_size(50)
        for i,s in enumerate(("Tu as trouvé","l'autre chaussette ?")):
            l=c.text_extents(s)[4]; c.move_to(CX-l/2,300+i*66); c.text_path(s); c.set_source_rgb(*mix(d.bg,WH,.6)); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*mix(OR,(0,0,0),.12)); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(k)
# ---------- son
SR=48000
def pluck(f,dur,sr=SR,b=.5):
    n=int(sr/f); from numpy.random import default_rng
    buf=default_rng(n).uniform(-1,1,n); 
    for _ in range(3): buf=(buf+np.roll(buf,1))/2
    N=int(dur*sr); per=[]; x=buf
    for _ in range(N//n+1): per.append(x); x=(.5*x+.5*np.roll(x,1))*.996
    o=np.concatenate(per)[:N]; return o*np.minimum(1,np.arange(N)/60)*np.linspace(1,0,N)**.7
def fxs(k):
    t=np.arange(int(.45*SR))/SR
    if k=='boing': return .16*np.sin(2*pi*(260*t+330*t*t))*np.exp(-t*7)
    if k=='boum': r=np.random.default_rng(1).normal(0,1,len(t)); return .5*np.sin(2*pi*(95*t-60*t*t))*np.exp(-t*13)+.05*r*np.exp(-t*30)
    if k=='pop': t=t[:4000]; return .28*np.sin(2*pi*(500*t+3500*t*t))*np.exp(-t*45)
    if k=='ding': return .13*(np.sin(2*pi*1175*t)+.6*np.sin(2*pi*1760*t))*np.exp(-t*7)
    if k=='plouf': r=np.convolve(np.random.default_rng(2).normal(0,1,len(t)),np.ones(24)/24,'same'); return .9*r*np.exp(-t*8)*np.minimum(1,t*40)
    if k=='vent': t=np.arange(int(2.2*SR))/SR; r=np.convolve(np.random.default_rng(3).normal(0,1,len(t)),np.ones(70)/70,'same'); return .5*r*np.sin(pi*t/2.2)**2
PRG=[[(0,'M'),(9,'m'),(5,'M'),(7,'M')],[(0,'M'),(7,'M'),(9,'m'),(5,'M')],[(9,'m'),(5,'M'),(0,'M'),(7,'M')],[(0,'M'),(4,'m'),(5,'M'),(7,'M')]]
def son(E,out):
    v,sr=sf.read(f"voix/{E.n:02d}.wav"); N=int(E.dur*SR); x=np.zeros(N); 
    vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]
    if E.mots:
        import musique; mu=musique.jouer(E.ph,E.fin,E.dur,E.style,E.lecon,E.n,f"/tmp/mu{E.n}.wav")[:N]; mu=mu/np.abs(mu).max()*.42; env=np.ones(N)*1.0
        for _,a_,b_ in E.ph: env[int(max(0,a_-.1)*SR):int((b_+.1)*SR)]=.42
        env=np.convolve(env[::480],np.ones(25)/25,'same'); env=np.interp(np.arange(N),np.arange(len(env))*480,env); x[:len(mu)]+=mu*env[:len(mu)]
    x[:len(vv)]+=vv*.95
    for t,k in E.fx:
        a=int(t*SR); 
        if 0<=a<N: w=fxs(k)[:N-a]; x[a:a+len(w)]+=w*.8
    sf.write(out,np.tanh(x*1.02).astype('f4')*.97,SR)
def ep(n):
    import scenes; E=Ep(n,json.load(open("eps.json"))[str(n)]); getattr(scenes,f"e{n}")(E); return E
def image(E,t,k=.35):
    s=K.ImageSurface(K.FORMAT_RGB24,W,H); frame(E,mots(E),t,s,int(t*30)); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
    import cv2; return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def planche(ns,cols=9,k=.2):
    import cv2; rows=[]
    for n in ns:
        E=ep(n); ts=[E.dur*(i+.5)/cols for i in range(cols)]; rows.append(np.hstack([image(E,t,k) for t in ts]))
    cv2.imwrite("planche.png",np.vstack(rows))
ENC=["-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709","-threads","1","-c:a","aac","-b:a","160k","-af","loudnorm=I=-15:TP=-1.5","-ar","48000","-movflags","+faststart"]
def rendre(n):
    E=ep(n); M=mots(E); tmp=f"out/tmp{n:02d}.mp4"; son(E,f"out/{n:02d}.wav"); s=K.ImageSurface(K.FORMAT_RGB24,W,H)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"out/{n:02d}.wav",*ENC,"-shortest",tmp],stdin=subprocess.PIPE)
    for f in range(int(E.dur*FPS)): frame(E,M,f/FPS,s,f); p.stdin.write(s.get_data())
    p.stdin.close(); assert p.wait()==0; import re,unicodedata
    t=unicodedata.normalize('NFD',E.titre).encode('ascii','ignore').decode().replace("'"," "); os.replace(tmp,f"out/Gus {n:02d} - {re.sub(r'[^A-Za-z0-9 ]',' ',t)}.mp4"); os.remove(f"out/{n:02d}.wav"); print(n,round(E.dur,1),flush=True)
if __name__=="__main__":
    a=sys.argv
    if a[1]=="p": planche([int(x) for x in a[2].split(",")],int(a[3]) if len(a)>3 else 9,float(a[4]) if len(a)>4 else .2)
    else:
        for x in a[1].split(","): rendre(int(x))
