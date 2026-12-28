# épisodes 46 et suivants (mêmes outils que scenes2.py)
VIEUX2={**VIEUX,'sock':1}
JEUNE=dict(haut=hx("5B4C46"),bas=hx("4A4660"),peau=hx("EDB792"),chev=hx("4A3428"),chau=hx("2A2226"),coupe=1,manteau=1,casq=hx("7A6E66"),ech=hx("8E3B45"))
ROSE=dict(haut=hx("C0455A"),bas=hx("38405C"),peau=hx("F0C3A4"),chev=hx("7A4A2E"),chau=hx("3A2A26"),coupe=1,nattes=1,manteau=1,ech=hx("4E9A92"))
def nuitq(c,x=820,y=900,g=.5,k=(.60,.64,.92)): teinte(c,k); glow(c,x,y,680,(1,.72,.34),g)
def bas_(c,k=1,col=OR,a=1,vide=0):
    """une chaussette, pointe à droite, centrée"""
    c.save(); c.scale(k,k); P=[(-46,-120),(46,-120),(48,10),(70,52),(128,72),(134,112),(96,130),(0,128),(-44,96),(-50,20)]
    if vide: sm(c,P); c.set_dash([20,16]); c.set_line_width(9); src(c,col,a); c.stroke(); c.set_dash([])
    else:
        sh(c,P,col,a); box(c,-56,-146,112,46,mix(col,(0,0,0),.18),16,a); [ln(c,[(x,-136),(x,-110)],5,mix(col,(0,0,0),.35),.6*a) for x in(-32,-10,12,34)]; el(c,-26,88,30,30,mix(col,(1,1,1),.25),.5*a); el(c,108,100,24,24,mix(col,(1,1,1),.25),.5*a)
    c.restore()
def valise(c,x,y,k=1,col=hx("9A6238")): c.save(); c.translate(x,y); c.scale(k,k); rr(c,-46,-206,92,60,22); c.set_line_width(14); src(c,hx("5E3A22")); c.stroke(); box(c,-150,-170,300,170,col,18); [box(c,X,-170,26,170,hx("6E4226")) for X in(-104,78)]; [box(c,X+2,-104,22,26,hx("E3AE3E"),5) for X in(-104,78)]; c.restore()
def mechants(c,t):
    """cour d'école : trois enfants qui rient"""
    ciel(c,.8); box(c,-200,620,1500,860,hx("C98F6E")); [fen(c,x,y,130,170,0) for x in(60,330,620,890) for y in(700,1010)]; box(c,-200,590,1500,40,hx("EEF2FF"),16); rr(c,340,470,400,110,16); src(c,hx("3A4A66")); c.fill(); txt(c,"ÉCOLE",540,550,76,hx("F6EBD8"))
    gv(c,1470,2300,[(0,hx("DCE3F6")),(1,hx("A9B5DC"))])
def grenier(c,t):
    gv(c,-300,1500,[(0,hx("2A2030")),(1,hx("5A4038"))]); [ln(c,[(540,60),(x,1500)],26,hx("3A2A2A")) for x in(-420,-60,1140,1500)]; [ln(c,[(-200,y),(1280,y)],12,hx("3A2A2A"),.7) for y in(420,760,1100)]
    el(c,540,430,112,112,hx("2A2030")); el(c,540,430,96,96,hx("3A4C8A")); ln(c,[(540,334),(540,526)],10,hx("2A2030")); ln(c,[(444,430),(636,430)],10,hx("2A2030"))
    gv(c,1480,2300,[(0,hx("5A3E34")),(1,hx("2E1F1C"))])
    for x,y,w,h,co in((70,1500,250,220,"8A6242"),(120,1284,190,150,"A87A50"),(800,1500,280,260,"7A5438"),(850,1244,200,170,"9A6E48")): box(c,x,y-h,w,h,hx(co),8); box(c,x,y-h,w,h*.24,mix(hx(co),(0,0,0),.2),8); box(c,x+w*.42,y-h,w*.16,h,(1,.95,.8),0,.18)
def marche(c,t):
    ciel(c,.9); [maison(c,x,260,620+70*(i%2),i,1480) for i,x in enumerate((-160,110,700,960))]; gv(c,1480,2300,[(0,hx("DCE3F6")),(1,hx("A9B5DC"))]); box(c,110,820,26,700,hx("6E4A34")); box(c,944,820,26,700,hx("6E4A34")); n=8; w=900/n
    for i in range(n): x=90+i*w; c.move_to(x+20,720); c.line_to(x+w+(20 if i<4 else -20),720); c.line_to(x+w,850); c.arc(x+w/2,850,w/2,0,pi); c.close_path(); src(c,hx("F3E6D0") if i%2 else hx("3F7F9A")); c.fill()
    ln(c,[(130,980),(540,1000),(950,980)],7,hx("4A3228"))
    for i,co in enumerate(("6E9AC0","9AB06A","C08AA8","E0C060","7A6AA0","B0B0C0")): c.save(); c.translate(210+i*132,1062); c.rotate(.08*sin(t*2+i)); bas_(c,.52,hx(co)); c.restore()
    box(c,90,1330,900,46,hx("A87448"),8); box(c,110,1376,860,190,hx("7E5434"))
def deuxpieds(c,t,k=0):
    gv(c,-200,1300,[(0,hx("7E4D3A")),(1,hx("5E3D34"))]); gv(c,1300,2300,[(0,hx("9A6448")),(1,hx("5A3A2E"))]); [ln(c,[(x*1.6-300,2300),(x+100,1300)],5,hx("7A4C38"),.7) for x in range(-200,1100,150)]
    for x,w,p in((290,1.25,GUS),(790,.85,GOSSE)):
        for s in(-1,1): X=x+s*105*w; ln(c,[(X,-100),(X,1010 if s>0 else 1230)],130*w,p['bas']); s>0 and (ln(c,[(X,1060),(X,1240)],100*w,OR),box(c,X-60*w,1030,120*w,44,mix(OR,(0,0,0),.18),18)); el(c,X+16*w,1310,115*w,62*w,p['chau'])
    teinte(c,(.92,.80,.76)); glow(c,421,1150,320,(1,.6,.25),.5*(1-k)); glow(c,879,1150,320,(1,.6,.25),.5*k)
def bottes(c,t,k=1,vent=1):
    """bas du manteau de l'homme de la gare dans la neige ; k : le manteau s'ouvre"""
    gv(c,-200,1420,[(0,hx("1A2148")),(1,hx("4B5596"))]); [el(c,rn(i,3)*1200-60,200+rn(i,4)*900,50+60*rn(i,5),50+60*rn(i,5),hx("FFD27A") if i%3 else hx("9FB4FF"),.10) for i in range(12)]; gv(c,1400,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))])
    for s in(-1,1):
        X=540+s*135; ln(c,[(X,560),(X,1250)],120,hx("3A3A52"))
        if s>0: ln(c,[(X,1010),(X,1290)],128,OR); box(c,X-78,960,156,62,mix(OR,(0,0,0),.18),24); [ln(c,[(X-52+26*i,972),(X-52+26*i,1010)],6,mix(OR,(0,0,0),.38)) for i in range(5)]
        el(c,X+22,1382,150,80,hx("2A2226")); box(c,X-74,1270,150,110,hx("2A2226"),30); ln(c,[(X-60,1296),(X+60,1296)],10,hx("4A3E44"))
    q=ez(k); w=14*sin(t*3)*vent; C=hx("5B4C46")
    for s,o in((-1,60*q),(1,330*q)):
        P=[(540,-200),(540+s*30,500),(540+s*(20+o)+w,1200-o*.75),(540+s*(330+o*.3)+w,1215-o*.55),(540+s*300,500),(540+s*260,-200)]; sh(c,P,mix(C,(0,0,0),.12 if s<0 else 0))
    box(c,270,-200,540,600,C); ln(c,[(540,-200),(540,520)],10,mix(C,(0,0,0),.4)); [el(c,580,y,16,16,mix(C,(0,0,0),.5)) for y in(120,320)]
    teinte(c,(.66,.68,.96)); glow(c,690,1130,380,(1,.55,.2),.75*q)
def s46():
    def bk(c,t,feu=1): interieur(c,t,feu)
    def ch(c,g=.3): teinte(c,(1,.88,.76)); glow(c,800,1150,700,(1,.6,.25),g)
    def a(c,u,d,t):
        cam(c,1.25+.25*ez(u/d),580,1230); bk(c,t); fig(c,440,1670,1.12,GUSV,(-90,-170),(118,-196),eyes='O',brow=.8,mouth='o',look=(.7,.5),t=t); fig(c,700,1690,.86,GOSSE,(-128,-230),(70,-180),eyes='O',brow=.5,mouth='m',look=(-.7,-.6),t=t); ch(c)
    def moitie(c,u,d,t):
        cam(c,1.10+.10*ez(u/d),540,1060); q=ez(u/.22)
        for i,(p,co,m) in enumerate(((GUSV,("151C44","4B5596"),'m'),(GOSSE,("5A3A34","C98A5A"),'m'))):
            c.save(); c.rectangle(-200 if i==0 else 540,-200,740,2400); c.clip(); c.translate((-1 if i==0 else 1)*260*(1-q),0); flou(c,t,hx(co[0]),hx(co[1])); fig(c,540,2160,2.3,p,(-60,-150),(60,-150),eyes='o' if u>.3 else '-',brow=.5,mouth=m,look=(0,0),t=1.0); c.restore()
        ln(c,[(540,-100),(540,2100)],9,(1,.96,.88)); glow(c,540,1100,520*(1-q)+260,(1,.9,.7),.8*(1-ez(u/.6))+.08)
    def b2(c,u,d,t): cam(c,1.12-.10*ez(u/d),600,1150); deuxpieds(c,t,.5+.5*sin(u*3.2))
    def duo(c,u,d,t): cam(c,1.05+.12*ez(u/d),570,1210); bk(c,t); fig(c,360,1660,1.14,GUSV,(-90,-170),(110,-215),eyes='L',brow=.9,mouth='p' if t>mt(3,"alors") else 'm',look=(.7,.5),lean=.07,t=t); fig(c,740,1680,.86,GOSSE,(-70,-190),(70,-190),eyes='o',brow=.5,mouth='m',look=(-.8,-.6),t=t); ch(c)
    def ecole(c,u,d,t):
        cam(c,1.0+.14*ez(u/d),540,1200); mechants(c,t)
        for x,k,p,f in((210,.92,{**GARS,'haut':hx("6A9A5A")},1),(815,.90,{**FEMME,'haut':hx("D9A24A")},-1),(985,.92,{**GARS,'chev':hx("2A1B1A"),'peau':hx("A86B45"),'haut':hx("7A5AA0")},-1)): h=12*abs(sin(t*9+x)); fig(c,x,1560-h,k,p,(-80,-180),(150,-215+10*sin(t*8)),eyes='^',brow=.2,mouth='S',look=(.6,.3),flip=f,t=t+x)
        fig(c,540,1720,.95,{**GOSSE,'sockh':60},(-50,-190),(50,-190),eyes='L',brow=1.5,mouth='t',look=(0,.7),tilt=.08,t=t); [txt(c,"HA !",x+8*sin(t*12+x),y-30*((t*1.5+x*.01)%1),s,hx("C9573F"),a=.9) for x,y,s in((250,960,84),(800,900,100),(560,790,66))]; neige(c,t,40,120); teinte(c,(.90,.88,1))
    def tiroir(c,u,d,t):
        cam(c,1.05+.08*u/d,540,1150); gv(c,-300,1480,[(0,hx("4A4470")),(1,hx("7A6A8A"))]); gv(c,1480,2300,[(0,hx("6A4A44")),(1,hx("3A2A2E"))]); box(c,560,980,440,520,hx("8A5A3E"),14); [(box(c,590,1010+i*160,380,136,hx("A5704C"),10),el(c,780,1078+i*160,16,16,hx("E3AE3E"))) for i in range(3)]; box(c,570,1010,420,120,hx("5E3A2A"),8)
        fig(c,400,1660,1.14,GUSV,(-110,-330+40*sin(t*9)),(150,-300-40*sin(t*9)),eyes='O',brow=.8,mouth='t',look=(.8,.2),t=t)
        for i in range(12):
            q=(t*.75+i/12)%1; c.save(); c.translate(770-560*q*(.4+rn(i,2)),1000-900*sin(pi*q)*(.5+.5*rn(i,3))+300*q); c.rotate(q*7+i); bas_(c,.42,hx(("6E9AC0","9AB06A","C08AA8","E0C060","7A6AA0","EDEBE8")[i%6]),sin(pi*q)**.4); c.restore()
        teinte(c,(.86,.80,.96)); glow(c,300,700,700,(1,.75,.4),.3)
    def lit(c,u,d,t):
        cam(c,1.05+.12*ez(u/d),540,1200); gv(c,-200,2300,[(0,hx("1A1630")),(1,hx("2E2440"))]); gv(c,1330,2300,[(0,hx("5A4048")),(1,hx("2A1E2A"))]); fig(c,540,1900,1.7,GUSV,(-150,-40),(150,-40),eyes='O',brow=.7,mouth='o',look=(.7*sin(u*4),.3),tilt=.35,t=t); box(c,-300,-300,1700,1000,hx("8E3B45")); box(c,-300,640,1700,90,hx("6E4A34"),10); [cu(c,[(x,700),(x+50,760),(x+100,700)],26,hx("A14B55")) for x in range(-100,1200,100)]
        [el(c,120+rn(i,1)*860,1500+rn(i,2)*140,40,16,(.8,.8,.9),.25) for i in range(6)]; teinte(c,(.70,.66,.92)); glow(c,540,1250,620,(1,.85,.5),.45)
    def gre(c,u,d,t): cam(c,1.18-.12*ez(u/d),540,1150); grenier(c,t); fig(c,540,1660,1.12,GUSV,(-100,-180),(120,-330),eyes='o',brow=.7,mouth='m',look=(.8*sin(u*3),-.1),t=t,obj=(1,lambda c:(ln(c,[(0,0),(0,40)],6,hx("20181C")),el(c,0,80,30,38,hx("FFD98A")),box(c,-22,34,44,16,hx("2A2024"),6)))); teinte(c,(.60,.54,.72)); glow(c,690,1330,680,(1,.72,.32),.7); poudre(c,t,50,.9)
    def mar(c,u,d,t): cam(c,1.02+.12*ez(u/d),540,1150); marche(c,t); fig(c,540,1730,1.14,GUSV,(-110,-300),(110,-300),eyes='L',brow=1.2,mouth='t',look=(.7*sin(u*2.2),-.5),t=t); neige(c,t,60,130); teinte(c,(.96,.90,.94))
    def baisse(c,u,d,t): gp(GUSV,'s' if t>mt(6,"yeux")-.3 else 'o',.7,'m',(0,.9 if t>mt(6,"yeux")-.3 else 0),1,FO,0)(c,u,d,t)
    def sien(c,u,d,t):
        cam(c,1.0+.22*ez(u/d),560,1130); gv(c,-200,1420,[(0,hx("7E4D3A")),(1,hx("5E3D34"))]); gv(c,1400,2300,[(0,hx("9A6448")),(1,hx("5A3A2E"))]); [ln(c,[(x*1.6-300,2300),(x+100,1400)],5,hx("7A4C38"),.7) for x in range(-200,1100,150)]
        for s in(-1,1): X=540+s*160; ln(c,[(X,-100),(X,860 if s>0 else 1300)],190,GUS['bas']); s>0 and (ln(c,[(X,960),(X,1310)],150,OR),[ln(c,[(X-62,y),(X+62,y+8)],5,mix(OR,(0,0,0),.15),.7) for y in range(1000,1290,34)],box(c,X-92,890,184,72,mix(OR,(0,0,0),.18),26),[ln(c,[(X-60+30*i,904),(X-60+30*i,948)],7,mix(OR,(0,0,0),.38)) for i in range(5)]); el(c,X+22,1410,168,86,GUS['chau'])
        teinte(c,(.90,.78,.74)); g_=ez(u/.8); glow(c,700,1120,460,(1,.62,.25),.55*g_); [ln(c,[(700+r*cos(a_),1120+r*sin(a_)) for r in(230,230+44*g_)],9,hx("FFE3A0"),.8*g_*(.5+.5*sin(t*5+i))) for i,a_ in enumerate([j*pi/5 for j in range(10)])]
    def lec(c,u,d,t):
        k=ez((t-mt(7,"oublie")+.2)/.8); cam(c,1.0+.55*k,540,960+470*k); champs(c,t,90); gv(c,1470,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); [c.save(),c.translate(650+20*sin(t),560+14*sin(t*1.7)),c.rotate(-.1),bas_(c,1.5,(1,.95,.8),.75*(1-.7*k),1),c.restore()]; fig(c,470,1640,1.05,{**GUSV,'sockh':52},(-90,-170),(120,-400) if k<.5 else (90,-170),eyes='o' if k<.5 else '^',brow=.8,mouth='m' if k<.5 else 's',look=(.5,-.9) if k<.5 else (.2,.8),t=t,pas=t*6 if k<.4 else None); neige(c,t,80,130); teinte(c,(.66,.68,.96)); glow(c,650,560,460,(.7,.8,1),.4*(1-k)); glow(c,515,1580,300+80*k,(1,.6,.22),.15+.7*k)
    def fier(c,u,d,t):
        k=ez((t-mt(8,"remonté")+.1)/.5); cam(c,1.25-.12*ez(u/d),540,1260); bk(c,t); fig(c,540,1680,1.25,{**GOSSE,'sockh':34+44*k},(-104,-196) if k>.6 else (-70,-170),(104,-196) if k>.6 else (70,-150),eyes='^' if k>.6 else 's',brow=.3,mouth='S' if k>.6 else 'm',look=(0,-.2 if k>.6 else .8),tilt=-.05*k,t=t); ch(c,.35); glow(c,600,1600,260,(1,.6,.22),.6*k); poudre(c,t,40,.8)
    def bas1(c,u,d,t): cam(c,1.05+.10*u/d); flou(c,t,hx(FO[0]),hx(FO[1])); fig(c,540,2230,2.5,GOSSE,(-60,-150),(62,-345),eyes='s' if u<.6 else 'o',brow=.3,mouth='p',look=(-.7,-.1),tilt=.07,t=t); glow(c,1000,800,800,(1,.6,.28),.35)
    def tric(c,u,d,t):
        cam(c,1.05+.12*ez(u/d),520,1180); bk(c,t); banc(c,430,1560,440); a_=sin(t*8); fig(c,430,1610,1.12,GP,(-46+10*a_,-236),(46-10*a_,-236),assis=1,eyes='s',brow=.3,mouth='s',look=(0,.7),t=t); [ln(c,[(430+s*(60-10*a_),1430),(430-s*20,1370+8*a_*s)],8,hx("EDEBE8")) for s in(-1,1)]; n=ez((t-mt(9,"deux")+.3)/.4)
        c.save(); c.translate(430,1470); bas_(c,.62); c.restore(); cu(c,[(450,1520),(560,1640),(660,1600),(720,1660)],7,OR); el(c,750,1650,58,56,OR); [cu(c,[(700,1640+q),(750,1610+q),(800,1645+q)],5,mix(OR,(0,0,0),.25)) for q in(0,20,40)]
        if n>0: c.save(); c.translate(720,1060); c.scale(n,n); bas_(c,1.0); c.translate(190,20); bas_(c,1.0); c.restore(); glow(c,810,1060,380,(1,.7,.3),.5*n)
        teinte(c,(1,.80,.62)); glow(c,800,1150,700,(1,.55,.2),.4)
    def chut(c,u,d,t): cam(c,1.02+.10*u/d); flou(c,t,hx(FO[0]),hx(FO[1])); fig(c,540,2230,2.5,GOSSE,(-60,-150),(60,-150),eyes='O',brow=.4,mouth='m',look=(-.2,-.4),t=t); ln(c,[(900,1900),(690,1470)],118,mix(GOSSE['haut'],(0,0,0),.12)); ln(c,[(680,1450),(620,1370)],84,GOSSE['peau']); el(c,606,1352,65,61,OMB); ln(c,[(580,1330),(546,1226)],50,OMB); el(c,606,1352,58,54,GOSSE['peau']); ln(c,[(580,1330),(546,1226)],36,GOSSE['peau']); [ln(c,[(600+14*i,1322+20*i),(640+6*i,1330+18*i)],6,OMB) for i in range(3)]; glow(c,1000,800,800,(1,.6,.28),.3)
    def regf(c,u,d,t): cam(c,1.0+.75*ez(u/d),540-275*ez(u/d),1100-240*ez(u/d)); bk(c,t,.5); c.save(); c.rectangle(92,582,346,516); c.clip(); fig(c,345,1100,.42,VIEUX2,(-54,-190),(54,-190),eyes='s',mouth='m',t=t); neige(c,t,24,120,(3,7),.9,9,80,450,560,1100); c.restore(); ln(c,[(265,582),(265,1098)],14,hx('4A2F2A')); ln(c,[(92,800),(438,800)],12,hx('4A2F2A')); fig(c,620,1680,.95,GOSSE,(-60,-190),(60,-190),eyes='o',brow=.5,mouth='m',look=(-1,-.5),t=t); fig(c,880,1700,1.14,GUSV,(-90,-170),(90,-170),eyes='O',brow=.8,mouth='m',look=(-.9,-.1),t=t); teinte(c,(.70,.66,.84)); glow(c,265,840,480,(.55,.65,1),.4)
    def deh(c,u,d,t): cam(c,1.05+.22*ez(u/d),560,1200); rue(c,t,.8); lampad(c,300,1520); fig(c,560,1650,1.06,VIEUX2,(-54,-190),(54,-190),eyes='s',brow=.2,mouth='m',look=(0,0),t=t); neige(c,t,110,150); teinte(c,(.52,.56,.88)); glow(c,300,880,680,(1,.72,.34),.6)
    def chs(c,u,d,t): bottes(c,t,(u-.35)/.7); neige(c,t,90,170,(4,11))
    AMB[:]=[('feu',0,T(4),.6),('vent',mt(4,"école")-.3,T(5),.5),('vent',mt(5,"marchés")-1,T(6),.4),('vent',T(7),T(8),.6),('feu',T(8),T(10),.7),('vent',mt(10,"petit"),DUR,1)]; FX.extend([(mt(1,"c'était")-.15,'myst'),(mt(5,"greniers")-.5,'porte'),(mt(6,"trouée")-.5,'clo'),(mt(8,"remonté"),'clac'),(mt(9,"deux")-.2,'clo'),(mt(11,"sous")-.1,'myst')]); MUS.update(creux=[(mt(4,"école")-.3,T(5),.05)]); creux(mt(10,"petit")-.3)
    return [(0,a),(mt(1,"c'était")-.15,moitie),(T(2)-.1,gp(GOSSE,'O',.6,'p',(-.1,-.4),1,FO,0,sc=2.5,y=2230)),(mt(2,"même")-.15,b2),(T(3)-.1,duo),(T(4)-.1,gp(GOSSE,'L',1.3,'p',(-.2,.2),1,FO,0,sc=2.5,y=2230)),(mt(4,"école")-.45,ecole),(T(5)-.1,tiroir),(mt(5,"sous")-.15,lit),(mt(5,"greniers")-.4,gre),(mt(5,"marchés")-.65,mar),(T(6)-.1,baisse),(mt(6,"première")-.9,sien),(T(7)-.1,lec),(T(8)-.1,fier),(T(9)-.1,bas1),(mt(9,"grand-père")-.2,tric),(mt(9,"promis")-.5,chut),(T(10)-.1,gp(GUSV,'O',1,'o',(.2,0),1,FO,0)),(mt(10,"petit")-.35,regf),(T(11)-.1,deh),(mt(11,"sous")-.2,sus(1,1.10,chs,.1)),(T(12)-.1,suite(lambda c,u,d,t:(c.translate(0,-330),chs(c,u,d,t))))]
def vue(c,i,t):
    """paysage d'une année, vu par une fenêtre (repère 0..390 x 0..484)"""
    if i==0: gv(c,0,340,[(0,hx("8FC0E8")),(1,hx("FFE9C8"))],0,390); gv(c,330,484,[(0,hx("9CC06A")),(1,hx("6E9A4E"))],0,390); [(ln(c,[(x,370),(x,250)],16,hx("6E4A34")),[el(c,x+dx,y,48,42,hx("F3A6C0")) for dx,y in((-30,230),(30,226),(0,190))]) for x in(90,300)]; [el(c,(rn(j,1)*390+t*30)%390,(rn(j,2)*484+t*50)%484,6,4,hx("FBD0DE")) for j in range(20)]
    elif i==1: gv(c,0,300,[(0,hx("F6B26A")),(1,hx("FFE3A0"))],0,390); el(c,195,290,60,60,hx("FFF3D0")); gv(c,300,400,[(0,hx("E9A070")),(1,hx("4F86A8"))],0,390); gv(c,396,484,[(0,hx("EBD0A4")),(1,hx("D0AE7A"))],0,390); c.move_to(230,300); c.line_to(230,190); c.line_to(300,296); c.close_path(); src(c,(1,1,1)); c.fill(); sh(c,[(190,302),(310,302),(284,330),(214,330)],hx("A83E3A")); ln(c,[(90,470),(90,360)],8,hx("6E4A34")); c.move_to(10,376); c.curve_to(30,310,150,310,170,376); c.close_path(); src(c,hx("D2553F")); c.fill()
    elif i==2: gv(c,0,484,[(0,hx("C97A4A")),(1,hx("F2C98A"))],0,390); [maison(c,x,120,170+40*(j%2),j,420,k=.5) for j,x in enumerate((-20,120,260))]; gv(c,418,484,[(0,hx("8A6A5A")),(1,hx("5A4440"))],0,390); X=(t*70)%560-160; rr(c,X,372,150,46,18); src(c,hx("3F7F6A")); c.fill(); rr(c,X+30,340,84,44,18); src(c,hx("CFE6EE")); c.fill(); [el(c,X+q,420,18,18,hx("20233C")) for q in(34,116)]; [el(c,(rn(j,1)*390+t*40)%390,(rn(j,2)*484+t*90)%484,8,5,hx("D9762E"),.9,t*3+j) for j in range(18)]
    else: gv(c,0,484,[(0,hx("0C1130")),(1,hx("4A4E86"))],0,390); [box(c,x,484-h,54,h,hx("20284C")) or [box(c,x+8+(k%2)*22,484-h+14+(k//2)*34,14,18,hx("FFD27A"),2,.9 if rn(k+x,3)>.4 else .15) for k in range(10)] for x,h in((0,250),(64,330),(130,210),(196,370),(262,280),(326,230))]; [(el(c,X+cos(j*pi/6)*r_,Y+sin(j*pi/6)*r_,6,6,hx(co),1-q)) for X,Y,co,o in((110,90,"FFC14A",0),(290,60,"F08BB0",.5)) for q in[(t*.6+o)%1] for r_ in[90*q] for j in range(12)]
AN=("1974","1983","1996","2012")
def wagon2(c,t,ou=1,an=(0,1),lab=1):
    """wagon du train des minutes : rideaux (ou : 0 fermés, 1 ouverts) et une année par fenêtre"""
    gv(c,-300,1500,[(0,hx("3E2A4E")),(1,hx("6A4060"))]); box(c,-300,-300,1700,560,hx("D9BE94")); box(c,-300,250,1700,18,hx("B98A4E")); [el(c,x,120,26,26,hx("FFE3A0")) for x in(60,540,1020)]
    for j,x in enumerate((90,600)):
        rr(c,x-18,420,426,520,50); src(c,hx("B98A4E")); c.fill(); c.save(); rr(c,x,438,390,484,38); c.clip(); c.save(); c.translate(x,438); vue(c,an[j],t); c.restore()
        w=195*(1-.80*ou); 
        for s in(0,1): X=x if s==0 else x+390-w; box(c,X,438,w,484,hx("8E3B45")); [ln(c,[(X+w*q,438),(X+w*q,922)],5,hx("6E2A36"),.8) for q in(.2,.5,.8)]
        c.restore()
        if lab: q=ez((ou-.6)/.4); box(c,x+95,330,200,84,hx("20233C"),18,.95*q); txt(c,AN[an[j]],x+195,390,60,hx("FFE3A0"),a=q)
    gv(c,1480,2300,[(0,hx("4A3048")),(1,hx("2A1E30"))])
def horl_quai(c,h=11.9): box(c,770,560,16,150,hx("2C3152")); horloge(c,778,640,92,h)
def ancien(c,t,h=11.9,train_=0): quai(c,t); horl_quai(c,h); [lanterne(c,x,900) for x in(150,930)]; train_ and train(c,1130,1470,1,1)
def s47():
    def ch(c,g=.35): teinte(c,(.94,.84,.86)); glow(c,540,420,900,(1,.75,.4),g)
    def a(c,u,d,t): cam(c,1.35-.28*ez(u/d),620,1100); bottes(c,t,.4+u/.8); neige(c,t,90,170,(4,11))
    def deux(c,t,gy='o',vy='o',gm='m',vm='m',gl=(.8,0),vl=(-.8,0),gb=.5,vb=.3,go=None,vo=None,hg=((-80,-190),(80,-190)),hv=((-54,-190),(54,-190))):
        banc(c,270,1570,430); banc(c,810,1570,430); fig(c,270,1590,1.08,{**GUSV,'sockh':52},*hg,assis=1,eyes=gy,brow=gb,mouth=gm,look=gl,t=t,obj=go); fig(c,810,1590,1.08,VIEUX2,*hv,assis=1,eyes=vy,brow=vb,mouth=vm,look=vl,t=t+1,obj=vo)
    def ext(c,u,d,t): cam(c,1.0+.08*u/d,540,1100); champs(c,t,300); train(c,300+520*ez(u/d)+300,1450,1,.9); gv(c,1428,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); neige(c,t,120,380,(3,10)); teinte(c,(.58,.62,.94)); glow(c,540,1300,640,(1,.7,.3),.5)
    def w1(c,u,d,t): cam(c,1.03+.10*ez(u/d),540,1200); wagon2(c,t,0,lab=0); deux(c,t,gm='p',gl=(.8,.5),gb=.8); ch(c)
    def souvenir(c,u,d,t):
        cam(c,1.04+.12*ez(u/d),540,1200); rue(c,t,.5); k=ez((u-.5)/.6); fig(c,310,1650,1.02,{**VIEUX,'ech':None},(-40,-235),(40+60*k,-235),eyes='L',brow=1.4-k,mouth='t' if k<.5 else 's',look=(.8,.1),t=t); fig(c,750,1650,1.08,GP,(-90-60*k,-240),(90,-170),eyes='^',brow=.3,mouth='s',look=(-.8,.1),t=t); c.save(); c.translate(548,1390); c.rotate(.1*sin(t*2)); bas_(c,.72); c.restore(); neige(c,t,90,140); teinte(c,(.98,.76,.62)); glow(c,548,1390,420,(1,.62,.25),.5)
    def rid(c,u,d,t):
        o=ez((t-mt(4,"rideaux")+.45)/.6); j=int(max(0,t-mt(4,"chaque")+.1)/.75); an=((0,1),(2,3),(1,2),(3,0),(0,1))[min(4,j)]; cam(c,1.0+.10*ez(u/d),540,900); wagon2(c,t,o,an); fig(c,540,1720,1.12,VIEUX2,(-150-60*o,-330),(150+60*o,-330),eyes='^' if o>.5 else 's',brow=.3,mouth='s',look=(0,-.2),t=t); ch(c,.4)
    def ciel_(c,u,d,t):
        cam(c,1.06-.06*ez(u/d),540,960); gv(c,-300,2300,[(0,hx("0C1130")),(.6,hx("3A2F6E")),(1,hx("7A4A7E"))]); [el(c,rn(i,1)*1300-100-(t*60*rn(i,3))%200,rn(i,2)*2000-50,2+3*rn(i,3),2+3*rn(i,3),(1,1,1),.4+.5*rn(i,4)) for i in range(120)]
        for i in range(7): q=(t*.10+i/7)%1; X=1300-1500*q; Y=300+rn(i,6)*1350; r_=52+50*rn(i,7); horloge(c,X,Y,r_,12-(t*(.5+rn(i,8)))%12)
        c.save(); c.translate(540,1010+18*sin(t*2)); c.rotate(-.10+.02*sin(t*1.4)); cu(c,[(-1000,20),(-300,0),(300,0),(1100,-40)],10,hx("FFE3A0"),.6); train(c,470,0,1,.72); c.restore(); glow(c,540,950,760,(1,.72,.35),.5)
    def aide(c,u,d,t):
        cam(c,1.05+.08*u/d,540,1180); wagon2(c,t,1,(2,0),0); fig(c,760,1680,1.06,DAME,(-80,-190),(80,-190),eyes='^',brow=.3,mouth='S',look=(-.7,0),t=t); fig(c,330+40*ez(u/d),1680,1.1,VIEUX2,(-54,-190),(110,-190),eyes='s',brow=.4,mouth='s',look=(.6,.2),t=t,pas=t*6); valise(c,460+40*ez(u/d),1560,.8); ch(c)
    def lec(c,u,d,t):
        cam(c,1.16-.12*ez(u/d),540,1180); wagon2(c,t,0,lab=0); [ (banc(c,x,1570,400),fig(c,x,1590,1.0,p,(-40,-225),(40,-225),assis=1,eyes='-',brow=.3,mouth='s',tilt=.12*s,t=t),sh(c,[(x-140,1330),(x,1300),(x+140,1330),(x+165,1580),(x-165,1580)],hx(co))) for x,p,s,co in((215,FEMME,1,"C9803E"),(865,GARS,-1,"6E9A8A"))]
        z=4*sin(t*38); fig(c,540+z*.4,1730,1.12,{**VIEUX2,'ech':None},(-20+z,-250),(20+z,-246),eyes='L',brow=1.2,mouth='m',look=(0,.4),t=t); teinte(c,(.56,.54,.80)); glow(c,540,1200,620,(1,.72,.4),.35)
    def poig(c,u,d,t):
        k=ez((t-mt(9,"tiré")+.05)/.25); cam(c,1.05+.22*k+.01*sin(t*50)*k*(u<9),600,1050); wagon2(c,t,1,(3,2),0); c.save(); c.translate(720,900+90*k); box(c,-10,-420-90*k,20,420+90*k,hx("B98A4E")); box(c,-80,-20,160,44,hx("E0302A"),20); c.restore(); box(c,610,330,220,120,hx("F4ECDC"),14); txt(c,"ARRÊT",720,410,60,hx("C9302A")); q=ez(u/.6); fig(c,560,1680+40*(1-q),1.24,{**GUSV,'sockh':52},(-100,-190),(129,-600+72*k),eyes='o' if k<.5 else '^',brow=-.6,mouth='m' if k<.5 else 'S',look=(.5,-.6),t=t); ch(c,.35)
    def frei(c,u,d,t): k=ez(u/min(d*.8,1.8)); cam(c,1.0+.10*k,560,1150); quai(c,t); horl_quai(c); train(c,300+800*k,1470,1,1.0); [el(c,300+800*k-60-i*110,1462-26*rn(i,int(t*20)%9),7,7,hx("FFC14A"),1-k) for i in range(12)]; neige(c,t,120,150+300*(1-k)); teinte(c,(.60,.62,.92)); glow(c,300+800*k-300,1330,640,(1,.7,.32),.55)
    def porte_(c,u,d,t):
        cam(c,1.02+.10*ez(u/d),540,1150); gv(c,-300,2300,[(0,hx("A83E3A")),(1,hx("6E2A2E"))]); box(c,-300,1180,1700,40,hx("F0DDB6")); box(c,240,420,600,1200,hx("5E2428"),30); c.save(); c.rectangle(270,450,540,1140); c.clip(); c.translate(0,0); gv(c,400,1600,[(0,hx("6A4060")),(1,hx("4A3048"))]); glow(c,540,700,600,(1,.75,.4),.6); fig(c,540,1640,1.35,VIEUX2,(-60,-190),(60,-190),eyes='O',brow=1.4,mouth='t',look=(.2,.1),t=t); c.restore(); neige(c,t,80,130); teinte(c,(.70,.68,.90)); glow(c,540,900,600,(1,.72,.4),.3)
    def fille(c,u,d,t): cam(c,1.0+.55*ez(u/d),690,1150); ancien(c,t); valise(c,690,1590,1.05); fig(c,690,1545,.78,ROSE,(-30,-215),(30,-215),assis=1,eyes='o',brow=.7,mouth='m',look=(.6*sin(u*1.2),-.1),t=t); neige(c,t,100,130); teinte(c,(.74,.74,.96)); glow(c,778,760,680,(1,.72,.34),.5); glow(c,690,1300,520,(1,.74,.42),.42)
    def larme(c,u,d,t): gp(VIEUX2,'L',1.6,'p' if t<mt(12,"là") else 't',(.2,.1),1,sc=2.6,y=2270)(c,u,d,t); [el(c,540+s*95,1200+((t*110+s*50)%170),12,18,hx("BFE3FF"),.9) for s in(-1,1)]
    def loin(c,u,d,t): cam(c,1.02+.10*ez(min(u,4)/4),560,1150); ancien(c,t); valise(c,760,1590,.95); fig(c,760,1550,.72,ROSE,(-30,-215),(30,-215),assis=1,eyes='o',brow=.7,mouth='m',look=(-.7,-.1),t=t); neige(c,t,100,130); fig(c,250,2130,1.9,{**VIEUX2},(-54,-190),(54,-190),eyes='L',brow=1.4,mouth='t',look=(.9,-.1),t=t); teinte(c,(.50,.54,.86)); glow(c,778,1000,620,(1,.72,.34),.5)
    AMB[:]=[('vent',0,T(2),1),('train',T(2),mt(10,"arrêté"),.7),('vent',mt(10,"arrêté"),DUR,1),('tic',T(5),T(6),1)]; FX.extend([(.15,'myst'),(mt(4,"rideaux")-.4,'page'),(mt(4,"chaque")+.6,'clo'),(mt(9,"tiré"),'clac'),(T(10)-.1,'frein'),(T(11)-.05,'myst')]); MUS.update(creux=[(T(7),T(8),.05)]); creux(mt(10,"courage")-.3)
    return [(0,a),(mt(1,"pied")-.1,gp(GUSV,'O',1,'o',(.2,.6),1)),(T(2)-.1,ext),(mt(2,"demandé")-.3,w1),(T(3)-.1,gp(VIEUX2,'^',.4,'p',(-.3,0),1,("3E2A4E","8A5A78"),0)),(mt(3,"soir")-.4,souvenir),(mt(3,"promis")-.6,gp(VIEUX2,'o',.4,'p',(-.3,0),1,("3E2A4E","8A5A78"),0,sc=2.5,y=2230)),(T(4)-.1,rid),(T(5)-.1,ciel_),(mt(5,"tant")-.25,gp(VIEUX2,'s',.4,'p',(-.2,0),1,("3E2A4E","8A5A78"),0,obj=(1,lambda c:(c.translate(0,70),c.scale(.45,.45),montre(c,1,cT[0]))),hr=(66,-250))),(T(6)-.1,gp(GUSV,'o',.8,'p',(.4,0),-1,("3E2A4E","8A5A78"),0)),(T(7)-.1,gp(VIEUX2,'s',1.2,'m',(-.1,.9),1,("3E2A4E","8A5A78"),0)),(mt(7,"toujours")-.35,aide),(T(8)-.1,lec),(T(9)-.1,poig),(T(10)-.1,frei),(mt(10,"l'homme")-.2,porte_),(T(11)-.1,sus(1,1.05,fille,.15)),(T(12)-.1,sus(1,1.08,larme,.2)),(T(13)-.1,suite(lambda c,u,d,t:(c.translate(0,-400),loin(c,u,d,t))))]
cT=[1.0]
def s48():
    VJ={**JEUNE}
    pn=lambda k=.8:(lambda c:pain(c,0,8,k,0))
    def adieu(c,u,d,t):
        cam(c,1.28-.14*ez(u/d),600,1230); ancien(c,t,11.7); valise(c,740,1590,1.0); fig(c,740,1550,.76,ROSE,(-30,-215),(30,-215),assis=1,eyes='o',brow=.7,mouth='s',look=(-.8,-.5),t=t); fig(c,390,1660,1.06,VJ,(-90,-170),(190,-300+14*sin(t*5)),lean=.10,eyes='^',brow=.4,mouth='p',look=(.8,.4),t=t); neige(c,t,90,130); teinte(c,(.80,.74,.90)); glow(c,600,1050,900,(1,.70,.34),.55)
    def reste(c,u,d,t): gp(ROSE,'L',1.0,'m',(-.5,-.1),1,sc=2.45,y=2215)(c,u,d,t)
    def bil(c,u,d,t):
        cam(c,1+.07*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8)
        for i,(x,r_) in enumerate(((330,-.10),(750,.08))): q=ez((u-.15-.3*i)/.35); c.save(); c.translate(x,900+900*(1-q)); c.rotate(r_); box(c,-190,-290,380,580,hx("F2B93B"),22); [el(c,s*190,0,30,30,hx("333B74")) for s in(-1,1)]; txt(c,"BILLET",0,-170,76,hx("5E3A0C")); ln(c,[(-150,-120),(150,-120)],5,hx("A8741E")); txt(c,("ROSE","JULES")[i],0,20,84,hx("A83E3A")); txt(c,"minuit",0,150,56,hx("5E3A0C")); c.restore()
        teinte(c,(.94,.88,.96)); glow(c,540,800,700,(1,.72,.35),.35)
    def rues(c,t,off,n=5):
        ciel(c); el(c,820,300,80,80,hx("FFF3D0"))
        for i in range(n):
            x=i*430-off; box(c,x,560,400,920,MUR[i%6]); c.move_to(x-14,560); c.line_to(x+200,400); c.line_to(x+414,560); c.close_path(); src(c,mix(MUR[i%6],NUIT,.55)); c.fill(); ln(c,[(x-12,556),(x+200,396),(x+412,556)],14,hx("E8ECFA")); [fen(c,x+60+q*180,650,90,120,0) for q in(0,1)]; box(c,x+40,880,320,70,hx("20284C"),10); txt(c,("ÉPICERIE","CAFÉ","BOUCHERIE","PRIMEUR","TABAC")[i%5],x+200,932,48,hx("C9B88A")); box(c,x+50,980,300,470,hx("3A4470"),6); [ln(c,[(x+54,1000+j*34),(x+346,1000+j*34)],6,hx("2A3258")) for j in range(14)]; c.save(); c.translate(x+200,1170); c.rotate(-.08+.03*i); box(c,-110,-44,220,88,hx("D2553F"),12); txt(c,"FERMÉ",0,20,58,(1,1,1)); c.restore()
        gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))])
    def ferm(c,u,d,t): cam(c,1.02,540,1150); rues(c,t,u*430); fig(c,540,1690,1.08,VJ,(-100,-210),(100,-210),eyes='O',brow=1.2,mouth='o',look=(.8,-.1),lean=.10,t=t,pas=t*13); neige(c,t,120,320,(4,10)); teinte(c,(.56,.60,.92)); glow(c,540,1250,620,(1,.75,.45),.35)
    def rate(c,u,d,t):
        k=ez(u/d); cam(c,1.0+.12*k,540,1150); ancien(c,t,12.05); q=u/d; train(c,1900+900*q*q,1470,1,1.0) if q<.9 else None; X=min(430,120+560*u); fig(c,X,1660,1.06,VJ,(-90,-170) if X>=430 else (-100,-230),(150,-330) if X>=430 else (100,-230),eyes='O',brow=1.5,mouth='o',look=(.9,0),t=t,pas=None if X>=430 else t*12); neige(c,t,130,220); teinte(c,(.54,.58,.90)); glow(c,1080,1300,600*(1-q)+100,(1,.72,.35),.6)
    def saisons(c,u,d,t):
        n=int(min(.999,u/d)*8); cam(c,1.10+.06*u/d,560,1180); ancien(c,t,(n*2.7)%12); banq(c,560,1590); vj=n>=3; P_={**(VIEUX if vj else VJ)}; 
        if n in(2,): P_={**VJ,'barbe':1}
        if n in(3,4): P_={**VIEUX,'chev':hx("8A7A6E")}
        fig(c,560,1610,1.04,P_,(-40,-190),(40,-190),assis=1,eyes='o' if n<4 else 's',brow=.8,mouth='m',look=(-.8+1.6*(n%2),0),t=t); m=n%4
        if m==0: neige(c,t,110,160)
        elif m==1: [el(c,(rn(i,1)*1180+t*60)%1180-50,(rn(i,2)*1500+t*150)%1500,9,6,hx("F3A6C0"),.9,t*2+i) for i in range(50)]
        elif m==3: [el(c,(rn(i,1)*1180+t*90)%1180-50,(rn(i,2)*1500+t*220)%1500,14,8,hx("D9762E"),.9,t*3+i) for i in range(50)]
        teinte(c,((.62,.66,.94),(.80,.74,.94),(.92,.80,.80),(.90,.70,.66))[m]); glow(c,540,900,760,(1,.72,.34),.45)
    def face(c,u,d,t): cam(c,1.0+.16*ez(u/d),540,1200); ancien(c,t); valise(c,770,1590,1.0); fig(c,770,1550,.76,ROSE,(-30,-215),(30,-215),assis=1,eyes='O',brow=.7,mouth='m',look=(-.8,-.4),t=t); fig(c,330,1660,1.08,VIEUX2,(-54,-190),(54,-190),eyes='L',brow=1.4,mouth='t',look=(.8,.3),t=t); neige(c,t,90,120); teinte(c,(.70,.68,.92)); glow(c,560,1050,860,(1,.72,.34),.55)
    def expl(c,u,d,t):
        gp(VIEUX2,'O' if u<d*.7 else 's',1.2,'p' if u<d*.2 else 'm',(.7*sin(u*2.4),-.3),1)(c,u,d,t)
        for i,(L,w,x,y,r_) in enumerate(((["la neige !"],"neige",280,420,-.10),(["les magasins","fermés !"],"magasins",760,560,.08),(["l'horloge","en retard !"],"l'horloge",330,800,-.05))):
            q=ez((t-mt(6,w)+.15)/.25)
            if q>0: c.save(); c.translate(x,y+8*sin(t*2+i)); c.rotate(r_); c.scale(.62*q,.62*q); papier(c,620,300,lignes=0); ecrit(c,L,-20 if len(L)>1 else 24,84,k=1,pas=96); c.restore()
    def pard(c,u,d,t):
        k=t>mt(7,"pardon")-.1; gp(VIEUX2,'L' if not k else '-',1.6,'m' if not k else 'p',(.2,.4),1,sc=2.6,y=2270)(c,u,d,t); [el(c,540+s*95,1200+((t*110+s*50)%170),12,18,hx("BFE3FF"),.9) for s in(-1,1)] if k else None
    def poche(c,u,d,t):
        k=ez((t-mt(9,"restait")+.2)/.5); cam(c,1.08+.12*ez(u/d),540,1200); ancien(c,t); fig(c,540,1690,1.3,{**GUSV,'sockh':52},(-90,-170),(64+66*k,-190-90*k),eyes='s' if k<.5 else '^',brow=.4,mouth='m' if k<.5 else 's',look=(.4,.8) if k<.5 else (0,0),t=t,obj=(1,pn(1.0)) if k>.1 else None); neige(c,t,80,120); teinte(c,(.76,.72,.92)); glow(c,710,1330,430,(1,.72,.32),.25+.5*k)
    def part(c,u,d,t):
        cam(c,1.40-.26*ez(u/d),540,1240); ancien(c,t); banq(c,540,1590); fig(c,400,1610,1.02,VIEUX2,(-60,-190),(84,-250),assis=1,eyes='^' if u>d*.3 else 'L',brow=.8,mouth='s',look=(.7,.2),t=t,obj=(1,lambda c:pain(c,0,6,.9,0))); fig(c,680,1610,.80,ROSE,(-84,-250),(50,-190),assis=1,eyes='^',brow=.4,mouth='S',look=(-.8,-.3),t=t+1,obj=(0,lambda c:pain(c,0,6,.9,0))); neige(c,t,80,100); teinte(c,(.86,.80,.94)); glow(c,540,1200,900,(1,.68,.32),.62)
    def ptes(c,u,d,t):
        k=ez((t-mt(11,"refermées")+.4)/.7); cam(c,1.05+.05*u/d,540,1120); gv(c,-300,2300,[(0,hx("A83E3A")),(1,hx("6E2A2E"))]); box(c,-300,1180,1700,40,hx("F0DDB6")); box(c,200,420,680,1200,hx("5E2428"),30); c.save(); c.rectangle(230,450,620,1140); c.clip(); gv(c,400,1600,[(0,hx("8A5A68")),(1,hx("5A3850"))]); glow(c,540,760,640,(1,.75,.4),.6); fig(c,430,1610,1.12,VIEUX2,(-54,-190),(90,-200),eyes='^',brow=.4,mouth='s',look=(.3,0),t=t); fig(c,680,1610,.84,ROSE,(-90,-240),(90,-330+20*sin(t*8)),eyes='^',brow=.4,mouth='S',look=(0,0),t=t)
        for s in(-1,1): x=230-310*(1-k) if s<0 else 540+310*(1-k); box(c,x,450,310,1140,hx("B9524A")); box(c,x+45,540,220,420,hx("FFD79A"),20,.55); ln(c,[(x+(310 if s<0 else 0),450),(x+(310 if s<0 else 0),1590)],8,hx("5E2428"))
        c.restore(); neige(c,t,80,130); teinte(c,(.86,.80,.90)); glow(c,540,900,700,(1,.72,.4),.35)
    def seul(c,u,d,t): q=u/d; cam(c,1.18-.18*ez(q),540,1200); ancien(c,t); train(c,1500+1300*q*q,1470,1,1.0) if q<.8 else None; fig(c,430,1660,1.08,{**GUSV,'sockh':52},(-90,-170),(70,-255),eyes='O',brow=1,mouth='o',look=(.9,0) if q<.6 else (.4,.7),t=t,obj=(1,lambda c:(c.translate(0,50),montre(c,.34,t)))); neige(c,t,120,170); teinte(c,(.56,.60,.92)); glow(c,540,900,700,(1,.72,.34),.45)
    def der(c,u,d,t):
        cam(c,1.0+.07*ez(u/d)); flou(c,t,hx("0E1433"),hx("39427E")); q=ez(u/(d*.8)); X=830; c.save(); c.translate(X,1560); c.scale(1+.25*q,1+.25*q); c.translate(-X,-1560); sh(c,[(X-86,1700),(X-96,1330),(X-60,1210),(X+60,1210),(X+96,1330),(X+86,1700)],hx("0B0F28"),.92); el(c,X,1120,74,82,hx("0B0F28"),.92); sh(c,[(X-92,1086),(X-62,1022),(X+62,1022),(X+92,1086)],hx("0B0F28"),.92); c.restore(); neige(c,t,60,120,(4,9),.8)
        fig(c,430,2200,2.35,GUSV,(-60,-150),(60,-150),eyes='O',brow=1,mouth='m' if t<mt(13,"gare") else 'o',look=(.95*ez((t-mt(13,"derrière")-.4)/.4),-.05),t=t); neige(c,t,12,190,(9,17),.8,3); teinte(c,(.86,.84,1)); glow(c,X,1100,520,(1,.72,.38),.40)
    AMB[:]=[('vent',0,T(9),.9),('train',mt(3,"train")-.6,T(4),.9),('tic',T(4),T(5),1.2),('train',T(12)-.2,mt(12,"montre"),.9),('vent',T(9),DUR,.7)]; FX.extend([(T(2)-.1,'page'),(T(3)+.1,'toc'),(T(5)-.1,'myst'),(mt(6,"neige")-.15,'page'),(mt(6,"magasins")-.15,'page'),(mt(6,"l'horloge")-.15,'page'),(mt(9,"restait")-.1,'clo'),(T(10)-.1,'clo'),(mt(11,"refermées")+.1,'clac'),(T(13)-.1,'myst')]); MUS.update(creux=[(T(7)-.2,mt(8,"demandé"),.03)]); creux(T(12)-.1)
    return [(0,adieu),(mt(1,"c'est")-.1,reste),(T(2)-.1,bil),(mt(2,"parti")-.5,lambda c,u,d,t:(cam(c,1.02,540,1150),rues(c,t,200+u*300),fig(c,540,1690,1.08,VJ,(-100,-210),(100,-210),eyes='o',brow=.4,mouth='s',look=(.8,0),t=t,pas=t*11),neige(c,t,100,200),teinte(c,(.62,.64,.92)),glow(c,540,1250,620,(1,.75,.45),.4))),(T(3)-.1,ferm),(mt(3,"quand")-.15,rate),(T(4)-.1,saisons),(T(5)-.1,face),(T(6)-.1,expl),(T(7)-.1,pard),(T(8)-.1,gp(ROSE,'o',.6,'m',(-.2,-.2),1,sc=2.45,y=2215)),(mt(8,"tu")-.15,gp(ROSE,'O',.9,'p',(-.2,-.3),1,sc=2.6,y=2270)),(T(9)-.1,poche),(T(10)-.1,part),(T(11)-.1,ptes),(T(12)-.1,seul),(T(13)-.1,sus(1,1.06,der,.18)),(T(14)-.1,suite(der))]
