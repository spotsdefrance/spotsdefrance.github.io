import sys,json,os,subprocess
sys.path.insert(0,"/home/claude/gusrepo/kit"); from lib import *
import soundfile as sf
E=json.load(open(os.environ.get("EPS","eps.json")))["1"]; PH=E["phrases"]; MO=E["mots"]; FIN=E["fin"]; DUR=round(FIN+1.1,2)
def T(i,f=0): a,b=PH[i-1][1:]; return a+f*(b-a)
def mt(i,m,k=0): return [q for q in MO[i-1] if m in q[0].lower()][k][1]
NU=(.50,.56,.86); CH=(1,.93,.84)
def cam(c,z,x=540,y=960,cx=540,cy=960): c.translate(cx,cy); c.scale(z,z); c.translate(-x,-y)
# --- plans : f(c, t depuis le début du plan, durée, t absolu)
def p1(c,u,d,t):
    k=ez(u/d); cam(c,1.25+.55*k,540+150*k,1130+70*k); ch=mt(1,"fermer")-T(1)+.25; r=cl((u-ch)/.35)
    def ded(c): 
        fig(c,750,1545,.62,GUS,(-60,-260),(70,-200),eyes='s',brow=1,mouth='t',look=(-.2,.4),t=t,av='')
    rue(c,t,0,dedans=ded); lampad(c,1010)
    sx=abs(cos(r*pi)); c.save(); c.translate(750,1370); ln(c,[(-46,-34),(0,-70),(46,-34)],4,(.9,.9,.95)); c.scale(max(.03,sx),1); f=r>.5; box(c,-66,-36,132,66,hx("D2553F") if f else hx("4E9A6B"),9); txt(c,"FERMÉ" if f else "OUVERT",0,9,31,(1,1,1)); c.restore()
    neige(c,t,60,130); teinte(c,NU); glow(c,1010,900,520,(1,.72,.34),.62); glow(c,750,1230,170,(.8,.8,1),.22)
def p2a(c,u,d,t):
    cam(c,1.05+.08*u/d); gv(c,-200,2200,[(0,hx("3B3560")),(1,hx("5A4A78"))]); box(c,620,300,330,430,hx("2B274B"),12); box(c,642,322,286,386,hx("1A2350")); el(c,820,440,46,46,hx("FFF3D0")); neige(c,t,14,80,(3,6),.8,9,650,920,320,700)
    box(c,-50,1400,1200,700,hx("7A5A4E")); r=sin(t*60)*5*(u>.45); horloge(c,250+r,1240,120,3.0); [el(c,250+r+s*74,1112,38,30,hx("D2553F"),1,s*.6) for s in(-1,1)]
    if u>.45: [ln(c,[(250+q*cos(a),1240+q*sin(a)) for q in(165,205)],9,hx("FFE3A0")) for a in(-2.4,-2.0,-1.57,-1.1,-.7)]
    box(c,420,1180,760,420,hx("E9DFD0"),60); box(c,470,1080,420,220,(1,1,1),90)
    fig(c,690,1620,1.0,{**GUS,'tab':None,'toque':0,'haut':hx("8FB0D8")},tilt=-.12 if u<.6 else .05,eyes='-' if u<.75 else 's',brow=.6,mouth='m' if u<.7 else 'o',t=t,look=(-.8,0),av=''); box(c,420,1330,760,500,hx("C4574A"),50); box(c,420,1330,760,70,hx("F1E4DA"),34); teinte(c,(.62,.64,.92)); glow(c,250,1240,300,(1,.7,.4),.3)
def p2b(c,u,d,t):
    cam(c,1.12+.08*u/d,560,1010); interieur(c,t,1); a=sin(t*6.5); fig(c,470,1530,1.25,GUS,(-52+14*a,-232+16*a),(52+14*a,-232-16*a),lean=.04*a,tilt=.05*a,eyes='s',look=(0,.8),mouth='m',t=t); comptoir(c,1240)
    sh(c,[(330-14*a,1246),(360,1196+10*a),(470,1172-8*a),(590,1196-8*a),(620+14*a,1246)],hx("F6E3C2")); [el(c,470+s*66+16*a,1206+s*14*a,34,28,PEAU) for s in(-1,1)]; [pain(c,820+i*110,1240,1.05,(2,0)[i%2]) for i in range(2)]
    for i in range(26): q=(t*.5+rn(i,1))%1; el(c,470+(rn(i,2)-.5)*420*(.4+q),1210-170*q*rn(i,3),4,4,(1,1,1),.6*(1-q))
    teinte(c,(.80,.72,.78)); glow(c,800,1150,620,(1,.55,.2),.55); glow(c,470,600,700,(1,.8,.5),.22)
def p2c(c,u,d,t): cam(c,1.6-.55*ez(u/d),540,1230-250*ez(u/d),540,960); ville(c,t); neige(c,t,80,120,(3,8)); teinte(c,(.80,.82,1)); glow(c,545,1245,420,(1,.6,.2),.35)
def p3(c,u,d,t):
    cam(c,1.12+.05*u/d,560,1130)
    def ded(c): fig(c,750,1590,.68,GUS,(-60,-260),(84+22*sin(t*9),-505) if .5<u<d*.72 else (84,-270),eyes='o' if u<d*.72 else 's',brow=0 if u<d*.72 else 1.2,mouth='s' if u<d*.72 else 't',look=(.4*sin(u*1.2),.2),t=t,av='')
    rue(c,t,.55,1,dedans=ded); tel=lambda c:(box(c,-16,-52,34,60,hx("20233C"),7),box(c,-11,-46,24,46,hx("A8D8FF"),4))
    for i,(x0,v,h,b,ch) in enumerate(((-120,265,"4E7FA8","2E3350","3B2A24"),(1250,-235,"C98A3C","4A3B46","B0703A"),(-620,300,"6E8F5C","2F3A4A","22202A"))):
        x=x0+v*u; fig(c,x,1640+20*i,1.0,dict(haut=hx(h),bas=hx(b),peau=(PEAU,hx("8A5A3C"),PEAU)[i],chev=hx(ch),chau=hx("22202A"),coupe=1),(-84,-200),(62,-300),tilt=.1,eyes='s',look=(.7,.9),t=t+i,pas=t*7+i,flip=1 if v>0 else -1,obj=(1,tel))
    teinte(c,(1,.94,.90)); glow(c,150,500,900,(1,.72,.45),.3)
def noir(c,u,d,t,z0,z1): cam(c,z0+(z1-z0)*ez(u/d),470,1100); interieur(c,t,0); box(c,380,1330,180,26,hx("5E3D34"),8); [ln(c,[(470+s*60,1350),(470+s*84,1560)],18,hx("5E3D34")) for s in(-1,1)]
def p4(c,u,d,t):
    noir(c,u,d,t,1.12,1.42); fig(c,470,1560,1.12,GUS,(-44,-196),(44,-196),assis=1,tilt=.1,lean=.02,eyes='s',brow=1.6,mouth='t',look=(-.3,.9),t=t); teinte(c,(.40,.44,.74)); glow(c,265,820,700,(.45,.55,1),.45); glow(c,265,820,260,(.6,.7,1),.2)
def p5(c,u,d,t):
    k=mt(5,"frapp")-T(5)-.1; toc=u>k
    if not toc:
        cam(c,1.5+.1*u,510,330,540,900); interieur(c,t,0,horl=4.0); teinte(c,(.40,.44,.74)); glow(c,510,330,420,(.55,.62,1),.4)
    else:
        v=u-k; cam(c,1.2+.05*v,540,1000); gv(c,-200,2200,[(0,hx("18204A")),(1,hx("5B66A6"))]); [el(c,150+rn(i,3)*900,300+rn(i,4)*900,50+40*rn(i,5),50+40*rn(i,5),hx("FFD27A"),.10) for i in range(9)]; neige(c,t,60,160,(5,13)); h=abs(sin(v*9))*(v<1.25)
        c.save(); c.translate(560-26*h,1130); c.scale(1.5,1.5); ln(c,[(260,620),(40,130)],150,DAME['haut']); ln(c,[(52,156),(20,84)],168,mix(DAME['haut'],(1,1,1),.25)); ln(c,[(20,90),(0,40)],84,hx("F0C3A4")); box(c,-66,-60,130,130,hx("F0C3A4"),46); [box(c,-70+i*33,-74,31,78,hx("F0C3A4"),15) for i in range(4)]; [ln(c,[(-38+i*33,-60),(-38+i*33,-8)],4,OMB) for i in range(3)]; c.restore()
        if h<.45 and v<1.3: [ln(c,[(540+q*cos(a),1010+q*sin(a)) for q in(230,300)],14,(1,1,1),.9) for a in(-2.5,-2.0,-1.5,-1.0,-.6)]; txt(c,"toc toc",540,650,120,(1,1,1),a=.95)
        for x in(-120,540,1200): box(c,x-22,-300,44,2600,hx("3A2A3A"))if x!=540 else None
        sh(c,[(-100,1980),(-60,1560),(200,1700),(540,1760),(900,1690),(1160,1560),(1180,1980)],(1,1,1),.75); teinte(c,(.84,.84,1)); glow(c,900,700,800,(1,.7,.4),.25)
def p6(c,u,d,t):
    cam(c,1.25+.25*ez(u/d),600,1250); rue(c,t,0,porte=1); lampad(c,1010); fig(c,750,1486,.66,GUS,(-92,-180),(92,-180),eyes='O',brow=.6,mouth='o',look=(-.8,.1),t=t); fig(c,480,1570,.72,DAME,(-30,-236),(30,-226),tilt=.03*sin(t*2),eyes='o',brow=1,mouth='m',look=(.9,-.1),t=t)
    neige(c,t,90,170); teinte(c,(.55,.60,.88)); glow(c,1010,860,640,(1,.72,.34),.6)
def flou(c,t,a,b): gv(c,-200,2200,[(0,a),(1,b)]); [el(c,rn(i,3)*1200-60,200+rn(i,4)*1100,50+60*rn(i,5),50+60*rn(i,5),hx("FFD27A") if i%3 else hx("9FB4FF"),.13) for i in range(16)]
def p7a(c,u,d,t): cam(c,1+.07*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); fig(c,540,2150,2.35,DAME,(-34,-240),(34,-228),tilt=.05*sin(t*1.7),eyes='L',brow=1.3,mouth='p',look=(.45,-.1),t=t); neige(c,t,14,190,(9,17),.8,3); teinte(c,(.86,.84,1)); glow(c,1000,700,800,(1,.7,.4),.42)
def p7b(c,u,d,t):
    al=ez((t-mt(7,"s'allume")+.15)/.35); cam(c,1.06+.10*ez(u/d),560,1000); gv(c,-200,2200,[(0,hx("4A3E68")),(1,hx("6B5478"))]); [ln(c,[(x,-200),(x,1500)],5,hx("7F6A90"),.35) for x in range(-60,1300,90)]
    box(c,430,380,560,740,hx("3A2F55"),14); box(c,456,406,508,688,hx("1A2350")); c.save(); c.rectangle(456,406,508,688); c.clip(); c.save(); c.translate(395,60); c.scale(.62,.70); rue(c,t,al); c.restore(); teinte_loc=(.62,.66,.95); c.set_operator(K.OPERATOR_MULTIPLY); c.set_source_rgb(*teinte_loc); c.paint(); c.set_operator(K.OPERATOR_OVER); glow(c,700,920,420,(1,.65,.25),.9*al); neige(c,t,34,100,(3,7),.9,5,440,980,390,1110); c.restore(); ln(c,[(710,406),(710,1094)],14,hx("3A2F55")); box(c,400,1108,620,30,hx("5A4A78"),8)
    [sh(c,[(x,360),(x+s*130,360),(x+s*100,800),(x+s*150,1240),(x,1240)],hx("A5566A")) for x,s in((410,1),(1010,-1))]; box(c,-300,1500,1700,900,hx("5A4256"))
    sh(c,[(60,1620),(50,1120),(110,960),(300,930),(480,980),(520,1140),(520,1620)],hx("8A5A7A")); fig(c,300,1660,1.15,DAME,(-40,-190),(60,-190),assis=1,eyes='s' if al<.5 else 'L',brow=1.4 if al<.5 else .5,mouth='t' if al<.5 else 's',look=(.9,-.2),t=t); box(c,430,1330,110,300,hx("9A688A"),40)
    m=mix((.42,.44,.72),(.86,.74,.76),al); teinte(c,m); glow(c,700,900,900,(1,.62,.25),.55*al); glow(c,330,1160,420,(1,.62,.3),.32*al)
def p7c(c,u,d,t): cam(c,1+.08*ez(u/d)); flou(c,t,hx("2A2140"),hx("5C4668")); fig(c,540,2150,2.35,GUS,(-60,-150),(60,-150),tilt=-.04,eyes='L',brow=1.5,mouth='s' if u>d*.5 else 't',look=(-.35,.05),t=t); teinte(c,(.92,.86,.95)); glow(c,60,700,800,(1,.7,.4),.42)
def p8(c,u,d,t):
    cr=mt(8,"offert")-T(8)-.2; o=ez((u-.35)/.4); cam(c,1.08+.12*ez(u/d),540,1130); interieur(c,t,o); q=ez((u-cr)/.6)
    def cro(c): pain(c,18,6,1.0,2); [cu(c,[(X+8*sin(t*3+X),-70-30*((t*.7+j*.5)%1)),(X-8,-110-40*((t*.7+j*.5)%1)),(X+8,-150-40*((t*.7+j*.5)%1))],7,(1,1,1),.5*(1-(t*.7+j*.5)%1)) for j,X in enumerate((0,34))]
    teinte(c,mix((.42,.44,.72),(.92,.80,.76),o)); glow(c,800,1170,620,(1,.5,.18),.5*o); fig(c,360,1640,1.12,DAME,(-30,-226),(40+60*q,-226-24*q),tilt=.04,eyes='^' if q>.5 else 'o',brow=.4,mouth='S' if q>.5 else 's',look=(.7,-.1),t=t,assis=0); fig(c,770,1640,1.18,GUS,(-60-88*q,-196-44*q),(80,-170),tilt=-.05,eyes='^' if q>.7 else 'o',brow=.3,mouth='s',look=(-.8,.1),t=t,obj=(0,cro) if u>cr-.1 else None)
    teinte(c,mix((.62,.64,.86),(1,.93,.86),o)); glow(c,540,900,900,(1,.62,.3),.13*o)
def p9(c,u,d,t): cam(c,1.42-.36*ez(u/d),540,1150-150*ez(u/d)); ville(c,t,ez((u-.5)/(d-.7))); neige(c,t,80,120,(3,8)); teinte(c,mix((.80,.82,1),(1,.95,.98),ez(u/d)))
def cle(c,k,t,gr=1):
    c.save(); c.scale(k,k); o=hx("E3AE3E"); o2=hx("A8741E")
    for dx,q in((5,o2),(0,o)): 
        c.arc(-150+dx,dx,70,0,2*pi); c.set_line_width(34); src(c,q); c.stroke(); ln(c,[(-78+dx,dx),(210+dx,dx)],50,q); ln(c,[(170+dx,dx),(170+dx,74+dx)],30,q); ln(c,[(112+dx,dx),(112+dx,56+dx)],26,q)
    txt(c,"GUS",26,17,46,hx("5E3A0C")); q=(t*.55)%1; ln(c,[(-70+260*q,-22),(-60+260*q,22)],9,(1,1,1),.55); c.restore()
def p10(c,u,d,t):
    s=mt(10,"clé")-T(10)-.35; k=ez((u-s)/.55); cam(c,1.05+.10*ez(u/d),540,1080); interieur(c,t,1); teinte(c,(.80,.76,.84)); glow(c,800,1150,700,(1,.55,.2),.4)
    sh(c,[(180,2100),(150,1500),(210,1180),(540,1130),(870,1180),(930,1500),(900,2100)],hx("E6D3B0")); el(c,540,1190,330,74,hx("B79E78")); el(c,540,1204,306,60,hx("FFFDF6")); 
    a=0 if u>s else 1; y=1190-300*k+(18*sin(u*7) if a else 0); 
    c.save(); c.rectangle(-200,-300,1600,1515); c.clip(); ln(c,[(900,700),(590,y+30)],96,GUS['haut']); ln(c,[(660,y-70),(575,y)],62,PEAU)
    if k>0: c.save(); c.translate(500,y+30+40); c.rotate(-.12+.05*sin(t*3)); cle(c,1.35,t); c.restore(); [el(c,560-i*20,y+18+i*8,30,24,PEAU) for i in range(2)]
    c.restore(); sh(c,[(180,2100),(158,1500),(214,1210),(330,1258),(540,1274),(750,1258),(866,1210),(922,1500),(900,2100)],hx("F0E0C2")); txt(c,"FARINE",540,1680,130,hx("B5503C"))
    for i in range(40): q=(u*.6+rn(i,1))%1; el(c,540+(rn(i,2)-.5)*560,1200-420*q*rn(i,3),6,6,(1,1,1),.75*(1-q)*(.3+.7*(u>s-.2)))
    glow(c,500,y+60,420,(1,.75,.3),.5*k)
def p11(c,u,d,t):
    cam(c,1+.06*u); gv(c,-200,2200,[(0,hx("120E22")),(1,hx("2C1E38"))]); glow(c,540,930,760,(1,.62,.25),.75); [el(c,rn(i,1)*1080,(rn(i,2)*1920-t*40)%1920,3+3*rn(i,3),3+3*rn(i,3),hx("FFDCA0"),.55*rn(i,4)) for i in range(50)]
    c.save(); c.translate(548,960); c.rotate(-.14+.03*sin(t*2)); cle(c,1.7,t); c.restore(); c.save(); e=ez(u/.35); txt(c,"Elle ouvre quoi, cette clé ?",540,640,66,(1,1,1),a=e); c.restore()
g7b=mt(7,"chaque")-.12; g7c=mt(7,"moins")-.35
PL=[(0,p1),(T(2)-.1,p2a),(mt(2,"faire")-.35,p2b),(mt(2,"ville")-.35,p2c),(T(3)-.1,p3),(T(4)-.1,p4),(T(5)-.1,p5),(T(6)-.1,p6),(T(7)-.1,p7a),(g7b,p7b),(g7c,p7c),(T(8)-.1,p8),(T(9)-.1,p9),(T(10)-.1,p10),(T(11)-.1,p11),(DUR,None)]
G=[]
for L in MO:
    ch=[]
    for x,a,b in L:
        if x in('»','?','!',':','«') and ch: ch[-1]=(ch[-1][0]+' '+x,ch[-1][1],b); continue
        if ch and (len(ch)>=4 or sum(len(z[0])+1 for z in ch)+len(x)>19 or ch[-1][0][-1] in '.?:'): G.append(ch); ch=[]
        ch.append((x,a,b))
    if ch: G.append(ch)
def sous(c,t):
    cur=None
    for g in G:
        if g[0][1]-.06<=t: cur=g
    if not cur or t>cur[-1][2]+.4: return
    c.select_font_face("Poppins",0,1); size=78; c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+20*(len(ws)-1)
    if tot>940: size*=940/tot; c.set_font_size(size); ws=[c.text_extents(w)[4] for w,_,_ in cur]; tot=sum(ws)+20*(len(ws)-1)
    x=540-tot/2; c.set_line_join(1)
    for (w,a,b),l in zip(cur,ws):
        on=t>=a-.04; c.move_to(x,1452); c.text_path(w); src(c,(.05,.04,.12),.85); c.set_line_width(22); c.stroke_preserve(); src(c,OCRE if on and t<b+.05 else (1,1,1)); c.fill(); x+=l+20
VIG=K.ImageSurface(K.FORMAT_ARGB32,W,H); _c=K.Context(VIG); _g=K.RadialGradient(540,960,620,540,960,1240); _g.add_color_stop_rgba(0,0,0,.05,0); _g.add_color_stop_rgba(1,0,0,.05,.55); _c.set_source(_g); _c.paint()
def image(s,t):
    i=max(j for j in range(len(PL)-1) if PL[j][0]<=t or j==0); a,f=PL[i]; c=K.Context(s); c.set_line_cap(1); c.set_line_join(1); c.save(); f(c,t-a,PL[i+1][0]-a,t); c.restore(); c.set_source_surface(VIG,0,0); c.paint(); sous(c,t); 
    q=max(0,1-t/.15,(t-DUR+.25)/.25); 
    if q>0 and t>1: src(c,(0,0,0),min(1,q)); c.paint()
    s.flush(); return s.get_data()
S_=K.ImageSurface(K.FORMAT_RGB24,W,H)
if sys.argv[1]=="p":
    import cv2; L=[]
    ts=[float(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else [a+(b-a)*q for (a,_),(b,_) in zip(PL,PL[1:]) for q in((.25,.85))]
    for t in ts: L.append(cv2.resize(np.frombuffer(image(S_,t),np.uint8).reshape(H,W,4)[:,:,:3],None,fx=float(sys.argv[2]),fy=float(sys.argv[2]),interpolation=cv2.INTER_AREA))
    n=min(10,len(L)); L+=[np.zeros_like(L[0])]*(-len(L)%n); cv2.imwrite("planche.png",np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))

else:
    import musique; SR=48000; N=int(DUR*SR); x=np.zeros(N); v,sr=sf.read("voix/01.wav"); vv=np.interp(np.arange(int(len(v)*SR/sr))*sr/SR,np.arange(len(v)),v)[:N]
    R=np.random.default_rng(4)
    def bruit(n,k): return np.convolve(R.normal(0,1,n),np.ones(k)/k,'same')*k**.5
    def pose_(t,w,g=1): a=int(t*SR); w=w[:max(0,N-a)]; x[a:a+len(w)]+=w*g
    mu=musique.jouer(PH,FIN,DUR+.4,'tendre',9,int(os.environ.get("GR","12")),"/tmp/mup.wav")[:N]; mu=mu/np.abs(mu).max(); env=np.interp(np.arange(N)/SR,[0,T(4)-.3,T(4),T(5),T(5)+.4,T(7),g7b,T(8),T(8)+.4,DUR-.8,DUR],[.17,.17,.07,.05,.03,.08,.13,.13,.20,.22,0]); x[:len(mu)]+=mu*env[:len(mu)]
    tt=np.arange(N)/SR; ext=np.zeros(N)
    for a,b,g in((0,T(2),1),(T(4),T(8),.8),(T(9),T(10),.5)): ext+=g*np.clip((tt-a)*3,0,1)*np.clip((b-tt)*3,0,1)
    x+=bruit(N,90)*ext*(.012+.007*np.sin(tt*1.3))
    fe=np.clip((tt-T(8)-.3)*3,0,1)*np.clip((T(9)-tt)*3,0,1)+np.clip((tt-mt(2,"faire")+.3)*4,0,1)*np.clip((mt(2,"ville")-.3-tt)*4,0,1); cr=np.zeros(N); cr[R.integers(0,N,int(DUR*22))]=R.uniform(.2,1,int(DUR*22)); x+=np.convolve(cr,np.exp(-np.arange(300)/50)*R.normal(0,1,300),'same')*fe*.07
    q=np.arange(int(.16*SR))/SR; coup=(np.sin(2*pi*210*q)+.6*np.sin(2*pi*430*q)+.4*np.sin(2*pi*1150*q)*np.exp(-q*60))*np.exp(-q*42)
    k5=mt(5,"frapp")-.1; [pose_(k5+d,coup,.34) for d in(.02,.36,.70)]
    pose_(mt(1,"fermer")-.02,coup[::2],.18)
    q=np.arange(int(.62*SR))/SR; pose_(T(2)+.33,(np.sin(2*pi*1900*q)+.6*np.sin(2*pi*2540*q))*(np.sin(2*pi*22*q)>0)*np.minimum(1,(.62-q)*8),.028)
    q=np.arange(int(1.6*SR))/SR; clo=lambda f:np.sin(2*pi*f*q)*np.exp(-q*3.2)+.4*np.sin(2*pi*2.76*f*q)*np.exp(-q*7)
    for t_,F in((mt(7,"s'allume")-.1,(784,988,1175)),(mt(10,"clé")-.3,(1175,1568)),(T(11),(988,1318))): [pose_(t_+i*.09,clo(f),.05) for i,f in enumerate(F)]
    x[:len(vv)]+=vv*.95; sf.write("/tmp/pil.wav",(np.tanh(x*1.02)*.97).astype('f4'),SR)
    if sys.argv[1]=="son": sys.exit()
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r","30","-i","-","-i","/tmp/pil.wav","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709","-c:a","aac","-b:a","192k","-af","loudnorm=I=-15:TP=-1.5","-ar","48000","-movflags","+faststart","-shortest","tmp.mp4"],stdin=subprocess.PIPE)
    for f in range(int(DUR*30)): p.stdin.write(image(S_,f/30))
    p.stdin.close(); assert p.wait()==0; os.replace("tmp.mp4","pilote.mp4"); print(DUR,"ok")
