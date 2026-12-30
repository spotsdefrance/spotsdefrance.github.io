import math,random,numpy as np,cairocffi as K
W,H,FPS=1080,1920,30; sin,cos,pi=math.sin,math.cos,math.pi
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def rn(i,k=0): return random.Random(i*7919+k*104729+3).random()
OR=hx("FF6B1C"); OCRE=hx("F6B352"); NUIT=hx("141A38")
def src(c,col,a=None): c.set_source_rgba(*col,a if a is not None else 1)
def rr(c,x,y,w,h,r): r=min(r,w/2,h/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def box(c,x,y,w,h,col,r=0,a=1): rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); src(c,col,a); c.fill()
def el(c,x,y,rx,ry,col,a=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.arc(0,0,1,0,2*pi); c.restore(); src(c,col,a); c.fill()
def ln(c,pts,w,col,a=1): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_width(w); src(c,col,a); c.stroke()
def sm(c,P,close=True):
    n=len(P); c.move_to(*P[0]); g=(lambda j:P[j%n]) if close else (lambda j:P[max(0,min(n-1,j))])
    for i in range(n if close else n-1): a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
def sh(c,P,col,a=1): sm(c,P); src(c,col,a); c.fill()
def cu(c,P,w,col,a=1): sm(c,P,False); c.set_line_width(w); src(c,col,a); c.stroke()
def gv(c,y0,y1,stops,x=-600,w=2300):
    g=K.LinearGradient(0,y0,0,y1); [g.add_color_stop_rgb(p,*q) for p,q in stops]; c.set_source(g); c.rectangle(x,y0,w,y1-y0); c.fill()
def glow(c,x,y,r,col,a):
    if a<=0: return
    g=K.RadialGradient(x,y,0,x,y,r); [g.add_color_stop_rgba(p,*[v*a*q for v in col],1) for p,q in((0,1),(.25,.55),(.55,.18),(1,0))]; c.save(); c.set_operator(K.OPERATOR_ADD); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill(); c.restore()
def teinte(c,col): c.save(); c.identity_matrix(); c.set_operator(K.OPERATOR_MULTIPLY); c.set_source_rgb(*col); c.paint(); c.restore()
def neige(c,t,n=70,v=150,r=(3,9),a=.9,s=0,x0=-100,x1=1180,y0=-60,y1=1980):
    for i in range(n):
        z=rn(i,s+1); R=r[0]+(r[1]-r[0])*z; w=x1-x0; h=y1-y0; x=x0+(rn(i,s+2)*w+t*v*.18+26*sin(t*1.1+i))%w; y=y0+(rn(i,s+3)*h+t*v*(.55+.7*z))%h; el(c,x,y,R,R,(1,1,1),a*(.45+.55*z))
def txt(c,s,x,y,size,col,font="Poppins",bold=1,a=1): c.select_font_face(font,0,bold); c.set_font_size(size); e=c.text_extents(s); c.move_to(x-e[4]/2,y); src(c,col,a); c.show_text(s); c.new_path()
# ---------- personnages (pieds en 0,0 ; environ 560 de haut)
PEAU=hx("F2BE97"); OMB=hx("D9966F")
GUS=dict(haut=hx("B5503C"),bas=hx("3D4663"),peau=PEAU,chev=hx("6B4A38"),tab=hx("F6EBD8"),chau=hx("3A2A26"),toque=1,moust=1,sock=1)
DAME=dict(haut=hx("B874A0"),bas=hx("B874A0"),peau=hx("F0C3A4"),chev=hx("ECECF2"),chau=hx("E9A6B8"),lun=1,chignon=1,robe=1)
def ik(a,b,L1,L2,s):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,min(math.hypot(dx,dy),L1+L2-1)); an=math.atan2(dy,dx); q=math.acos(cl((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1)); e=(a[0]+L1*cos(an+s*q),a[1]+L1*sin(an+s*q)); return e,(a[0]+d*cos(an),a[1]+d*sin(an))
def fig(c,x,y,k,p,hl=(-95,-150),hr=(95,-150),lean=0,tilt=0,eyes='o',brow=0,mouth='m',look=(0,0),t=0,pas=None,assis=0,av='lr',flip=1,obj=None):
    c.save(); c.translate(x,y); c.scale(k*flip,k); c.set_line_cap(1); c.set_line_join(1); so=2.5*sin(t*2.2); dy=70*assis
    # jambes
    for s in(-1,1):
        f=0; up=0
        if pas is not None: f=46*sin(pas+(0 if s<0 else pi)); up=26*max(0,cos(pas+(0 if s<0 else pi)))
        hip=(s*40,-150+dy); kn=(s*(44+26*assis)+f*.4,-82-up*.7-14*assis); an=(s*(42+14*assis)+f,-22-up)
        if not p.get('robe'):
            ln(c,[hip,kn,(an[0],an[1]-26)],56,p['bas'])
            if s>0 and p.get('sock'): ln(c,[(an[0]+(kn[0]-an[0])*min(1,p.get('sockh',34)/90),an[1]-p.get('sockh',34)),an],38+(4 if p.get('sockh') else 0),OR); p.get('sockh') and ln(c,[(an[0]-24,an[1]-p['sockh']),(an[0]+24,an[1]-p['sockh'])],16,mix(OR,(0,0,0),.18))
        else:
            ln(c,[kn,an],34,p['peau'])
            if s>0 and p.get('sock'): ln(c,[(kn[0]*.6+an[0]*.4,kn[1]*.6+an[1]*.4),an],38,OR)
        el(c,an[0]+s*8*(pas is None)+(12 if pas is not None else 0),an[1]+10,40,21,p['chau'])
    c.translate(0,dy); c.translate(0,-150); c.rotate(lean); c.translate(0,150)
    S=[(-84,-318+so),(84,-318+so)]; T=[hl,hr]
    def bras(i):
        s=-1 if i==0 else 1; e,h=ik(S[i],T[i],108,104,-s if T[i][1]>-380 else s); d=(e[0]+(h[0]-e[0])*.74,e[1]+(h[1]-e[1])*.74)
        ln(c,[e,h],36,p['peau']); ln(c,[S[i],e,d],54,mix(p['haut'],(0,0,0),.1)); el(c,h[0],h[1],25,25,p['peau'])
        if obj and obj[0]==i: c.save(); c.translate(*h); obj[1](c); c.restore(); el(c,h[0]+4,h[1]+12,20,15,p['peau'])
    for i in(0,1):
        if 'lr'[i] not in av: bras(i)
    if p.get('robe'): P=[(-84,-350+so),(0,-366+so),(84,-350+so),(112,-250),(128,-70),(60,-52),(-60,-52),(-128,-70),(-112,-250)]
    else: P=[(-86,-348+so),(0,-364+so),(86,-348+so),(114,-240),(100,-140),(0,-122),(-100,-140),(-114,-240)]
    sh(c,P,p['haut']); c.save(); sm(c,P); c.clip()
    if p.get('tab'):
        sh(c,[(-54,-310+so),(54,-310+so),(84,-220),(92,-120),(-92,-120),(-84,-220)],p['tab']); ln(c,[(-52,-306+so),(-66,-360)],13,p['tab']); ln(c,[(52,-306+so),(66,-360)],13,p['tab']); rr(c,-38,-222,76,52,12); src(c,mix(p['tab'],(.4,.3,.2),.25)); c.set_line_width(5); c.stroke()
    if p.get('robe') and not p.get('manteau'):
        sh(c,[(-40,-366),(40,-366),(8,-262),(-8,-262)],hx("F4E4EE")); ln(c,[(-44,-368),(0,-250),(0,-40)],9,mix(p['haut'],(0,0,0),.22)); ln(c,[(44,-368),(0,-250)],9,mix(p['haut'],(0,0,0),.22)); box(c,-130,-214,260,28,mix(p['haut'],(0,0,0),.25))
    if p.get('manteau'): ln(c,[(0,-366),(0,-40)],6,mix(p['haut'],(0,0,0),.35)); [el(c,20,Y,8,8,mix(p['haut'],(0,0,0),.45)) for Y in(-300,-240,-180)]
    if p.get('farine'): [el(c,(rn(i,41)-.5)*170,-130-200*rn(i,42),7+12*rn(i,43),6+9*rn(i,44),(1,1,1),.75) for i in range(9)]
    el(c,120,-220,70,180,(.1,.05,.2),.13); c.restore()
    if p.get('ech'): rr(c,-62,-392+so,124,44,22); src(c,p['ech']); c.fill(); ln(c,[(34,-366+so),(44,-268)],36,mix(p['ech'],(0,0,0),.08))
    # tête
    c.save(); c.translate(0,-352+so); c.rotate(tilt); ln(c,[(0,6),(0,-22)],46,mix(p['peau'],OMB,.7)); c.translate(0,-88); lx,ly=look[0]*20,look[1]*12; HC=p['chev']
    if p.get('nattes'): [(ln(c,[(s*84,30),(s*112,84),(s*104,134)],34,HC),el(c,s*106,120,17,10,OR)) for s in(-1,1)]
    if p.get('long'): sh(c,[(-104,-20),(-60,-108),(60,-108),(104,-20),(112,110),(60,130),(-60,130),(-112,110)],HC)
    if p.get('chignon'): el(c,-lx*.6,-112,44,40,HC); el(c,0,-14,100,98,HC)
    for s in(-1,1): el(c,s*88-lx*.5,6,18,24,mix(p['peau'],OMB,.35))
    sh(c,[(0,-92),(62,-74),(88,-10),(76,56),(38,92),(0,98),(-38,92),(-76,56),(-88,-10),(-62,-74)],p['peau'])
    for s in(-1,1): el(c,s*52+lx,34+ly,20,13,hx("F08B72"),.45)
    if p.get('chignon'): sh(c,[(-92,0),(-88,-62),(-40,-104),(40,-104),(88,-62),(92,0),(70,-34),(24,-60),(-24,-58),(-70,-32)],HC)
    elif p.get('coupe'): sh(c,[(-94,16),(-98,-44),(-62,-106),(10,-116),(72,-98),(98,-40),(94,16),(78,-28),(30,-58),(-30,-46),(-76,-24)],HC)
    else: [sh(c,[(s*92,14),(s*94,-40),(s*70,-66),(s*66,-30),(s*78,10)],HC) for s in(-1,1)]
    bl=eyes=='o' and (t+.7)%3.1<.12
    for s in(-1,1):
        X,Y=s*33+lx*1.25,-4+ly
        if eyes=='-' or bl: cu(c,[(X-14,Y),(X,Y+7),(X+14,Y)],7,hx("2A1D22"))
        elif eyes=='^': cu(c,[(X-15,Y+5),(X,Y-10),(X+15,Y+5)],7,hx("2A1D22"))
        else:
            R=1.25 if eyes=='O' else 1; el(c,X,Y,18*R,21*R,(1,1,1)); el(c,X+look[0]*6,Y+look[1]*5+2,10.5,12.5,hx("2A1D22")); el(c,X+look[0]*6+4,Y-3+look[1]*5,4,4,(1,1,1))
            if eyes=='L': el(c,X+look[0]*6-4,Y+7,5,4,(1,1,1),.95); el(c,X,Y+17,15,5,(.75,.88,1),.9)
            if eyes in 'sL': c.save(); c.rectangle(X-24,Y-30,48,20+2); src(c,p['peau']); c.fill(); c.restore(); cu(c,[(X-17,Y-7),(X,Y-10),(X+17,Y-7)],5,hx("2A1D22"))
        a_,b_=(Y-34+brow*5,Y-34-brow*12) if s<0 else (Y-34-brow*12,Y-34+brow*5); cu(c,[(X-19,a_),(X,(a_+b_)/2-6),(X+19,b_)],8,mix(HC,(0,0,0),.25))
        if p.get('lun'): c.arc(X,Y,28,0,2*pi); c.set_line_width(5); src(c,hx("5B4A78")); c.stroke()
    if p.get('lun'): ln(c,[(-6+lx*1.25,-6+ly),(6+lx*1.25,-6+ly)],5,hx("5B4A78"))
    my=56+ly; mx=lx*1.3; ro=hx("8E3B3B")
    if mouth=='p': o=6+11*abs(sin(t*9)*sin(t*3.7+1)); el(c,mx,my,17,o,ro); 
    elif mouth=='s': cu(c,[(mx-24,my-4),(mx,my+12),(mx+24,my-4)],7,ro)
    elif mouth=='S': sh(c,[(mx-28,my-6),(mx,my-2),(mx+28,my-6),(mx+16,my+18),(mx-16,my+18)],ro); el(c,mx,my+15,13,6,hx("E8807A"))
    elif mouth=='t': cu(c,[(mx-18,my+9),(mx,my),(mx+18,my+9)],7,ro)
    elif mouth=='o': el(c,mx,my+4,11,14,ro)
    else: cu(c,[(mx-14,my+2),(mx+14,my+2)],7,ro)
    el(c,mx,20+ly,17,14,mix(p['peau'],OMB,.55))
    if p.get('moust'): [sh(c,[(mx,32+ly),(mx+s*24,30+ly),(mx+s*48,44+ly),(mx+s*26,51+ly),(mx+s*4,46+ly)],HC) for s in(-1,1)]
    if p.get('farine'): el(c,60+lx,48+ly,15,10,(1,1,1),.75); el(c,-34+lx,-62+ly,13,8,(1,1,1),.65)
    if p.get('barbe'): sh(c,[(-86,8),(-64,34),(-30,40+ly),(mx,36+ly),(30,40+ly),(64,34),(86,8),(78,82),(40,128),(0,140),(-40,128),(-78,82)],HC); cu(c,[(mx-16,my+4),(mx,my+(10 if mouth in 'sS' else 4)),(mx+16,my+4)],7,ro) if mouth!='p' else el(c,mx,my+4,14,5+9*abs(sin(t*9)*sin(t*3.7+1)),ro)
    if p.get('barbe') and mouth=='S': sh(c,[(mx-28,my-4),(mx,my),(mx+28,my-4),(mx+16,my+20),(mx-16,my+20)],ro); el(c,mx,my+17,13,6,hx("E8807A"))
    if p.get('casq'): sh(c,[(-96,-34),(-84,-92),(-20,-122),(60,-112),(98,-66),(98,-36),(0,-48)],p['casq']); sh(c,[(-100,-30),(-20,-54),(60,-50),(116,-30),(60,-32),(-30,-34)],mix(p['casq'],(0,0,0),.25))
    if p.get('bonnet'): sh(c,[(-98,-26),(-90,-92),(-40,-136),(40,-136),(90,-92),(98,-26),(0,-46)],p['bonnet']); rr(c,-102,-64,204,42,20); src(c,mix(p['bonnet'],(0,0,0),.12)); c.fill(); el(c,0,-142,26,26,(1,.97,.92))
    if p.get('toque'):
        w=hx("FBF6EC"); [el(c,X-lx*.3,Y,R,R*.86,w) for X,Y,R in((-54,-146,50),(0,-166,60),(54,-146,50))]; box(c,-76,-128,152,58,w,12); [ln(c,[(X,-92),(X,-124)],4,hx("D9CFC0")) for X in(-40,0,40)]; box(c,-78,-88,156,20,hx("E9DFCF"),8)
    c.restore()
    for i in(0,1):
        if 'lr'[i] in av: bras(i)
    c.restore()
def pain(c,x,y,k=1,g=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); b=hx("D98E3F"); d=hx("A85F22")
    if g==0: el(c,0,-26,58,30,b); el(c,-6,-34,44,17,hx("EDB062")); [cu(c,[(X-10,-46),(X+8,-26)],6,hx("FBE0AE")) for X in(-26,0,26)]
    elif g==1: rr(c,-16,-150,32,150,16); src(c,b); c.fill(); [ln(c,[(-9,Y+10),(9,Y-6)],6,hx("FBE0AE")) for Y in(-120,-88,-56,-24)]
    else:
        sh(c,[(-66,0),(-56,-34),(-20,-58),(20,-58),(56,-34),(66,0),(40,-14),(0,-24),(-40,-14)],b); [cu(c,[(X,-54+abs(X)*.35),(X*1.25,-22+abs(X)*.18)],6,d) for X in(-40,-16,16,40)]; cu(c,[(-46,-34),(-14,-50),(16,-50)],6,hx("F6CB83"))
    c.restore()
# ---------- décors
MUR=[hx(x) for x in("6A5A8C","4C5C8A","7A5470","4A6A82","5C4F7C","705E6E")]
def maison(c,x,w,h,i,y=1480,lum=0,toit=1,k=1):
    m=MUR[i%6]; box(c,x,y-h,w,h,m); box(c,x+w*.8,y-h,w*.2,h,(0,0,0),0,.1)
    if toit: c.move_to(x-18,y-h); c.line_to(x+w*.5,y-h-w*.55); c.line_to(x+w+18,y-h); c.close_path(); src(c,mix(m,NUIT,.55)); c.fill(); ln(c,[(x-14,y-h-6),(x+w*.5,y-h-w*.55-4),(x+w+14,y-h-6)],16*k,hx("E8ECFA"))
def fen(c,x,y,w,h,l=0,col=None): box(c,x-7,y-7,w+14,h+14,hx("39335A"),6); box(c,x,y,w,h,mix(hx("232A4E"),col or hx("FFD27A"),l),3); ln(c,[(x+w/2,y),(x+w/2,y+h)],5,hx("39335A")); ln(c,[(x,y+h/2),(x+w,y+h/2)],5,hx("39335A")); box(c,x-12,y+h+4,w+24,10,hx("E8ECFA"),5)
def ciel(c,jour=0):
    gv(c,-300,1500,[(0,mix(hx("0C1130"),hx("8FA9D6"),jour)),(.6,mix(hx("27305F"),hx("E8C9C0"),jour)),(1,mix(hx("4A4E86"),hx("FFE0B8"),jour))])
    if jour<.5: [el(c,rn(i,1)*1300-100,rn(i,2)*900-200,1.5+2*rn(i,3),1.5+2*rn(i,3),(1,1,1),.35+.5*rn(i,4)) for i in range(70)]
def rue(c,t,lit=0,jour=0,dedans=None,porte=0):
    """façade de la boulangerie : porte vitrée centrée en x=745"""
    ciel(c,jour); 
    if not jour: el(c,250,330,74,74,hx("FFF3D0")); el(c,282,314,66,66,hx("131940")); 
    for i,(x,w,h) in enumerate(((-260,250,900),(-40,240,760),(900,260,840),(1130,260,960))): maison(c,x,w,h,i); [fen(c,x+w*q,1480-h+90+r*190,56,84,0) for q in(.16,.56) for r in range(3)]
    maison(c,170,760,880,4); [fen(c,x,690,104,140,0) for x in(260,498,736)]
    b=hx("1F5A57"); box(c,170,880,760,600,b); box(c,170,880,760,14,hx("2F7A74")); box(c,205,900,690,96,mix(b,(0,0,0),.25),10); txt(c,"BOULANGERIE",550,970,68,hx("F6C667"))
    vd=mix(hx("20284C"),hx("FFCF7A"),lit)
    box(c,225,1085,390,300,hx("143F3D"),10); box(c,240,1100,360,270,vd,4)
    for r in range(2): box(c,240,1218+r*130,360,12,mix(hx("171D3A"),hx("9A5A2A"),lit)); [pain(c,290+j*86,1218+r*130,.72,(0,2,0,2)[(j+r)%4]) for j in range(4)]
    if lit<1: box(c,240,1100,360,270,hx("20284C"),4,.72*(1-lit))
    box(c,650,1060,200,420,hx("143F3D"),8); 
    if porte: box(c,666,1076,168,404,mix(hx("131833"),hx("E9A24E"),lit),0)
    else:
        box(c,672,1082,156,300,vd,4)
        if dedans: c.save(); c.rectangle(672,1082,156,300); c.clip(); dedans(c); c.restore()
        ln(c,[(690,1270),(760,1100)],10,(1,1,1),.10); el(c,816,1410,9,9,hx("F6C667"))
    n=9; w=760/n
    for i in range(n): x=170+i*w; col=hx("F3E6D0") if i%2 else hx("D2553F"); c.move_to(x,1000); c.line_to(x+w,1000); c.line_to(x+w,1052); c.arc(x+w/2,1052,w/2,0,pi); c.close_path(); src(c,col); c.fill()
    rr(c,156,984,790,24,12); src(c,hx("F2F5FF")); c.fill()
    gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); [el(c,150+200*i,1484,170,16,hx("E4EAFB")) for i in range(-1,7)]
def lampad(c,x,y=1500): box(c,x-8,y-560,16,560,hx("20233C"),6); box(c,x-26,y-20,52,24,hx("20233C"),8); sh(c,[(x-30,y-560),(x+30,y-560),(x+42,y-640),(x-42,y-640)],hx("FFE3A0")); box(c,x-48,y-660,96,22,hx("20233C"),10); el(c,x,y-664,44,12,hx("F2F5FF"))
def interieur(c,t,feu=0,lit=0,horl=None):
    """fournil vu de l'intérieur : vitrine à gauche, four à droite"""
    gv(c,-900,1500,[(0,hx("6B4B45")),(1,hx("A8775A"))]); [box(c,-300+i*150+(75 if j%2 else 0),200+j*110,138,98,hx("B98468"),8,.35) for i in range(13) for j in range(-6,10) if rn(i*31+j,5)<.35]
    box(c,70,560,390,560,hx("4A2F2A"),12); box(c,92,582,346,516,hx("26315F"),6); c.save(); c.rectangle(92,582,346,516); c.clip(); gv(c,582,1098,[(0,hx("18204A")),(1,hx("4C5796"))]); maison(c,110,190,300,1,1098,k=.7); fen(c,170,860,50,70,.0); maison(c,310,180,390,2,1098,k=.7); neige(c,t,34,120,(3,7),.9,4,80,450,560,1100); c.restore(); ln(c,[(265,582),(265,1098)],14,hx("4A2F2A")); ln(c,[(92,800),(438,800)],12,hx("4A2F2A")); box(c,54,1106,422,26,hx("5E3D34"),8)
    for r in range(2): box(c,560,520+r*190,470,20,hx("5E3D34"),6); [pain(c,620+j*98,520+r*190,.85,(1,0,2,0,1)[(j+r*2)%5]) for j in range(5)]
    sh(c,[(560,1500),(560,980),(640,830),(800,790),(960,830),(1040,980),(1040,1500)],hx("8E4A3A")); [box(c,575+((i*92+(46 if j%2 else 0))%440),860+j*66,80,52,hx("A85B46"),6,.7) for i in range(5) for j in range(1,9)]
    c.move_to(660,1240); c.line_to(660,1090); c.arc(800,1090,140,pi,0); c.line_to(940,1240); c.close_path(); src(c,mix(hx("1C1220"),hx("FF9A3C"),feu*.75)); c.fill()
    if feu: [sh(c,[(X-34,1238),(X-16,1190-30*sin(t*7+X)),(X,1130-34*abs(sin(t*5+X))),(X+16,1190-24*sin(t*6+X)),(X+34,1238)],q,feu) for X,q in((730,hx("FF6B1C")),(870,hx("FF6B1C")),(800,hx("FFC14A")))]
    box(c,640,1238,320,26,hx("4A2F2A"),6)
    gv(c,1470,2300,[(0,hx("7A4F3E")),(1,hx("4A2F2A"))])
    if horl is not None: horloge(c,510,330,96,horl)
def horloge(c,x,y,r,h):
    el(c,x,y,r+14,r+14,hx("3A2A3A")); el(c,x,y,r,r,hx("FBF3E0")); [el(c,x+r*.82*cos(i*pi/6),y+r*.82*sin(i*pi/6),r*.045,r*.045,hx("3A2A3A")) for i in range(12)]
    a=h/12*2*pi-pi/2; b=(h%1)*2*pi-pi/2; ln(c,[(x,y),(x+r*.48*cos(a),y+r*.48*sin(a))],r*.12,hx("3A2A3A")); ln(c,[(x,y),(x+r*.74*cos(b),y+r*.74*sin(b))],r*.075,hx("D2553F")); el(c,x,y,r*.08,r*.08,hx("3A2A3A"))
def comptoir(c,y=1230): box(c,-300,y,1700,60,hx("C98F5E"),10); box(c,-300,y+52,1700,900,hx("7E4D3A")); [box(c,-260+i*230,y+90,200,520,hx("8E5943"),14) for i in range(8)]
def ville(c,t,part=0):
    """toits sous la neige, une seule fenêtre allumée au centre, puis les autres (part 0..1)"""
    ciel(c); el(c,800,300,90,90,hx("FFF3D0"))
    k=0; L=[]
    for r in range(5):
        y=900+r*200; ov=.62-.14*r
        for j in range(-2,9):
            w=150+50*rn(k,1); x=j*170-60+(70 if r%2 else 0); h=230+170*rn(k,2); i=k; k+=1; m=MUR[i%6]; m2=mix(m,hx("2B3468"),ov); box(c,x,y-h,w,h+500,m2); c.move_to(x-12,y-h); c.line_to(x+w/2,y-h-w*.5); c.line_to(x+w+12,y-h); c.close_path(); src(c,mix(m2,NUIT,.5)); c.fill(); ln(c,[(x-10,y-h-4),(x+w/2,y-h-w*.5-3),(x+w+10,y-h-4)],11,mix(hx("E8ECFA"),hx("2B3468"),ov*.7))
            for q in(.18,.58):
                on=ez((part-rn(k*3+int(q*10),7)*.8)/.2) if part else 0; c.rectangle(x+w*q,y-h+40,w*.24,48); src(c,mix(mix(hx("1C2348"),m2,.2),hx("FFD27A"),on)); c.fill(); on>.02 and L.append((x+w*q+w*.12,y-h+64,on))
    box(c,420,1130,250,600,hx("1F5A57")); c.move_to(400,1130); c.line_to(545,1000); c.line_to(690,1130); c.close_path(); src(c,hx("17302F")); c.fill(); ln(c,[(402,1126),(545,997),(688,1126)],14,hx("F2F5FF")); box(c,450,1180,190,130,hx("FFD27A"),6); ln(c,[(545,1180),(545,1310)],8,hx("1F5A57")); [pain(c,490+i*54,1310,.42,2) for i in range(3)]
    gv(c,1560,2300,[(0,hx("AFBCE4")),(1,hx("7582B4"))]); [glow(c,x,y,110,(1,.72,.32),.35*o) for x,y,o in L]; glow(c,545,1245,520,(1,.66,.25),.62)

# ---------- saison 2 : personnages et décors
GUSV={**GUS,'tab':None,'toque':0,'haut':hx("2F5573"),'bonnet':hx("E0602A"),'ech':hx("6FBFB0"),'manteau':1}
GP={**GUS,'chev':hx("E9E6E2"),'haut':hx("6E8A6A"),'lun':1,'sock':0}
VIEUX=dict(haut=hx("5B4C46"),bas=hx("5B4C46"),peau=hx("EDB792"),chev=hx("E6E3DF"),chau=hx("2A2226"),robe=1,manteau=1,barbe=1,casq=hx("7A6E66"),ech=hx("8E3B45"))
LINA=dict(haut=hx("F2B93B"),bas=hx("4A6FA5"),peau=hx("C98A5E"),chev=hx("2E1F1C"),tab=hx("FBF3E4"),chau=hx("D2553F"),coupe=1,nattes=1,farine=1)
FEMME=dict(haut=hx("4E8A72"),bas=hx("38405C"),peau=hx("A86B45"),chev=hx("2A1B1A"),chau=hx("2A2226"),coupe=1,long=1)
GARS=dict(haut=hx("C9573F"),bas=hx("38405C"),peau=PEAU,chev=hx("D9A24A"),chau=hx("2A2226"),coupe=1)
SOEUR={**FEMME,'peau':PEAU,'chev':hx("6B4A38"),'haut':hx("8E6BB0"),'lun':1}
def papier(c,w,h,col=hx("F8EBCB"),lignes=1):
    rr(c,-w/2+10,-h/2+14,w,h,12); src(c,(0,0,0),.25); c.fill(); rr(c,-w/2,-h/2,w,h,12); src(c,col); c.fill()
    if lignes: [ln(c,[(-w/2+40,-h/2+110+i*74),(w/2-40,-h/2+110+i*74)],3,hx("C7B58E"),.6) for i in range(int((h-150)/74))]
def ecrit(c,L,y0,size=60,col=hx("3B3150"),k=1,pas=74,x0=None):
    """texte manuscrit qui s'écrit (k de 0 à 1)"""
    tot=sum(len(s) for s in L); n=int(tot*cl(k)+.5)
    for i,s in enumerate(L):
        q=s[:max(0,n)]; n-=len(s)
        if q: c.select_font_face("Comic Relief",0,0); c.set_font_size(size); e=c.text_extents(s)[4]; c.move_to(-e/2 if x0 is None else x0,y0+i*pas); src(c,col); c.show_text(q); c.new_path()
def boite(c,k=1,ouv=0): c.save(); c.scale(k,k); box(c,-92,-104,184,104,hx("7F98A8"),12); box(c,-92,-104,184,22,hx("9DB4C2"),10); [box(c,x,-82,10,82,hx("6B8494")) for x in(-60,50)]; c.save(); c.translate(-92,-104); c.rotate(-1.9*ouv); box(c,-4,-40,192,42,hx("9DB4C2"),14); c.restore(); box(c,-16,-94,32,30,hx("E3AE3E"),6); c.restore()
def lettre(c,k=1): c.save(); c.scale(k,k); box(c,-130,-86,260,172,hx("F6E8C8"),8); ln(c,[(-128,-84),(0,14),(128,-84)],5,hx("CDB88C")); box(c,68,-70,46,54,hx("C9573F"),3); c.restore()
def guitare(c): c.save(); c.rotate(-.5); ln(c,[(0,0),(190,0)],20,hx("5E3A22")); box(c,180,-18,46,36,hx("3A2418"),6); el(c,-20,0,56,62,hx("C9803E")); el(c,-84,0,72,82,hx("C9803E")); el(c,-46,0,24,24,hx("3A2418")); [ln(c,[(-110,y),(190,y)],2,(1,1,1),.6) for y in(-6,0,6)]; c.restore()
def tel(c): box(c,-20,-60,40,74,hx("20233C"),8); box(c,-15,-53,30,56,hx("BFE3FF"),4)
def champs(c,t,v=0,jour=0):
    ciel(c,jour)
    for r,(y,co,p) in enumerate(((1010,"3C477E",.15),(1130,"59669F",.35),(1270,"8D9BCB",.7))):
        o=t*v*p; P=[(-300,2300)]+[(x,y+46*sin((x+o)*.006+r*2)+22*sin((x+o)*.013+r)) for x in range(-300,1500,60)]+[(1500,2300)]; c.move_to(*P[0]); [c.line_to(*q) for q in P]; c.close_path(); src(c,mix(hx(co),hx("FFF2E2"),jour*.6)); c.fill()
        for i in range(9):
            X=(i*230+rn(i,r)*120-o)%2070-400; Y=y+46*sin((X+o)*.006+r*2)+22*sin((X+o)*.013+r)+6; z=.5+.35*r; [c.move_to(X-46*z*(1-.22*j),Y-34*z*j-14*z) or c.line_to(X,Y-34*z*j-96*z) or c.line_to(X+46*z*(1-.22*j),Y-34*z*j-14*z) or c.close_path() or src(c,mix(hx("22305A"),hx("7F96B8"),jour*.6)) or c.fill() for j in range(3)]; ln(c,[(X-26*z,Y-118*z),(X,Y-160*z),(X+26*z,Y-118*z)],10*z,(1,1,1),.85)
def train(c,x,y,lum=1,k=1):
    c.save(); c.translate(x,y); c.scale(k,k)
    for w in range(3):
        X=-w*640; box(c,X-600,-230,600,200,hx("A83E3A"),26); box(c,X-600,-120,600,24,hx("F0DDB6")); box(c,X-600,-246,600,26,hx("EEF2FF"),13); [box(c,X-566+i*112,-204,82,72,mix(hx("1A2145"),hx("FFD27A"),lum),10) for i in range(5)]; [el(c,X-520+i*110,-22,30,30,hx("20233C")) for i in range(5)]; box(c,X-8,-80,48,14,hx("20233C"))
    c.restore()
def wagon(c,t,lum=1,v=0):
    gv(c,-300,1500,[(0,hx("7A3B3B")),(1,hx("9A5548"))]); box(c,-300,-300,1700,560,hx("E8D3AE")); box(c,-300,250,1700,18,hx("B98A4E"))
    for x in(90,600):
        rr(c,x-18,420,426,520,50); src(c,hx("5E2C2E")); c.fill(); c.save(); rr(c,x,438,390,484,38); c.clip(); c.translate(x-200,-250); champs(c,t,v); neige(c,t,46,130+v*.2,(4,9),.95,int(x),100,700,650,1200); c.restore()
    [box(c,x,320,390,22,hx("B98A4E"),8) for x in(90,600)]; [(box(c,x,234,150,86,hx(q),16)) for x,q in((130,"4E6A8A"),(320,"8A6A4E"),(720,"6A4E7A"))]
    gv(c,1480,2300,[(0,hx("5A3A3A")),(1,hx("38262E"))])
def banc(c,x,y,w=430): box(c,x-w/2,y-330,w,340,hx("2F6B66"),44); box(c,x-w/2+24,y-306,w-48,220,hx("3A7F78"),30); box(c,x-w/2-10,y-70,w+20,110,hx("27585A"),34)
def quai(c,t,txt_=" VALNEIGE "):
    ciel(c); champs(c,0); box(c,-300,760,1700,40,hx("2C3152")); sh(c,[(-300,700),(540,560),(1400,700),(1400,780),(-300,780)],hx("39406B")); ln(c,[(-300,690),(540,550),(1400,690)],22,hx("EEF2FF")); [box(c,x,790,26,700,hx("2C3152")) for x in(60,1000)]
    box(c,330,850,420,96,hx("24487A"),12); txt(c,txt_.strip(),540,918,58,(1,1,1)); [ln(c,[(x,790),(x,850)],8,hx("2C3152")) for x in(390,690)]
    gv(c,1470,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); box(c,-300,1470,1700,14,hx("F0C64E"))
def mer(c,t,k=1):
    """k : 0 nuit, 1 lever du jour"""
    gv(c,-300,1130,[(0,mix(hx("141A40"),hx("5F79B8"),k)),(.6,mix(hx("3A3F78"),hx("F0A98F"),k)),(1,mix(hx("5A5A92"),hx("FFDDA0"),k))]); el(c,540,1080,120,120,hx("FFF0C0"),k); [sh(c,[(x+t*8-110,y),(x+t*8-40,y-26),(x+t*8+40,y-20),(x+t*8+120,y),(x+t*8,y+12)],(1,.93,.9),.5*k) for x,y in((180,420),(760,560),(420,250))]
    gv(c,1130,1500,[(0,mix(hx("3A4A86"),hx("E9A98C"),k)),(.35,mix(hx("2C3A72"),hx("5C86B4"),k)),(1,mix(hx("22305E"),hx("3C6C9A"),k))])
    for r in range(7):
        y=1150+r*r*8; [ln(c,[(x+60*sin(t*.7+r+i),y),(x+90+40*r*.4+60*sin(t*.7+r+i),y)],3+r*.8,(1,.95,.85),.5) for i,x in enumerate(range(-100,1200,170+r*20))]
    a=22*sin(t*1.1); P=[(-300,2300),(-300,1480+a)]+[(x,1490+a+14*sin(x*.012+t)) for x in range(-200,1400,80)]+[(1400,2300)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); src(c,mix(hx("8A84A8"),hx("EBD0A4"),k)); c.fill(); cu(c,[(x,1486+a+14*sin(x*.012+t)) for x in range(-200,1400,80)],16,(1,1,1),.85)
def atelier(c,t):
    gv(c,-300,1500,[(0,hx("4A3430")),(1,hx("6E4C3E"))]); [ln(c,[(x,-300),(x,1500)],6,hx("3A2824"),.6) for x in range(-100,1300,150)]
    for r in range(3): box(c,90,430+r*200,900,20,hx("8A5F42"),5); [box(c,120+j*74+10*rn(j,r),430+r*200-(90+50*rn(j,r+5)),46+14*rn(j,r+9),90+50*rn(j,r+5),mix(hx(("8E4A3A","4E6A6A","A8824A","5A4A6E")[(j+r)%4]),(0,0,0),.1),5) for j in range(11) if rn(j,r+20)>.22]
    gv(c,1480,2300,[(0,hx("5A3E34")),(1,hx("33231F"))]); box(c,120,1190,840,46,hx("A87448"),8); [box(c,x,1230,44,330,hx("7E5434")) for x in(160,880)]
def lanterne(c,x,y): ln(c,[(x,-400),(x,y-80)],6,hx("20181C")); el(c,x,y,50,60,hx("FFD98A")); box(c,x-34,y-84,68,24,hx("2A2024"),8); box(c,x-34,y+52,68,18,hx("2A2024"),6)
GOSSE=dict(haut=hx("4F86B8"),bas=hx("5A4A3A"),peau=PEAU,chev=hx("6B4A38"),chau=hx("3A2A26"),coupe=1,sock=1)
def ferme(c,a=1):
    """planches et rouille de la gare abandonnée (a : opacité)"""
    if a<=0: return
    c.push_group(); box(c,120,1010,260,460,hx("2A2438")); box(c,680,1080,250,230,hx("2A2438"))
    for x,y,w,r in((250,1090,330,.12),(250,1220,330,-.1),(250,1350,330,.07),(805,1140,320,-.09),(805,1240,320,.1)): c.save(); c.translate(x,y); c.rotate(r); box(c,-w/2,-26,w,52,hx("7A6654"),5); [el(c,s*(w/2-20),0,6,6,hx("2A2438")) for s in(-1,1)]; c.restore()
    c.save(); c.translate(540,900); c.rotate(.09); box(c,-215,-50,430,100,hx("3A4A66"),10); txt(c,"VALNEIGE",0,20,58,hx("8A94A8")); ln(c,[(-160,-48),(-120,10),(-140,48)],4,hx("20283E")); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
def banq(c,x,y): box(c,x-190,y-210,380,30,hx("7A5434"),8); box(c,x-190,y-165,380,30,hx("7A5434"),8); box(c,x-205,y-100,410,34,hx("8E6440"),8); [box(c,x+s*150-10,y-215,20,215,hx("2C3152")) for s in(-1,1)]
def montre(c,k,t,v=-1):
    c.save(); c.scale(k,k); [el(c,0,-150-i*24,9,14,hx("C99A3A")) for i in range(14)]; el(c,0,0,140,140,hx("C99A3A")); el(c,0,-138,24,20,hx("A8741E")); el(c,0,0,118,118,hx("FBF3E0")); [ln(c,[(96*cos(i*pi/6),96*sin(i*pi/6)),(110*cos(i*pi/6),110*sin(i*pi/6))],6,hx("3A2A3A")) for i in range(12)]
    a=v*t*2.2; ln(c,[(0,0),(56*cos(a/12-1),56*sin(a/12-1))],11,hx("3A2A3A")); ln(c,[(0,0),(86*cos(a),86*sin(a))],7,hx("D2553F")); el(c,0,0,9,9,hx("3A2A3A")); c.restore()
