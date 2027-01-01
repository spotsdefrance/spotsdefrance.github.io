# épisodes 58 à 60 : le passeur à la toque, la voix du téléphone, l'horloge en retard
PASS=dict(haut=hx("E3A93A"),bas=hx("3A4660"),peau=hx("E0A57E"),chev=hx("7E7A80"),chau=hx("2A2226"),barbe=1,coupe=1,manteau=1)
PAST={**PASS,'toque':1}; PASC={**PASS,'casq':hx("33507A")}
SOL=dict(haut=hx("C9573F"),bas=hx("C9573F"),peau=hx("A86B45"),chev=hx("CFCAD8"),chau=hx("3A2A3E"),chignon=1,robe=1,manteau=1,ech=hx("F2B93B"))
SAMI={**GOSSE,'sock':0}
GN={**GUSV,'manteau':1,'bonnet':None,'ech':hx("6FBFB0")}
GB={**GUSV,'ech':hx("6FBFB0")}
def coeur_(c,x,y,k,a=1,col="F0708A"): c.save(); c.translate(x,y); c.scale(k,k); sh(c,[(0,70),(-90,-10),(-70,-70),(-22,-66),(0,-34),(22,-66),(70,-70),(90,-10)],hx(col),a); c.restore()
def portrait(c,x,y,p,k=1,**z):
    """photo encadrée au mur"""
    c.save(); c.translate(x,y); c.scale(k,k); box(c,-170,-210,340,420,hx("5E3A2A"),14); box(c,-146,-186,292,372,hx("E8CFA0"),6); c.save(); c.rectangle(-146,-186,292,372); c.clip(); fig(c,0,470,1.15,p,(-90,-190),(90,-190),eyes='^',brow=.3,mouth='s',t=1.1,**z); c.set_operator(K.OPERATOR_MULTIPLY); c.set_source_rgb(.98,.86,.66); c.paint(); c.restore(); c.restore()
def telcad(c,x,y,k=1,dec=0,sonne=0,t=0,a=0):
    """vieux téléphone à cadran ; dec : combiné décroché ; sonne : il tremble ; a : angle du cadran"""
    c.save(); c.translate(x,y); c.scale(k,k); c.rotate(.03*sin(t*60)*sonne); R=hx("C9402F"); D=hx("8E2B22"); sh(c,[(-130,0),(-118,-70),(-70,-132),(70,-132),(118,-70),(130,0),(0,6)],R); [box(c,s*58-14,-160,28,40,D,6) for s in(-1,1)]; el(c,0,-58,58,54,hx("F6EBD8")); c.save(); c.translate(0,-58); c.rotate(a); [el(c,40*cos(q*.56-2.2),37*sin(q*.56-2.2),8,8,hx("5E3A2A")) for q in range(10)]; c.restore(); el(c,0,-58,18,17,D)
    if not dec: c.translate(0,-10*sonne*abs(sin(t*40))); combi(c,0,-172,1,0)
    c.restore()
def combi(c,x,y,k=1,rot=0,col="C9402F"):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); cu(c,[(-92,10),(-56,-22),(0,-32),(56,-22),(92,10)],34,hx(col)); [el(c,s*96,20,36,26,mix(hx(col),(0,0,0),.25)) for s in(-1,1)]; c.restore()
def cmain(c): combi(c,-6,-34,.86,-1.25)
def fil(c,P,t=0,w=7):
    """fil torsadé du téléphone"""
    Q=[]; n=60
    for i in range(n+1):
        q=i/n*(len(P)-1); j=min(int(q),len(P)-2); f=q-j; x=P[j][0]+(P[j+1][0]-P[j][0])*f; y=P[j][1]+(P[j+1][1]-P[j][1])*f; Q.append((x+9*cos(i*1.57),y+9*sin(i*1.57)+40*sin(pi*i/n)))
    cu(c,Q,w,hx("2A2226"))
def ondes(c,x,y,t,a=1,r0=90): [(c.arc(x,y,r0+((t*.9+i/3)%1)*230,0,2*pi),c.set_line_width(9),src(c,hx("FFD27A"),a*(1-((t*.9+i/3)%1))),c.stroke()) for i in range(3)]
def nuitint(c,t,h=3.0,feu=0):
    interieur(c,t,feu,0,h); teinte(c,(.46,.46,.78)); glow(c,262,820,520,(.55,.68,1),.35)
def eng(c,x,y,r,n,a,col,trou=.3):
    c.save(); c.translate(x,y); c.rotate(a); m=hx(col); [(c.save(),c.rotate(i*2*pi/n),box(c,-r*.16,-r*1.16,r*.32,r*.4,m,r*.05),c.restore()) for i in range(n)]; el(c,0,0,r,r,m); el(c,0,0,r*.80,r*.80,mix(m,(0,0,0),.22)); [ln(c,[(0,0),(r*.84*cos(j*pi/2.5),r*.84*sin(j*pi/2.5))],r*.16,m) for j in range(5)]; el(c,0,0,r*trou,r*trou,m); el(c,0,0,r*.1,r*.1,hx("2A2024")); c.restore()
def dosh(c,x,y,r,t,h,jour=0,a=1):
    """le cadran vu de l'intérieur, éclairé par la lune ou le matin"""
    q=hx("FFE3A8") if jour else hx("BFD0F6"); el(c,x,y,r+30,r+30,hx("2A2024")); el(c,x,y,r,r,q); [(c.save(),c.translate(x,y),c.rotate(i*pi/6),box(c,-r*.022,-r*.94,r*.044,r*.16,hx("4A3A48"),4),c.restore()) for i in range(12)]
    A=-(h/12*2*pi)-pi/2; B=-((h%1)*2*pi)-pi/2; ln(c,[(x,y),(x+r*.5*cos(A),y+r*.5*sin(A))],r*.07,hx("4A3A48")); ln(c,[(x,y),(x+r*.8*cos(B),y+r*.8*sin(B))],r*.045,hx("4A3A48")); el(c,x,y,r*.08,r*.08,hx("4A3A48"))
def meca(c,t,h=3.0,jour=0,tele_=1):
    """la salle des engrenages, en haut de la tour"""
    gv(c,-300,1480,[(0,hx("2E2440")),(1,hx("6A4A4A"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("8A625A"),8,.28) for i in range(11) for j in range(-1,15) if rn(i*31+j,18)<.45]
    dosh(c,540,620,310,t,h,jour); glow(c,540,620,760,(1,.82,.5) if jour else (.6,.72,1),.30)
    eng(c,110,930,150,14,t*.5,"C99A3A"); eng(c,330,1060,92,9,-t*.8-.15,"A8743E"); eng(c,960,990,170,16,-t*.45,"B98440"); eng(c,770,1110,86,8,t*.9,"D9B25E"); eng(c,40,420,100,10,-t*.7,"8E6A44"); eng(c,1040,520,120,12,t*.6,"8E6A44")
    box(c,-300,1190,1700,26,hx("4A3028"),4); gv(c,1480,2300,[(0,hx("5A3E3A")),(1,hx("2A1E26"))]); [ln(c,[(x,1484),(x+(x-540)*1.1,2300)],5,hx("3A2828"),.7) for x in range(-300,1500,170)]
    if tele_: box(c,70,1330,230,22,hx("7E5434"),6); [box(c,x,1350,18,170,hx("5E3D28")) for x in(90,262)]; telcad(c,185,1330,.62)
def tour(c,t,h=3.0,lum=0,jour=0,x=540,k=1):
    """la tour de l'horloge au milieu du village ; lum : la petite fenêtre du haut"""
    c.save(); c.translate(x,1480); c.scale(k,k); c.translate(0,0); m=mix(hx("5A4A72"),hx("C9A08A"),jour); box(c,-170,-1020,340,1020,m); box(c,80,-1020,90,1020,(0,0,0),0,.12); [box(c,-170+rn(i,61)*280,-960+rn(i,62)*900,54,24,mix(m,(0,0,0),.12),4) for i in range(26)]
    box(c,-200,-1040,400,34,hx("3A3152"),6); box(c,-140,-1230,280,194,m); [box(c,s*126-14,-1230,28,194,mix(m,(0,0,0),.15)) for s in(-1,1)]; box(c,-54,-1196,108,150,mix(hx("1C2348"),hx("FFD98A"),lum),50); ln(c,[(0,-1196),(0,-1046)],6,hx("3A3152")); c.move_to(-190,-1226); c.line_to(0,-1480); c.line_to(190,-1226); c.close_path(); src(c,mix(hx("2B2748"),hx("8A4E4A"),jour)); c.fill(); ln(c,[(-186,-1230),(0,-1478),(186,-1230)],18,hx("E8ECFA")); horloge(c,0,-830,128,h); box(c,-50,-190,100,190,hx("3A2A3A"),50); lum and glow(c,0,-1120,620,(1,.74,.34),.9*lum); c.restore()
def village(c,t,h=3.0,lum=0,jour=0,k=1):
    ciel(c,jour); not jour and el(c,230,330,76,76,hx("FFF3D0")); [maison(c,x,w,hh,i,1480) for i,(x,w,hh) in enumerate(((-240,250,700),(-10,230,560),(850,250,620),(1080,260,760)))]; [fen(c,x,1480-y,56,80,0) for x,y in((50,420),(130,420),(900,480),(1000,480),(950,300))]; tour(c,t,h,lum,jour,540,k); [maison(c,x,w,hh,i+2,1480) for i,(x,w,hh) in enumerate(((190,190,330),(720,200,360)))]; [fen(c,x,1480-y,46,64,0) for x,y in((230,250),(310,250),(770,270),(850,270))]; gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))])
# ---------- 58
def jetee(c,t,jour=0):
    """la jetée vue de côté, l'eau à droite"""
    ciel(c,jour); not jour and el(c,800,380,86,86,hx("FFF3D0")); sh(c,[(560,1100),(660,1050),(800,1030),(930,1056),(1010,1100)],hx("3E5A56")); maisonnette(c,790,1046,.36,1,t); eau(c,t,1096,mix(hx("35457E"),hx("9CC4DC"),jour),mix(hx("141B3E"),hx("4E86AE"),jour)); [ln(c,[(800-w,1130+i*46),(800+w,1130+i*46)],8,(1,.95,.8),.3) for i,w in enumerate((60,86,54,96))]
def planches(c): [box(c,x,1480,34,500,hx("3A2A38")) for x in(-40,180,400,600)]; box(c,-300,1440,960,54,hx("6E4E4A"),8); [ln(c,[(x,1444),(x,1490)],4,hx("4A3234")) for x in range(-280,660,62)]
def barque(c,x,y,t,p,av_=0,**z):
    y=y+12*sin(t*2); r=40*sin(t*3)*(1-av_); z={**dict(eyes='o',brow=.5,mouth='m',look=(.8,0)),**z}; fig(c,x,y+130,1.06,p,(-150+r,-250),(110,-250),t=t,**z); pain(c,x+170,y+16,1.0,1,.5); sh(c,[(x-290,y-20),(x+330,y-30),(x+230,y+130),(x-190,y+130)],hx("35607E")); ln(c,[(x-288,y-18),(x+326,y-28)],20,hx("E9D3AE")); ln(c,[(x-150+r,y-130),(x-300+r*1.7,y+190)],14,hx("C99A64")); box(c,x+262,y-150,10,130,hx("2A2024")); el(c,x+267,y-170,30,38,hx("FFD98A")); glow(c,x+267,y-170,480,(1,.72,.34),.6)
def toqs(c,k=1,rot=0,inte=0):
    c.save(); c.rotate(rot); c.scale(k,k); w=hx("F4ECDC"); [el(c,X,Y,R,R*.86,w) for X,Y,R in((-54,-96,50),(0,-116,60),(54,-96,50))]; box(c,-76,-78,152,58,w,12); [ln(c,[(X,-42),(X,-74)],4,hx("CFC4B0")) for X in(-40,0,40)]; box(c,-80,-38,160,24,hx("E0D3BC"),8); c.restore()
def notes(c,x,y,t,n=3): [(el(c,x+i*80+20*sin(t*2+i),y-60*i-30*sin(t*3+i),20,15,hx("FFD27A"),1,-.3),ln(c,[(x+i*80+18+20*sin(t*2+i),y-60*i-30*sin(t*3+i)),(x+i*80+18+20*sin(t*2+i),y-60*i-88-30*sin(t*3+i)),(x+i*80+46+20*sin(t*2+i),y-60*i-70-30*sin(t*3+i))],7,hx("FFD27A"))) for i in range(n)]
def larmes(c,x,y,t,e=88,k=1): [el(c,x+s*e,y+240*k*((t*.6+.3*s)%1),11*k,17*k,hx("BFE3FF"),.95*(1-((t*.6+.3*s)%1))) for s in(-1,1)]
def s58():
    def chez(c,t):
        gv(c,-300,1480,[(0,hx("3E5A6E")),(1,hx("8A7A72"))]); [ln(c,[(x,-300),(x,1480)],5,hx("2E4658"),.5) for x in range(-100,1300,120)]; gv(c,1480,2300,[(0,hx("6E4E42")),(1,hx("382830"))])
    def mort(c,u,d,t):
        k=ez((u-.25)/.5); cam(c,1.05+.09*ez(u/d),540,1020); chez(c,t); portrait(c,285,830,GP,1.25); ln(c,[(100,560),(470,1100)],0.1,(0,0,0)); sh(c,[(390,566),(440,566),(500,640),(500,690)],hx("2A2226")); fig(c,760,1830,1.72,{**PASS,'toque':1} if k>.5 else PASS,(-96,-505 if u<d*.55 else -190),(96,-505 if u<d*.55 else -190),eyes='o' if u<d*.5 else '^',brow=.6,mouth='m' if u<d*.5 else 's',look=(-.7,-.1),t=t); k<=.5 and (c.save(),c.translate(760,830-240*(1-2*k)),toqs(c,1.72),c.restore()); glow(c,860,480,800,(1,.76,.4),.35)
    def rame(c,u,d,t):
        cam(c,1.05+.05*ez(u/d),540,1150); jetee(c,t); barque(c,210+150*ez(u/d),1480,t,PAST,brow=.9); eau(c,t+3,1640,hx("26346A"),hx("10163A"),5); teinte(c,(.84,.84,1))
    def pose(c,u,d,t):
        q=ez((u-.1)/.5); r=ez((u-d*.62)/(d*.5)); cam(c,1.08,540,1230); porteb(c,t,0,.5); sacp(c,580,1590-70*(1-q),1.25,None,1); fig(c,310-300*r,1720,1.12,PAST,(-90,-190),(200-110*r,-160),eyes='s',brow=1.3,mouth='t',look=(.7*(1-r)-.6*r,.6),lean=.14*(1-r),t=t,pas=t*7 if r>.02 else None); teinte(c,(.62,.64,.92)); glow(c,190,800,640,(1,.74,.36),.55)
    def att(c,u,d,t):
        cam(c,1.05+.07*ez(u/d),480,1180); jetee(c,t); barque(c,930-120*ez(u/d),1560,t,PAST,1,eyes='O',brow=1,mouth='o',look=(-.8,-.2)); eau(c,t+3,1700,hx("26346A"),hx("10163A"),5); planches(c); fig(c,270,1446,1.05,GB,(-90,-190),(80,-250),eyes='o',brow=.3,mouth='m',look=(.8,.1),t=t,obj=(1,lambda c:(box(c,-4,0,8,40,hx("20181C")),el(c,0,76,30,38,hx("FFD98A"))))); neige(c,t,50,100); teinte(c,(.80,.80,1)); glow(c,355,1270,480,(1,.72,.34),.55)
    def toqp(c,u,d,t):
        cam(c,1+.08*u/d); flou(c,t,hx("151C44"),hx("4B5596")); fig(c,760,2050,2.0,PAST,(-60,-150),(60,-150),eyes='O',brow=1,mouth='m',look=(-.7,0),t=t); fig(c,190,2060,1.9,GB,(-60,-150),(190,-470),eyes='o',brow=.4,mouth='p',look=(.9,-.2),t=t); neige(c,t,50,110,(4,9),.7); glow(c,60,900,800,(1,.66,.32),.45)
    def yeux(c,u,d,t):
        gp(PAST,'s' if u>.4 else 'o',1.5,'p',(-.1,.8*ez(u/.6)),1)(c,u,d,t)
    def jadis(c,u,d,t):
        cam(c,1.02+.06*ez(u/d),540,1150); rue(c,t,0,.35); [ln(c,[(672,1082),(828,1382)],1,(0,0,0),0)]; box(c,655,1150,190,90,hx("F6EBD8"),6); txt(c,"Fermé",750,1210,52,hx("3B3150")); sh(c,[(800,1120),(880,1180),(868,1196),(790,1140)],hx("1A1626")); fig(c,360,1660,1.14,PASC,(-20,-255),(60,-250),eyes='L',brow=1.5,mouth='t',look=(.8,-.1),t=t,obj=(1,lambda c:lettre(c,.5))); neige(c,t,80,120); teinte(c,(.86,.74,.62)); glow(c,540,700,900,(1,.8,.5),.12)
    def poing(c,u,d,t):
        a=ez(u/.5); b=ez((u-d*.45)/.5); cam(c,1.12+.05*ez(u/d),540,1200); porteb(c,t,0,.4); fig(c,430,1710,1.16,PASC,(-90,-190),(130,-250-170*a+150*b),eyes='L' if b<.5 else '-',brow=1.6,mouth='t',look=(.7,.1+.6*b),tilt=.06*b,t=t); teinte(c,(.80,.68,.60)); larmes(c,466,1250,t,34,.5) if b>.3 else None; glow(c,190,800,600,(1,.74,.36),.4)
    def place(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1000); flou(c,t,hx("2A2440"),hx("7A5A52")); c.save(); c.translate(540,830); toqs(c,2.5,.04*sin(t*2)); c.restore(); pain(c,540,1210,3.0,0); [(ln(c,[(540+s*640,1800),(540+s*330,1230)],150,PASS['haut']),el(c,540+s*232,1170,80,74,PASS['peau'])) for s in(-1,1)]; glow(c,540,900,760,(1,.74,.36),.25)
    def bras_(c,u,d,t):
        cam(c,1.06+.05*ez(u/d),540,1200); ciel(c); el(c,800,380,86,86,hx("FFF3D0")); eau(c,t,1120,hx("35457E"),hx("141B3E")); box(c,-300,1480,1700,900,hx("6E4E4A")); [ln(c,[((x*130-u*260)%1700-300,1484),((x*130-u*260)%1700-340,2300)],6,hx("4A3234")) for x in range(14)]; fig(c,690,1660,1.14,PAST,(-90,-190),(90,-190),eyes='L',brow=1.3,mouth='m',look=(.5,.2),t=t,pas=t*6); fig(c,390,1670,1.12,GB,(-90,-190),(190,-240),eyes='^',brow=.5,mouth='s',look=(.6,0),t=t,pas=t*6+1); neige(c,t,90,140); teinte(c,(.72,.72,.98)); glow(c,540,1200,700,(1,.72,.36),.3)
    def toctoc(c,u,d,t):
        k=max(0,sin(t*16)) if (u%1.3)<.6 else 0; cam(c,1.10+.04*ez(u/d),540,1200); porteb(c,t,0,.9); fig(c,265,1710,1.10,GB,(-90,-190),(150+14*k,-400),eyes='o',brow=.5,mouth='s',look=(.8,0),t=t); fig(c,830,1710,1.14,PAST,(-60,-200),(60,-200),eyes='O',brow=1.5,mouth='t',look=(-.8,0),tilt=.02*sin(t*14),t=t); teinte(c,(.66,.66,.94)); glow(c,190,800,640,(1,.74,.36),.55)
    def ouvre(c,u,d,t):
        o=ez((u+.1)/.7); cam(c,1.07+.05*ez(u/d),540,1190); porteb(c,t,0,1,o); c.save(); c.rectangle(330+420*(1-.86*o),672,420*.86*o,870); c.clip(); c.save(); c.translate(180,300); c.scale(.75,.75); rayons(c); c.restore(); fig(c,580,1550,1.08,ISA,(-90,-190),(70,-250),eyes='O' if u<d*.5 else 'o',brow=.9,mouth='o' if u<d*.5 else 's',look=(.7,-.35),t=t); c.restore(); fig(c,900,1740,1.16,PAST,(-50,-200),(50,-200),eyes='L',brow=1.6,mouth='t',look=(-.8,.1),t=t); teinte(c,mix((.60,.62,.92),(.92,.84,.86),o)); glow(c,540,1500,560,(1,.72,.34),.25*o)
    def isa(c,u,d,t): gp(ISA,'^' if u<.9 else 'o',.6,'s' if t<mt(6,"je")-.1 else 'p',(.3,0),1,("4A3038","C98A5A"),0)(c,u,d,t)
    def chante(c,u,d,t):
        cam(c,1.06+.05*ez(u/d),500,1150); jetee(c,t,.55); barque(c,360,1500,t,GP,eyes='^',brow=.2,mouth='S',look=(0,-.3),tilt=.08*sin(t*5)); eau(c,t+3,1660,hx("5E86B0"),hx("2A4A78"),5); notes(c,560,1010,t); teinte(c,(1,.88,.70)); glow(c,540,900,900,(1,.8,.45),.2)
    def pleur(c,u,d,t):
        cam(c,1.10+.10*ez(u/d),540,1200); porteb(c,t,0,.7); fig(c,540,1710,1.20,PAST,(-70,-205),(70,-205),eyes='L',brow=1.7,mouth='t',look=(0,.6),tilt=.03*sin(t*9),t=t); sacp(c,540,1560,1.05,None,1); larmes(c,540,1245,t,42,.55); pluie(c,t,60); teinte(c,(.62,.66,.94)); glow(c,540,1545,500,(1,.76,.36),.5)
    def lec1(c,u,d,t):
        cam(c,1.04+.08*ez(u/d),540,1120); cuisine(c,t); portrait(c,810,760,{**DAME,'haut':hx("6E8A6A")},.72); fig(c,400,1640,1.14,FEMME,(-20,-262),(90,-275+12*sin(t*5)),eyes='^' if u>d*.45 else 'L',brow=.8,mouth='s',look=(.7,-.5 if u<d*.5 else .2),t=t,obj=(1,lambda c:cuil(c,.8))); box(c,130,1352,820,36,hx("9A6A40"),12); [box(c,x,1386,26,290,hx("7E5434"),6) for x in(180,870)]; c.save(); c.translate(560,1318); marmite(c,t,.95); c.restore(); teinte(c,(1,.92,.86)); glow(c,810,760,460,(1,.78,.42),.5)
    def lec2(c,u,d,t):
        cam(c,1.04+.08*ez(u/d),540,1140); gv(c,-300,1480,[(0,hx("6A5A86")),(1,hx("C98F7A"))]); gv(c,1480,2300,[(0,hx("7A5A58")),(1,hx("3A2A3E"))]); portrait(c,300,770,{**VIEUX,'casq':0,'chev':hx("B9B4B8")},.78); banc(c,560,1560,620); a=10*sin(t*9); fig(c,610,1650,1.14,{**GARS,'chev':hx("4A3428")},(-110,-190+a),(150,-300),assis=1,eyes='^',brow=.3,mouth='S',look=(-.5,-.3),tilt=.05*sin(t*4),t=t); c.save(); c.translate(600,1470); c.rotate(-.1); guitare(c); c.restore(); el(c,508,1478+a,26,26,PEAU); notes(c,720,1050,t,3); teinte(c,(1,.92,.88)); glow(c,300,770,480,(1,.78,.42),.5)
    def doubl(c,u,d,t):
        q=ez((t-mt(8,"numéro")+.3)/.7); cam(c,1.0+.14*ez(u/d),540,960); table_(c); c.save(); c.translate(540,960); c.rotate(-.05); [el(c,X,Y,R,R*.9,hx("E6DCC8")) for X,Y,R in((-250,-250,230),(0,-330,270),(250,-250,230))]; box(c,-400,-210,800,560,hx("F4ECDC"),60); box(c,-340,-150,680,440,hx("D9CBB0"),40); box(c,-290,-90,580,300,hx("F2B93B"),10); [ln(c,[(-280+i*40,y),(-262+i*40,y)],6,hx("C9402F")) for i in range(15) for y in(-78,198)]; [ln(c,[(x,-66+i*38),(x,-50+i*38)],6,hx("C9402F")) for i in range(7) for x in(-278,278)]; ecrit(c,["La nuit :","01 99 00 30 12"],14,72,k=q,pas=104); c.restore(); [(ln(c,[(540+s*700,1900),(540+s*420,1320)],150,mix(GUSV['haut'],(0,0,0),.1)),el(c,540+s*372,1250,84,78,PEAU)) for s in(-1,1)]; glow(c,540,760,800,(1,.78,.42),.25)
    def num(c,u,d,t):
        cam(c,1.05+.07*ez(u/d),540,1180); nuitint(c,t,3.0,0); fig(c,330,1650,1.14,GN,(-90,-190),(195,-300),eyes='o',brow=.6,mouth='m',look=(.8,.3),t=t); box(c,480,1352,470,36,hx("7E5434"),10); [box(c,x,1386,26,290,hx("5E3D28"),6) for x in(520,890)]; telcad(c,660,1352,1.15,0,0,t,-2.2*abs(sin(u*3))); lanterne(c,860,1290) if 0 else lampe_(c,860,1352,1.1,1,None,t); glow(c,860,1260,640,(1,.72,.34),.8)
    def enfin(c,u,d,t):
        if d<90 or 1: c.save(); cam(c,1.0+.10*ez(min(1,u/max(.1,d))),540,960); flou(c,t,hx("0E0C1E"),hx("2A2440")); fig(c,260,2070,2.0,GN,(-60,-150),(60,-150),eyes='O',brow=1.5,mouth='o' if u<90 else 'm',look=(.9,-.3),t=t); combi(c,745,960,2.3,-1.0); [el(c,745+x,960+y,7,7,hx("3A1410")) for x in(104,124,144) for y in(-172,-150,-196)]; ondes(c,850,790,t,.9,80); k=ez((t-mt(9,"enfin")+.1)/.2); bulle(c,640,420,"Enfin.",k,120); glow(c,850,800,700,(1,.72,.34),.55); c.restore()
    AMB[:]=[('mer',mt(2,"barque")-.4,mt(2,"poser")-.2,2),('mer',T(3)-.2,mt(3,"cette"),1.8),('vent',mt(4,"quand"),mt(4,"alors"),1),('mer',T(5),mt(5,"frappé")-.2,1.4),('mer',mt(6,"chantait")-.4,mt(6,"vous")-.1,1.6),('vent',mt(6,"vous")-.1,T(7),1.2),('feu',T(7),T(8),.7),('tic',T(9)-.2,DUR,.8)]; FX.extend([(.15,'page'),(mt(1,"mort")-.1,'myst'),(mt(2,"poser"),'page'),(mt(5,"frappé")-.1,'toc'),(T(6)-.3,'porte'),(mt(6,"chantait"),'guit'),(mt(7,"continue"),'clo'),(mt(8,"cousu")-.2,'page'),(mt(9,"composé"),'clac'),(mt(9,"décroché")-.9,'tuut'),(mt(9,"décroché")+.1,'clac')]); MUS.update(style='tendre',creux=[(mt(4,"courage")-1.2,mt(4,"alors"),.04),(mt(6,"vous")-.15,T(7)-.1,.04)]); creux(mt(9,"quelqu")-.3)
    return [(0,mort),(mt(2,"prend")-.25,rame),(mt(2,"poser")-.35,pose),(T(3)-.1,att),(mt(3,"cette")-.15,toqp),(T(4)-.1,yeux),(mt(4,"quand")-.15,jadis),(mt(4,"courage")-1.15,poing),(mt(4,"alors")-.1,place),(T(5)-.1,bras_),(mt(5,"frappé")-.35,toctoc),(T(6)-.1,ouvre),(mt(6,"souri")-.3,isa),(mt(6,"lui")-.1,chante),(mt(6,"vous")-.1,pleur),(T(7)-.1,lec1),(mt(7,"comme")-.45,lec2),(T(8)-.1,doubl),(T(9)-.1,num),(mt(9,"quelqu")-.15,sus(1,1.05,enfin,.10)),(T(10)-.1,suite(enfin))]
# ---------- 59
def ampoule(c,x,y,k=1,on=1,a=1): c.save(); c.translate(x,y); c.scale(k,k); el(c,0,-50,62,64,mix(hx("8A8AA0"),hx("FFE08A"),on),a); box(c,-26,6,52,40,hx("9AA0B4"),8,a); [ln(c,[(-24,16+i*12),(24,12+i*12)],4,hx("5E6478"),a) for i in range(3)]; on and [ln(c,[(92*cos(q),-50+92*sin(q)),(122*cos(q),-50+122*sin(q))],10,hx("FFE08A"),a) for q in(-2.9,-2.3,-1.57,-.85,-.25)]; c.restore()
def gribou(c,x,y,r,k,t,col="5A4A7E"):
    """bulle avec un nœud embrouillé (k=1) qui se défait (k=0)"""
    rr(c,x-r*1.35,y-r,r*2.7,r*2,70); src(c,(1,1,1)); c.fill(); c.move_to(x-20,y+r-10); c.line_to(x+10,y+r+60); c.line_to(x+50,y+r-10); c.close_path(); src(c,(1,1,1)); c.fill(); n=90; P=[]
    for i in range(n): q=i/(n-1); a=q*34; X=x+r*.62*cos(a*1.0+t*.5)*sin(a*.37+1); Y=y+r*.62*sin(a*1.3+t*.3)*cos(a*.21); X2=x-r+2*r*q; Y2=y+12*sin(q*9+t*3); P.append((X2+(X-X2)*k,Y2+(Y-Y2)*k))
    cu(c,P,10,hx(col))
def s59():
    def tabt(c,t,dec=1,x=700): box(c,x-220,1352,440,36,hx("7E5434"),10); [box(c,x+q,1386,26,290,hx("5E3D28"),6) for q in(-180,154)]; telcad(c,x-60,1352,1.1,dec,0,t); lampe_(c,x+150,1352,1.1,1,None,t); glow(c,x+150,1260,640,(1,.72,.34),.8)
    def ouvr(c,u,d,t):
        k=ez((t-mt(1,"enfin")+.1)/.18); cam(c,1.05+.10*ez(u/d),540,1060); flou(c,t,hx("0E1230"),hx("3A3A6E")); horloge(c,250,520,150,3.0); fig(c,430,1960,1.95,GN,(-60,-150),(120,-385),eyes='o' if k<.3 else 'O',brow=.5+.9*k,mouth='m' if k<.5 else 'o',look=(.7,0),t=t,obj=(1,cmain)); ondes(c,760,1180,t,.9*k,70); bulle(c,735,800,"Enfin.",k,110); glow(c,1000,1000,800,(1,.72,.34),.5)
    def gt(eyes,brow,m,look,cote=1,**z): return gp(GN,eyes,brow,m,look,cote,("0E1230","4A4274"),0,(1,cmain),hr=(118,-385),y=2070,**z)
    def voix_(L,i,mot,sz=78):
        def f(c,u,d,t): cam(c,1.0+.09*ez(u/d),540,1000); flou(c,t,hx("141026"),hx("3A2E52")); q=.02*sin(t*17); combi(c,540,1250,2.9,-.25+q); fil(c,[(300,1420),(200,1650),(330,1900),(200,2150)],t,11); ondes(c,300,1290,t,.9,90); bulle(c,560,720,L,ez((t-mt(i,mot)+.2)/.25),sz,-1); glow(c,300,1290,700,(1,.72,.34),.55)
        return f
    def racc(c,u,d,t):
        q=.5*ez(u/(d*.8)); cam(c,1.03+.09*ez(u/d),560,1160); nuitint(c,t,3.05); fig(c,360,1650,1.14,GN,(-90,-190),(150+90*q,-390+170*q),eyes='s',brow=1,mouth='m',look=(.7,.5),t=t,obj=(1,lambda c:(c.rotate(.9*q),cmain(c)))); tabt(c,t,1,760)
    def peur(c,u,d,t): gt('L',1.7,'p',(-.1,.5),1)(c,u,d,t)
    def heure(c,u,d,t):
        k=u/d; cam(c,1.0+.08*ez(k),520,1180); nuitint(c,t,3+1.0*k); fig(c,400,1640,1.12,GN,(-90-50*max(0,sin(t*2.6)),-240-60*max(0,sin(t*2.6))),(118,-385),assis=1,eyes=('L','o','-')[int(k*2.99)],brow=1.2-.6*k,mouth='p',look=(.3*sin(t),-.1),tilt=.05*sin(t*1.7),t=t,obj=(1,cmain)); box(c,300,1560,200,90,hx("C9B894"),20); fil(c,[(540,1270),(640,1420),(700,1340)],t); tabt(c,t,1,780)
    def leger(c,u,d,t):
        k=ez(u/(d*.7)); y=1640-230*k-16*sin(t*2); cam(c,1.0,540,1150); interieur(c,t,1,0,4.1); teinte(c,(.72,.66,.90)); el(c,540,1660,150-50*k,18,(0,0,0),.28); fig(c,540,y,1.14,GN,(-170,-290-20*sin(t*3)),(170,-290-20*sin(t*3)),eyes='^',brow=.5,mouth='s',tilt=.06*sin(t*2),t=t); [(c.save(),c.translate(540+(i-2.5)*170,1250-((t*90+i*140)%900)+300),c.rotate(.5*sin(t*2+i)),sh(c,[(0,-50),(16,-10),(8,44),(-8,44),(-16,-10)],(1,1,1),.75),c.restore()) for i in range(6)]; glow(c,540,1150,700,(1,.78,.42),.4)
    def probl(c,u,d,t):
        cam(c,1.0+.07*ez(u/d),540,960); table_(c); c.save(); c.translate(540,900); c.rotate(-.03); papier(c,800,980,lignes=0); ecrit(c,["À régler"],-350,92,hx("C9573F")); [(rr(c,-330,-250+i*190,76,76,10),c.set_line_width(9),src(c,hx("3B3150")),c.stroke()) for i in range(4)]; ecrit(c,["le four","la facture","les nuits","le toit"],-188,80,pas=190,x0=-210); c.restore(); glow(c,800,500,800,(1,.76,.4),.25)
    def lina(c,u,d,t):
        cam(c,1.05+.09*ez(u/d),500,1180); intj(c,t); fig(c,400-90*(1-ez(u/.6)),1680,1.05,{**LINA,'farine':0,'tab':None},(-28,-395),(28,-395) if (u%1.6)<.9 else (70,-200),eyes='L',brow=1.8,mouth='t',look=(0,.5),tilt=.04*sin(t*12),t=t); larmes(c,400-90*(1-ez(u/.6)),1260,t,40,.5); fig(c,840,1650,1.12,GUS,(-90,-190),(90,-190),eyes='O',brow=1.1,mouth='o',look=(-.8,.2),t=t); teinte(c,(.90,.84,.90))
    def solu(c,u,d,t):
        k=ez((t-mt(7,"gardée")+.35)/.45); cam(c,1+.07*u/d); flou(c,t,hx("4A3038"),hx("C98A5A")); fig(c,540,2160,2.25,GUS,(-60,-150),(60,-420+270*k),eyes='o' if k<.5 else 's',brow=.8,mouth='o' if k<.3 else 's',look=(-.5,.1),t=t); ampoule(c,820-60*k,560+1180*k,1.9*(1-.75*k),1-k,1); k<.6 and glow(c,820,470,520,(1,.85,.4),.6*(1-k)); glow(c,80,800,800,(1,.66,.32),.35)
    def assis_(c,u,d,t):
        cam(c,1.05+.09*ez(u/d),540,1220); intj(c,t); banc(c,540,1560,660); fig(c,380,1660,1.0,{**LINA,'farine':0,'tab':None},(-50,-215),(50,-215),assis=1,eyes='L',brow=1.3,mouth='m' if u<d*.6 else 'p',look=(.7,-.2),t=t); fig(c,720,1660,1.12,GUS,(-60,-210),(60,-210),assis=1,eyes='o',brow=.7,mouth='p' if u<d*.9 else 's',look=(-.8,.2),tilt=-.07,t=t); bulle(c,690,800,"Et après ?",ez((t-mt(8,"après")+.3)/.25),92,1); teinte(c,(1,.92,.88)); glow(c,800,1100,700,(1,.7,.34),.35)
    def parc(c,t): ciel(c,.9); champs(c,0,0,.9); gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("9AA6CF"))]); banq(c,540,1600); box(c,160,760,30,760,hx("5E4438")); [el(c,175+x,700+y,r,r*.9,hx("E8ECFA")) for x,y,r in((-90,20,110),(70,0,120),(0,-90,110))]
    A_={**SOEUR,'lun':0}; B_={**GARS,'haut':hx("4E8A72")}
    def conseil(c,u,d,t):
        cam(c,1.06+.05*ez(u/d),540,1180); parc(c,t); fig(c,390,1690,1.06,A_,(-60,-210),(60,-210),assis=1,eyes='L',brow=1.5,mouth='p',look=(.4,.3),t=t); k=ez((u-d*.55)/.5); fig(c,720,1690,1.10,B_,(-120,-300+90*k),(110,-430+220*k),assis=1,eyes='o',brow=.4,mouth='p' if k<.4 else 'm',look=(-.7,0),t=t); gribou(c,330,820,150,1,t); k<.95 and ampoule(c,800,900,1.15,1-k,1-k); teinte(c,(.94,.92,1))
    def bout(c,u,d,t):
        k=1-ez(u/(d*.75)); cam(c,1.10+.06*ez(u/d),540,1170); parc(c,t); fig(c,420,1690,1.06,A_,(-60,-210),(60,-210),assis=1,eyes='L' if k>.35 else '^',brow=1.5-k*.2-(1-k)*.8,mouth='p' if k>.1 else 's',look=(.6,0),t=t); fig(c,700,1690,1.10,B_,(-175,-310),(60,-210),assis=1,eyes='o' if k>.2 else '^',brow=.7,mouth='m' if k>.3 else 's',look=(-.8,0),tilt=-.07+.03*sin(t*3),t=t); gribou(c,430,820,160,k,t); teinte(c,(1,.95,.92)); glow(c,800,600,900,(1,.86,.5),.3*(1-k))
    def rapp(c,u,d,t): gt('o',.6,'p',(.3,-.1),1)(c,u,d,t)
    def leve(c,u,d,t):
        cam(c,1.05+.10*ez(u/d),420,1000); nuitint(c,t,3.0); q=ez(u/.8); fig(c,600,1660,1.18,GN,(-90-60*q,-190-120*q),(118,-385),eyes='O',brow=1,mouth='o',look=(-.9,-.6*q),tilt=-.10*q,t=t,obj=(1,cmain)); glow(c,262,720,620,(.62,.74,1),.4)
    def tourn_(c,u,d,t):
        k=ez((t-mt(12,"lumière")+.25)/.5) if u<90 else 1; z=ez(u/d) if u<90 else 1; c.save(); cam(c,1.0+.32*z,540,960-230*z,540,960); c.save(); c.translate(0,140); village(c,t,2.9,k*(.9+.1*sin(t*7)),0,1); c.restore(); neige(c,t,110,110); teinte(c,(.66,.68,.96)); k and glow(c,540,500,520,(1,.74,.34),.5*k); c.restore()
    AMB[:]=[('tic',0,T(2),.9),('tic',T(5),T(6),.9),('feu',T(6),T(9),.7),('vent',T(9),T(10),.5),('tic',T(10),T(11),.8),('vent',T(12)-.2,DUR,1)]; FX.extend([(.1,'clac'),(mt(1,"voix")-.9,'tuut'),(mt(1,"enfin")-.25,'clac'),(mt(4,"raccrocher")-.1,'clac'),(mt(6,"léger")-.2,'clo'),(T(7)-.1,'porte'),(mt(7,"solution")-.1,'clo'),(mt(8,"assis"),'clac'),(mt(9,"jusqu")-.1,'clo'),(T(10)-.1,'tuut'),(mt(12,"lumière")-.15,'myst')]); MUS.update(style='tendre',creux=[(mt(4,"raccrocher"),T(5)-.1,.04)]); creux(T(11)-.1)
    return [(0,ouvr),(T(2)-.1,gt('o',.8,'p',(.2,.1))),(T(3)-.1,voix_(["Personne ne se","trompe de numéro"],3,"personne",70)),(mt(3,"allez")-.1,voix_("Je vous écoute.",3,"allez",86)),(T(4)-.1,racc),(mt(4,"puis")-.15,peur),(T(5)-.1,heure),(mt(5,"demandait")-.2,voix_("Et après ?",5,"après",110)),(T(6)-.1,probl),(mt(6,"pourtant")-.15,leger),(T(7)-.1,lina),(mt(7,"gus")-.1,solu),(T(8)-.1,assis_),(T(9)-.1,conseil),(mt(9,"surtout")-.5,bout),(T(10)-.1,rapp),(T(11)-.1,leve),(T(12)-.1,sus(1,1.03,tourn_,.05)),(T(13)-.1,suite(tourn_))]
# ---------- 60
def grille(c,t,f=0,h=8.0):
    """l'école le matin, la tour derrière ; f : la grille se ferme (0 ouverte, 1 fermée)"""
    ciel(c,.85); tour(c,t,h,0,.8,850,.86); m=hx("B5706A"); box(c,40,900,660,580,m); c.move_to(0,900); c.line_to(370,720); c.line_to(740,900); c.close_path(); src(c,hx("5A4660")); c.fill(); ln(c,[(4,894),(370,714),(736,894)],22,hx("F2F5FF")); rr(c,220,930,300,82,14); src(c,hx("33405E")); c.fill(); txt(c,"ÉCOLE",370,992,62,hx("F6EBD8")); [fen(c,x,1060,110,150,.7) for x in(90,230,400,540)]; gv(c,1480,2300,[(0,hx("D9E0F4")),(1,hx("9AA6CF"))])
    for s in(-1,1):
        w=250-170*(1-f); X0=540+s*250; [ln(c,[(X0-s*w*i/5,1590),(X0-s*w*i/5,1190+14*(i%2))],13,hx("2C4A44")) for i in range(6)]; [ln(c,[(X0,y),(X0-s*w,y)],13,hx("2C4A44")) for y in(1250,1540)]; box(c,X0-26,1140,52,470,hx("9A7A72"),6); el(c,X0,1130,36,30,hx("F2F5FF")); [ln(c,[(X0+s*(30+i*44),1590),(X0+s*(30+i*44),1210)],13,hx("2C4A44")) for i in range(9)]; [ln(c,[(X0,y),(X0+s*420,y)],13,hx("2C4A44")) for y in(1250,1540)]
def sac_(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); rr(c,-70,-330,90,150,26); src(c,hx("D2553F")); c.fill(); rr(c,-62,-262,50,70,10); src(c,hx("8E2B22")); c.fill(); c.restore()
def gravee(c,L,t,rev=1,lum=(540,900),z=72):
    """plaque de bois gravée derrière le cadran"""
    gv(c,-300,2300,[(0,hx("4A3430")),(1,hx("6E4C3E"))]); [cu(c,[(-300,y),(200,y+22*sin(y)),(700,y-18*sin(y*2)),(1400,y+10)],5,hx("3A2824"),.55) for y in range(-200,2300,74)]
    teinte(c,(.66,.60,.72)); glow(c,*lum,900,(1,.74,.38),.55)
    for s,x,y,q in L:
        if q<=0: continue
        for dx,dy,col in((4,5,hx("E0AE80")),(0,0,hx("22121A"))): c.select_font_face("Comic Relief",0,1); c.set_font_size(z); e=c.text_extents(s)[4]; c.move_to(x-e/2+dx,y+dy); src(c,col,q); c.show_text(s); c.new_path()
def s60():
    def gros(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,900); m=hx("8A6A78"); gv(c,-300,2300,[(0,m),(1,hx("6A5068"))]); [box(c,-300+i*190+(95 if j%2 else 0),-200+j*110,172,94,hx("5A4660"),12,.35) for i in range(10) for j in range(24) if rn(i*31+j,22)<.5]; horloge(c,540,760,430,7+55/60); [txt(c,s,540+272*cos(a),760+272*sin(a)+28,78,hx("3A2A3A")) for s,a in(("12",-pi/2),("3",0),("6",pi/2),("9",pi))]
        q=ez((u-.25)/.4); X=540+30*(1-q); y=1500+700*(1-q); ln(c,[(-60,y+340),(X-120,y+30)],190,hx("2F5573")); ln(c,[(X-150,y+50),(X+150,y-40)],130,PEAU); box(c,X-92,y-105,184,214,hx("3A2A26"),30); el(c,X,y,120,120,hx("E3AE3E")); el(c,X,y,100,100,(1,1,1)); A=8/12*2*pi-pi/2; ln(c,[(X,y),(X+50*cos(A),y+50*sin(A))],12,hx("3A2A3A")); ln(c,[(X,y),(X,y-80)],8,hx("D2553F")); k=ez((t-mt(1,"cinq")+.2)/.25); k>0 and (c.save(),c.translate(820,1230),c.rotate(.08),c.scale(k,k),box(c,-190,-70,380,140,hx("D2553F"),40),txt(c,"- 5 min",0,28,84,(1,1,1)),c.restore()); glow(c,900,300,900,(1,.86,.55),.3)
    def rale(c,u,d,t):
        cam(c,1.02+.06*ez(u/d),540,1160); village(c,t,7+55/60,0,.85); L=((170,FEMME,0),(400,MARC,1),(660,{**DAME},0),(900,BAS,1)); [fig(c,x,1690+20*(i%2),.98,p,(-80,-205) if h else (-120,-330),(130,-420-20*sin(t*6+i)) if h else (80,-205),eyes='o',brow=-1,mouth='p' if int(t*2+i)%2 else 't',look=(.25*(1 if x<540 else -1),-.8),tilt=.05*sin(t*5+i),t=t+i) for i,(x,p,h) in enumerate(L)]; bulle(c,300,930,["Encore","en retard !"],ez((u-.25)/.25),74,-1); teinte(c,(1,.95,.92))
    def pourq(c,u,d,t):
        cam(c,1.0+.12*ez(u/d),540,1100); village(c,t,7+55/60,0,.85,1.08); [txt(c,"?",x,y+16*sin(t*2+x),150,hx("FFF3D0"),a=ez((u-.1-i*.15)/.2)) for i,(x,y) in enumerate(((220,620),(860,560),(820,980)))]; teinte(c,(.84,.80,.94))
    def monte(c,u,d,t):
        k=u/d; cam(c,1.06,540,1100); gv(c,-300,2600,[(0,hx("2A2440")),(1,hx("5A4458"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("8A625A"),8,.25) for i in range(11) for j in range(20) if rn(i*31+j,23)<.5]; c.save(); c.translate(0,160*k)
        for i in range(-3,14): box(c,-200+i*112,1900-i*92,150,600,mix(hx("7A5A58"),hx("3A2A3E"),.35)); box(c,-206+i*112,1892-i*92,150,20,hx("C9A08A"),4)
        x=250+300*k; fig(c,x,1905-((x+200)/112)*92+6*abs(sin(t*7)),1.0,GB,(-90,-190),(120,-300),eyes='o',brow=.8,mouth='o',look=(.7,-.5),t=t,pas=t*7,obj=(1,lambda c:(box(c,-4,0,8,40,hx("20181C")),el(c,0,76,30,38,hx("FFD98A"))))); c.restore(); teinte(c,(.72,.68,.88)); glow(c,x+120,1500-380*k+160*k,700,(1,.72,.34),.8)
    def sola(c,u,d,t):
        cam(c,1.0+.09*ez(u/d),540,1110); meca(c,t,2.92); fig(c,620,1650,1.10,SOL,(-90,-190),(130,-330),eyes='^',brow=.5,mouth='s',look=(-.6,0),t=t,obj=(1,lambda c:(c.rotate(.5),box(c,-9,-90,18,120,hx("AEB6CC"),8),el(c,0,-100,30,30,hx("AEB6CC"))))); teinte(c,(.84,.78,.90)); glow(c,185,1180,420,(1,.72,.34),.4); glow(c,620,1250,560,(1,.74,.4),.3)
    def dit(c,u,d,t): gp(SOL,'o',.6,'p',(-.3,0),-1,("2E2440","8A625A"),0)(c,u,d,t); 
    def recule(c,u,d,t):
        k=ez((u-.15)/(d*.7)); cam(c,1.0+.06*ez(u/d),540,1000); meca(c,t,8-.083*k,1,0); c.save(); c.translate(540,620); c.restore(); eng(c,540,1240,210,18,-k*1.1,"C99A3A"); [(ln(c,[(540+s*760,1900),(540+s*300,1360)],150,SOL['haut']),el(c,540+s*(222-20*s*k),1270-40*s*k,78,72,SOL['peau'])) for s in(-1,1)]; teinte(c,(.94,.88,.88))
    def ferme_g(c,u,d,t):
        cam(c,1.03+.05*ez(u/d),540,1200); q=ez(u/d); grille(c,t,.35+.35*q,7.97+.03*q); [fig(c,x,1560,.72,KIDS[j],(-60,-200),(60,-200),eyes='^',mouth='s',brow=.3,look=(0,.1),t=t+j,pas=t*7+j) for x,j in((470,0),(600,6))]; fig(c,800,1700,1.10,BAS,(-210,-250),(80,-190),eyes='o',brow=.4,mouth='m',look=(-.8,0),t=t); teinte(c,(1,.96,.92))
    def cour(c,u,d,t):
        cam(c,1.10,540,1230); ciel(c,.85); o=u*620; [maison(c,(x*250-o)%1750-350,240,620+70*(x%3),x,1480) for x in range(7)]; [fen(c,(x*250-o)%1750-350+90,1020,60,84,.4) for x in range(7)]; gv(c,1480,2300,[(0,hx("D9E0F4")),(1,hx("9AA6CF"))]); c.save(); c.translate(540,1670); c.rotate(.13); sac_(c,-40,0,1.25); c.restore(); fig(c,560,1670,1.25,SAMI,(-130,-250+50*sin(t*13)),(130,-250-50*sin(t*13)),eyes='O',brow=1.3,mouth='S',look=(.8,0),lean=.14,t=t,pas=t*14); [el(c,480-90*i,1120+40*i+20*sin(t*9+i),9,14,hx("7FC4F0"),.9) for i in range(3)]; etiq(c,560,830,"Sami","FFE3A0",1.5*ez((t-mt(6,"sami")+.1)/.2)+.001); [ln(c,[(-60,y),(200,y)],8,(1,1,1),.5) for y in(1250,1400,1560)]; teinte(c,(1,.96,.92))
    def mam(c,u,d,t):
        cam(c,1.04+.10*ez(u/d),540,1160); gv(c,-300,1480,[(0,hx("4A4A78")),(1,hx("A88A98"))]); gv(c,1480,2300,[(0,hx("6E5060")),(1,hx("3A2A3E"))]); fen(c,760,600,220,290,.25,hx("F0B090")); box(c,90,1120,50,480,hx("5E3A4A"),14); fig(c,310,1700,1.12,{**FEMME,'haut':hx("B9C4E0"),'bas':hx("B9C4E0")},(-90,-190),(60,-250),assis=1,eyes='-' if u<d*.4 else 's',brow=1.3,mouth='m',look=(.6,0),tilt=-.14,t=t); sh(c,[(120,1540),(300,1470),(540,1450),(660,1500),(680,1760),(120,1760)],hx("6A7AB0")); fig(c,830,1680,1.0,SAMI,(-190,-290),(80,-190),eyes='L' if u<d*.6 else '^',brow=1.0,mouth='s',look=(-.8,0),t=t,obj=(0,lambda c:(box(c,-26,-50,52,62,hx("F2F0E4"),8),el(c,0,-50,26,7,hx("C98A4E"))))); teinte(c,(.86,.80,.92)); glow(c,870,740,620,(1,.72,.46),.4)
    def soeurs(c,u,d,t):
        cam(c,1.05+.07*ez(u/d),540,1230); cuisine(c,t); P1={**ROSE,'manteau':0,'ech':None,'peau':PEAU,'chev':hx("6B4A38"),'haut':hx("F2B93B")}; P2={**P1,'haut':hx("6FAFA6")}; fig(c,540,1640,1.16,SAMI,(-175+10*sin(t*8),-330),(175,-330-10*sin(t*8)),eyes='o',brow=.9,mouth='s',look=(.6 if int(u*1.8)%2 else -.6,.5),t=t); fig(c,300,1710,.74,P1,(-60,-200),(60,-200),eyes='^',brow=.4,mouth='S',look=(.3,0),t=t); fig(c,790,1710,.68,P2,(-60,-200),(60,-330-40*sin(t*7)),eyes='^',brow=.4,mouth='S',look=(-.3,0),t=t+1); box(c,-300,1610,1700,40,hx("9A6A40"),0); box(c,-300,1650,1700,700,hx("7E5434")); [bol(c,x,1612,q,t,.95) for x,q in((200,"4F86B8"),(880,"D98A5A"))]; teinte(c,(1,.90,.84)); glow(c,220,700,800,(1,.80,.5),.4)
    def donne(c,u,d,t):
        k=ez(u/(d*.55)); f=ez((u-d*.55)/(d*.4)); cam(c,1.06+.04*ez(u/d),560,1210); grille(c,t,.55+.45*f,7.985+.015*f); x=120+420*k; fig(c,x,1700-130*k,1.0-.26*k,SAMI,(-110,-250+50*sin(t*13)),(120,-420),eyes='^',brow=.5,mouth='S',look=(.5,-.3),t=t,pas=t*13); q=ez((t-mt(6,"donne")+.3)/.3); c.save(); c.translate(850,560); c.rotate(-.06); c.scale(q+.001,q+.001); box(c,-180,-70,360,140,hx("4E9A6A"),40); txt(c,"+ 5 min",0,28,82,(1,1,1)); c.restore(); teinte(c,(1,.96,.90)); glow(c,860,700,700,(1,.84,.5),.3)
    def chauss(juste):
        def f(c,u,d,t):
            cam(c,1.02+.07*ez(u/d),540,1010); flou(c,0,hx("6FAFA6"),hx("F2DDA8")); box(c,-300,1640,1700,700,hx("C9A27A")); L=((220,{**MARC,'chau':hx("F0C3A4")},1.24,1.5),(560,{**FEMME,'chau':FEMME['peau']},1.0,1.0),(860,{**ZOE,'chau':ZOE['peau']},.70,.62))
            for i,(x,p,k,z) in enumerate(L):
                s=z if juste else 1.0; ok=juste or i==1; fig(c,x,1650,k,p,(-90,-190) if not(ok and juste) else (-130,-380),(90,-190) if not(ok and juste) else (130,-380),eyes='^' if ok else ('O' if i==0 else 'L'),brow=.4 if ok else 1.4,mouth='S' if ok else 't',look=(0,0) if ok else (0,.8),t=t+i,tilt=0 if ok else .05*sin(t*5)); [(rr(c,x+q*50*k-58*s,1650-62*s,116*s,76*s,30*s),src(c,hx("C9402F")),c.fill(),box(c,x+q*50*k-62*s,1650+4*s,124*s,18*s,hx("F6EBD8"),8*s),[ln(c,[(x+q*50*k-16*s,1650-(44-i2*16)*s),(x+q*50*k+18*s,1650-(40-i2*16)*s)],6*s,(1,1,1)) for i2 in range(2)]) for q in(-1.15,1.15)]
            glow(c,540,900,900,(1,.84,.5),.10 if not juste else .25)
        return f
    NM=("Zoé","Tom","Inès","Ali","Jeanne","Léo","Emma","Issa","Paul","Nina","Hugo","Lola","Sami")
    def noms(c,u,d,t):
        cam(c,1.28-.24*ez(u/d),540,900); L=[(n,250+(i%3)*290+20*sin(i*5),420+(i//3)*210+24*sin(i*3),1) for i,n in enumerate(NM)]; gravee(c,L,t,1,(380+300*ez(u/d),700+260*ez(u/d)),88)
    def voit(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1110); meca(c,t,8.3,1); fig(c,430,1660,1.16,GB,(-90,-190),(150,-400),eyes='O',brow=1,mouth='o',look=(.6,-.7),tilt=.06,t=t,obj=(1,lambda c:(box(c,-4,0,8,40,hx("20181C")),el(c,0,76,30,38,hx("FFD98A"))))); teinte(c,(.84,.76,.86)); glow(c,605,1270,520,(1,.72,.34),.6)
    def sien(c,u,d,t): cam(c,1.0+.14*ez(u/d),540,880); gravee(c,[("Gus",540,930,ez((u-.1)/.5))],t,1,(540,880),270)
    def frere(c,u,d,t):
        c.save(); k=1 if u>90 else ez((t-mt(10,"petit")+.45)/.8); cam(c,1.10+.06*ez(u/d if u<90 else 1),540,960); gravee(c,[("Gus",540,850,1)],t,1,(540,900),250)
        for dx,dy,col in((3,4,hx("E0AE80")),(0,0,hx("22121A"))): c.select_font_face("Comic Relief",0,1); c.set_font_size(86); s="et son petit frère"; e=c.text_extents(s)[4]; c.move_to(540-e/2+dx,1060+dy); src(c,col,k); c.show_text(s); c.new_path()
        c.restore()
    def jamais(c,u,d,t): k=ez(u/.6); gp({**GB,'peau':mix(PEAU,hx("E6EAF6"),.6*k)},'O',1.4,'o' if u<d*.55 else 'm',(-.2,-.1),1,("2E2440","6A4A4A"),0)(c,u,d,t)
    AMB[:]=[('tic',0,T(2),1.2),('tic',T(3),T(5),1.2),('vent',T(3),mt(3,"trouvé"),.8),('tic',T(8),DUR,.9)]; FX.extend([(mt(1,"cinq")-.15,'clac'),(mt(3,"trouvé")-.2,'porte'),(mt(4,"retarde")-.1,'clac'),(mt(5,"sonne")-.1,'clo'),(mt(5,"huit")-.05,'clo'),(mt(6,"donne")-.2,'clo'),(mt(6,"donne")+.35,'clac'),(mt(7,"chacun")-.1,'clo'),(mt(8,"gravés"),'page'),(mt(9,"sien")-.2,'clo'),(mt(10,"petit")-.3,'myst')]); MUS.update(style='malin',creux=[(mt(6,"maman")-.2,mt(6,"prépare")-.2,.05)]); creux(T(10)-.1)
    return [(0,gros),(T(2)-.1,rale),(mt(2,"personne")-.15,pourq),(T(3)-.1,monte),(mt(3,"trouvé")-.2,sola),(T(4)-.1,dit),(mt(4,"restez")-.15,recule),(T(5)-.1,ferme_g),(mt(5,"juste")-.25,cour),(mt(6,"maman")-.25,mam),(mt(6,"prépare")-.35,soeurs),(mt(6,"manque")-.45,cour),(mt(6,"donne")-.75,donne),(T(7)-.1,chauss(0)),(mt(7,"c'est",-1)-.1,chauss(1)),(T(8)-.1,voit),(mt(8,"gravés")-.35,noms),(T(9)-.1,sien),(T(10)-.1,frere),(T(11)-.1,jamais),(mt(11,"petit")+.35,sus(1,1.04,frere,.10)),(T(12)-.1,suite(frere))]
