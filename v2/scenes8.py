# épisodes 61 à 63 : le petit frère inventé, le vélo du samedi, les douze assiettes
NOE=dict(haut=hx("7A5AA8"),bas=hx("4A5A6E"),peau=hx("D9A07A"),chev=hx("2E1F1C"),chau=hx("E9E2D0"),coupe=1)
NOEA={**NOE,'manteau':1,'barbe':1,'chau':hx("2A2226"),'bas':hx("38405C"),'ech':hx("E3AE3E")}
SOLJ={**SOL,'chev':hx("5A4650")}
HOM=dict(haut=hx("5E7A54"),bas=hx("4A4038"),peau=hx("E8B48E"),chev=hx("A9A4A6"),chau=hx("2A2226"),coupe=1,moust=1,manteau=1,ech=hx("B5503C"))
HOMJ={**HOM,'chev':hx("4A3428"),'ech':None,'manteau':0}
FIL=dict(haut=hx("E9A33A"),bas=hx("4A6FA5"),peau=hx("E8B48E"),chev=hx("8A4A2A"),chau=hx("D2553F"),coupe=1,nattes=1)
FILA={**FIL,'nattes':0,'long':1,'haut':hx("3F7A86"),'chau':hx("2A2226")}
GM=dict(haut=hx("3F6EA8"),bas=hx("3F6EA8"),peau=hx("F0C3A4"),chev=hx("E6E3E8"),chau=hx("3A2A3E"),chignon=1,robe=1)
def groupe_a(c,a,f):
    """dessine f avec une transparence a"""
    if a<=0: return
    c.push_group(); f(); c.pop_group_to_source(); c.paint_with_alpha(min(1,a))
def herbe(c,y=1480): gv(c,y,2300,[(0,hx("A9C77A")),(1,hx("6E9A5A"))])
def arbre(c,x,y,k=1,t=0,col="86B35E"):
    c.save(); c.translate(x,y); c.scale(k,k); box(c,-24,-360,48,360,hx("7A5440"),8); [el(c,X+6*sin(t+X),Y,R,R*.92,mix(hx(col),(0,0,0),.08*(j%2))) for j,(X,Y,R) in enumerate(((-110,-400,120),(110,-400,120),(0,-500,150),(-50,-340,100),(70,-350,100)))]; [el(c,X,Y,11,11,hx("F3A6C0")) for X,Y in((-130,-440),(40,-560),(120,-380),(-30,-420),(-60,-550),(80,-460))]; c.restore()
def recre(c,t,tour_=0):
    """cour de récréation au printemps"""
    gv(c,-300,1500,[(0,hx("7FB6E6")),(.7,hx("CFE6F2")),(1,hx("FFF0D0"))]); [sh(c,[(x-110+t*6,y),(x-40+t*6,y-34),(x+40+t*6,y-28),(x+120+t*6,y),(x+t*6,y+14)],(1,1,1),.85) for x,y in((200,380),(820,300))]
    box(c,-300,760,1100,730,hx("D98F6A")); c.move_to(-340,760); c.line_to(250,590); c.line_to(840,760); c.close_path(); src(c,hx("8A4A46")); c.fill(); rr(c,90,800,330,86,14); src(c,hx("33405E")); c.fill(); txt(c,"ÉCOLE",255,866,64,hx("F6EBD8"))
    for x in(-60,110,280,450,620):
        box(c,x,960,118,190,hx("FBF6EC"),8); box(c,x+10,970,98,170,hx("8FC0DC"),4); ln(c,[(x+59,970),(x+59,1140)],6,hx("FBF6EC"))
    arbre(c,950,1490,1.25,t); gv(c,1480,2300,[(0,hx("D9C3A0")),(1,hx("B08E6A"))]); [ln(c,[(x,1490),(x+(x-540)*1.0,2300)],6,(1,1,1),.35) for x in(120,960)]
def mur_(c,t):
    """le mur de la cour, vu de près"""
    gv(c,-300,1480,[(0,hx("E0A27C")),(1,hx("C47A5A"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*100,158,88,hx("E9B48E") if rn(i*31+j,30)<.5 else hx("B86E50"),6,.35) for i in range(11) for j in range(17) if rn(i*17+j,31)<.5]; gv(c,1480,2300,[(0,hx("D9C3A0")),(1,hx("B08E6A"))]); box(c,-300,1470,1700,18,hx("A8644A"))
def sacdos(c,x,y,k=1,col="4E9A92"): c.save(); c.translate(x,y); c.scale(k,k); rr(c,-70,-330,140,170,34); src(c,hx(col)); c.fill(); c.restore()
def joue(c,x,y,k,p,t,i=0,**z): fig(c,x,y+8*abs(sin(t*9+i)),k,p,(-120,-260+50*sin(t*10+i)),(120,-260-50*sin(t*10+i)),**{**dict(eyes='^',brow=.4,mouth='S',pas=t*11+i,t=t+i),**z})
def perron(c,t,o=1,lum=1):
    """une maison de village, la porte ouverte"""
    gv(c,-300,1480,[(0,hx("7A86A8")),(1,hx("A89AB0"))]); [box(c,-300+i*190+(95 if j%2 else 0),-200+j*116,172,100,hx("8E98B8"),10,.5) for i in range(10) for j in range(15) if rn(i*31+j,33)<.45]; fen(c,110,760,170,230,.7); box(c,410,690,440,800,hx("F2F5FF"),10); box(c,440,720,380,770,mix(hx("3A2A3E"),hx("E9B06A"),lum),4); glow(c,630,1060,520,(1,.72,.36),.45*lum); w=380*(1-.84*o); c.move_to(820,720); c.line_to(820-w,720-10*o); c.line_to(820-w,1486+16*o); c.line_to(820,1486); c.close_path(); src(c,hx("C9573F")); c.fill(); gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); box(c,390,1478,480,26,hx("DDE3F4"),8)
def cle1(c,k=1,rot=0,col="E3AE3E"): c.save(); c.rotate(rot); c.scale(k,k); g=hx(col); el(c,0,30,30,30,g); el(c,0,30,13,13,hx("3A2A3E")); box(c,-8,54,16,110,g,5); box(c,4,126,30,12,g,3); box(c,4,148,24,12,g,3); c.restore()
def trousseau(c,t,k=1):
    c.save(); c.scale(k,k); c.arc(0,0,62,0,2*pi); c.set_line_width(12); src(c,hx("AEB6CC")); c.stroke(); [cle1(c,1.0,a+.10*sin(t*7+i*1.7),q) or 0 for i,(a,q) in enumerate(((-.95,"C9CCD8"),(-.5,"E3AE3E"),(-.1,"B87333"),(.3,"C9CCD8"),(.7,"E3AE3E"),(1.1,"B87333")))]; c.restore()
def nounours(c,x,y,k=1,col="B5835A"): c.save(); c.translate(x,y); c.scale(k,k); b=hx(col); d=mix(b,(1,1,1),.35); [el(c,s*40,-16,26,20,b) for s in(-1,1)]; el(c,0,-50,50,54,b); el(c,0,-44,28,32,d); [el(c,s*36,-140,17,17,b) for s in(-1,1)]; el(c,0,-112,46,42,b); el(c,0,-102,20,15,d); [el(c,s*17,-118,5,6,hx("2A1D22")) for s in(-1,1)]; el(c,0,-107,7,5,hx("2A1D22")); c.restore()
def parapl(c,x,y,k=1,col="C0455A"): c.save(); c.translate(x,y); c.scale(k,k); ln(c,[(0,0),(0,-190)],9,hx("3A2A3E")); sh(c,[(-16,-30),(16,-30),(30,-150),(0,-200),(-30,-150)],hx(col)); c.restore()
def etqf(c,x,y,a=0): c.save(); c.translate(x,y); c.rotate(a); ln(c,[(0,-26),(0,0)],3,hx("EBD5A6")); box(c,-24,0,48,28,hx("F3E4C0"),4); ln(c,[(-14,10),(14,10)],3,hx("8A6A5A")); ln(c,[(-14,18),(6,18)],3,hx("8A6A5A")); c.restore()
def rayon_(c,x0,x1,y,i0,t):
    """une étagère et ce que les gens n'ont pas pu jeter"""
    box(c,x0,y,x1-x0,22,hx("8A5F42"),4); n=int((x1-x0)/128)
    for j in range(n):
        x=x0+74+j*128; q=(i0+j)%9
        if q==0: nounours(c,x,y,.86)
        elif q==1: valise(c,x,y,.38,hx("7A4A5E"))
        elif q==2: carton(c,x,y,.48)
        elif q==3: parapl(c,x,y,.8)
        elif q==4: horloge(c,x,y-56,42,10.2)
        elif q==5: c.save(); c.translate(x,y-30); c.rotate(-1.15); c.scale(.55,.55); guitare(c); c.restore()
        elif q==6: [box(c,x-44,y-22*(i+1),88-10*i,20,hx(z),3) for i,z in enumerate(("8E4A3A","4E6A8A","C9A24A","5A7A4E"))]
        elif q==7: chaisette(c,x,y,.48)
        else: telcad(c,x,y,.5)
        etqf(c,x+36,y+6,.1*sin(t+j))
def hangar(c,t,centre=1,lum=1):
    """le hangar des choses qu'on n'arrive pas à jeter"""
    gv(c,-300,1480,[(0,hx("2E2A44")),(1,hx("6A5662"))]); [ln(c,[(x,-300),(x,1480)],5,hx("262238"),.5) for x in range(-280,1400,90)]; [ln(c,[(540,150),(x,420)],18,hx("3A3048")) for x in(-300,1380)]; ln(c,[(-300,420),(1400,420)],18,hx("3A3048")); el(c,540,290,80,80,hx("3A3048")); el(c,540,290,64,64,mix(hx("3A4C8A"),hx("FFE6B0"),lum))
    for r in range(4): rayon_(c,-240,330,640+r*230,r*4,t); rayon_(c,750,1320,640+r*230,r*4+6,t)
    [box(c,x,440,20,1050,hx("6E4A34"),3) for x in(326,736)]; gv(c,1470,2300,[(0,hx("7A5E58")),(1,hx("3A2C38"))]); [ln(c,[(x,1474),(x+(x-540)*1.2,2300)],5,hx("5A4448"),.6) for x in range(-300,1500,160)]
    if lum: c.move_to(490,300); c.line_to(590,300); c.line_to(860,1900); c.line_to(220,1900); c.close_path(); g=K.LinearGradient(0,300,0,1900); g.add_color_stop_rgba(0,1,.9,.66,.34*lum); g.add_color_stop_rgba(1,1,.9,.66,0); c.set_source(g); c.fill(); poudre(c,t,34,.8)
def roue(c,x,y,r,a,pn=1,rou=0):
    """roue ; pn : pneu gonflé (1) ou à plat (0)"""
    c.save(); c.translate(x,y); c.save(); c.scale(1,1-.03*(1-pn)); el(c,0,0,r,r,hx("2A2638")); c.restore();
    if pn<1: el(c,0,r*.93,r*.52*(1.1-.3*pn),r*.12*(1.2-pn),hx("2A2638"))
    el(c,0,0,r*.84,r*.84,hx("E8E2D6")); el(c,0,0,r*.76,r*.76,hx("8A90A8")); el(c,0,0,r*.74,r*.74,hx("D9DCEA"),.55); [ln(c,[(0,0),(r*.76*cos(a+i*pi/5),r*.76*sin(a+i*pi/5))],3,hx("F6F6FF")) for i in range(10)]; el(c,0,0,r*.12,r*.12,hx("AEB6CC")); c.restore()
def velo(c,x,y,k=1,a=0,pn=1,rou=0,fl=1,ped=0,rot=0):
    """petit vélo rouge ; y = sol, a = angle des roues, rou = rouille"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k*fl,k); R=mix(hx("D9402F"),hx("9A5A3A"),rou*.55); D=mix(R,(0,0,0),.25); roue(c,-150,-88,88,a,pn); roue(c,160,-88,88,a,pn)
    ln(c,[(-150,-88),(-20,-96),(-62,-214),(-150,-88)],15,R); ln(c,[(-62,-214),(104,-226),(-20,-96)],17,R); ln(c,[(160,-88),(112,-210),(98,-286)],17,R); ln(c,[(98,-286),(66,-306),(40,-300)],13,hx("AEB6CC")); ln(c,[(54,-303),(24,-298)],20,hx("F6EBD8")); ln(c,[(-62,-214),(-74,-256)],13,hx("AEB6CC")); sh(c,[(-132,-266),(-40,-272),(-22,-258),(-60,-244),(-126,-240)],hx("4A3428"))
    [ln(c,[(-20+s*38*cos(ped),-96+s*38*sin(ped)),(-20,-96)],9,D) or box(c,-20+s*38*cos(ped)-18,-102+s*38*sin(ped),36,11,hx("2A2638"),4) for s in(-1,1)]; el(c,-20,-96,24,24,D); cu(c,[(214,-166),(160,-192),(84,-136)],12,R); cu(c,[(-236,-140),(-190,-186),(-96,-166)],12,R); el(c,112,-300,13,13,hx("E3AE3E")); [cu(c,[(26,-298),(6+j*6+6*sin(a*2+j),-274+j*10),(-4+12*sin(a*2+j),-246+j*12)],5,hx(q)) for j,q in enumerate(("F2B93B","6FBFB0","F3A6C0"))]
    if rou: [el(c,X,Y,9,6,hx("7A4526"),.8*rou) for X,Y in((-90,-150),(20,-218),(60,-170),(128,-180),(-40,-120),(-110,-118))]
    c.restore()
def cycl(c,x,y,k,p,t,v=9,**z):
    """un enfant sur le vélo"""
    velo(c,x,y,k*1.12,t*v,1,0,1,t*v*.8); fig(c,x-58*k,y-118*k,k*.84,p,(70,-250),(150,-262),**{**dict(assis=1,eyes='^',brow=.4,mouth='S',look=(.7,0),t=t,pas=t*v*.8,lean=.06),**z})
def parcf(c,t,v=0,sep=1):
    """allée d'un parc en été, qui défile"""
    gv(c,-300,1500,[(0,hx("86BDE8")),(.7,hx("D6EAF0")),(1,hx("FFF0CC"))]); [sh(c,[((x-t*v*.1)%1500-200-110,y),((x-t*v*.1)%1500-200-40,y-34),((x-t*v*.1)%1500-200+40,y-28),((x-t*v*.1)%1500-200+120,y),((x-t*v*.1)%1500-200,y+14)],(1,1,1),.85) for x,y in((200,420),(820,330))]
    [sh(c,[(x-360,1500),(x,1180),(x+360,1500)],hx("9CC07A")) for x in((i*420-t*v*.3)%1680-300 for i in range(4))]; herbe(c,1440); [arbre(c,(i*390-t*v)%1560-240,1500,1.05,t,("86B35E","9ABF62")[i%2]) for i in range(4)]; gv(c,1560,1900,[(0,hx("EAD6AE")),(1,hx("D9BE90"))]); herbe(c,1880); [el(c,(i*130-t*v*1.5)%1430-150,1530+16*(i%2),9,9,hx(("F2B93B","FFFFFF","F08BB0")[i%3])) for i in range(11)]
def lacher(c,t,p,man,k,jour=1,fd=("9CC07A","EAD6AE")):
    """gros plan : la main sur la selle, puis elle s'ouvre"""
    gv(c,-300,2300,[(0,hx(fd[0])),(1,hx(fd[1]))]); [ln(c,[((x*260-t*1100)%1500-200,y),((x*260-t*1100)%1500-60,y)],10,(1,1,1),.35) for x,y in((0,380),(2,620),(4,500),(1,1700),(3,1600))]; c.save(); c.translate(240*k+10*sin(t*14),8*sin(t*17)); c.translate(700,0); velo(c,0,2150,3.3,t*9,1,0,1,t*6); a=t*6; ln(c,[(-190,1215),(60,1480),(-66+125*cos(a),1800+125*sin(a))],170,p['bas']); sh(c,[(-370,1270),(-400,900),(-340,100),(-300,-400),(160,-400),(130,300),(100,760),(0,1180),(-120,1290)],p['haut']); ln(c,[(-60,200),(20,800),(150,1120)],120,mix(p['haut'],(0,0,0),.1)); el(c,150,1150,62,56,p['peau']); c.restore()
    x=480-120*k; ln(c,[(-160,1500),(x-120,1330-40*k)],170,mix(man['haut'],(0,0,0),.08)); ln(c,[(x-150,1340-40*k),(x-50,1310-40*k)],110,man['peau']); el(c,x-10,1300-40*k,82,70,man['peau']); [ln(c,[(x+30,1270-40*k+i*26),(x+92+12*(i%2)+36*k,1262-40*k+i*30-60*k*(1-i*.6))],32,man['peau']) for i in range(4)]
def cart_nom(c,x,y,k,nom="GUS",ouv=0):
    """carton fermé avec un prénom ; ouv : rabats qui s'ouvrent"""
    c.save(); c.translate(x,y); c.scale(k,k); b=hx("C99A64"); box(c,-190,-250,380,250,b,8); box(c,-26,-250,52,250,mix(b,(1,1,1),.3)); box(c,-190,-250,380,20,mix(b,(0,0,0),.18),6); [c.move_to(s*190,-250) or c.line_to(s*(4+230*ouv),-250-90*ouv) or c.line_to(s*(30+240*ouv),-280-90*ouv) or c.line_to(s*204,-270) or c.close_path() or src(c,mix(b,(0,0,0),.08)) or c.fill() for s in(-1,1)]; box(c,-130,-176,260,116,hx("F8EBCB"),8); c.select_font_face("Comic Relief",0,1); c.set_font_size(92); e=c.text_extents(nom)[4]; c.move_to(-e/2,-86); src(c,hx("A83E3A")); c.show_text(nom); c.new_path(); c.restore()
AR={**GUSV}
# ---------- 61
def s61():
    def ment(c,u,d,t):
        cam(c,1.06+.07*ez(u/d),540,1150); recre(c,t); fig(c,540,1640,1.0,NOE,(-130,-240),(150,-400-10*sin(t*6)),eyes='^' if u<d*.5 else 'o',brow=.6,mouth='p',look=(.2,0),t=t); [fig(c,x,1740,.86,KIDS[j],(-60,-200),(60,-200),eyes='O',brow=.9,mouth='o',look=(s*.7,-.2),t=t+j) for x,j,s in((190,1,1),(900,0,-1))]; bulle(c,690,790,["J'ai un","grand frère !"],ez((t-mt(1,"grand")+.15)/.25),84,-1); teinte(c,(1,.97,.93)); glow(c,900,300,900,(1,.88,.6),.25)
    def faux_(c,u,d,t):
        k=ez((u-.15)/.8); cam(c,1.02+.08*ez(u/d),540,1050); mur_(c,t); groupe_a(c,.8*(1-k),lambda:(fig(c,760,1650,1.35,{**GARS,'haut':hx("F6EBD8"),'bas':hx("F6EBD8"),'peau':hx("FFF6E4"),'chev':hx("DCC7A0"),'chau':hx("E6D6B4")},(-150,-330),(90,-190),eyes='^',mouth='s',t=t))); fig(c,420,1660,1.15,NOE,(-50,-210),(50,-210),eyes='o',brow=1.4,mouth='m',look=(.8*(1-k)-.1*k,.1+.5*k),t=t); teinte(c,mix((1,.95,.9),(.74,.72,.90),k))
    def arrive(c,u,d,t):
        cam(c,1.05+.06*ez(u/d),540,1200); recre(c,t); k=ez(u/1.2); x=200+300*k; sacdos(c,x-30,1660,.95); fig(c,x,1660,.98,NOE,(-90,-190),(100,-190),eyes='o',brow=1.1,mouth='m',look=(.6,-.3),t=t,pas=t*7 if k<.98 else None); valise(c,x+112,1668,.5,hx("4E6A8A")); etiq(c,x,1010,"Noé","FFE3A0",1.5*ez((t-mt(2,"noé")+.1)/.2)+.001); teinte(c,(1,.96,.92))
    def seul(c,u,d,t):
        cam(c,1.0+.16*ez(u/d),640,1200); mur_(c,t); fig(c,690,1640,1.02,NOE,(-40,-215),(40,-215),eyes='s',brow=1.5,mouth='t',look=(-.3,.6),tilt=.05,t=t); el(c,690,1660,120,18,(0,0,0),.15); [groupe_a(c,.55,lambda i=i:joue(c,(t*260+i*420)%1500-250,1900+30*i,1.15,{**KIDS[i],'haut':hx("4A4A70"),'bas':hx("3A3A58"),'peau':hx("5A5478"),'chev':hx("2E2A48"),'chau':hx("2A2640"),'tab':None},t,i)) for i in range(3)]; teinte(c,(.80,.78,.94))
    def viens(c,u,d,t):
        k=ez(u/.5); cam(c,1.04+.07*ez(u/d),540,1160); mur_(c,t); fig(c,770,1650,.98,NOE,(-50,-210),(50,-210),eyes='O',brow=1.2,mouth='o',look=(-.8,-.2),t=t); fig(c,250-200*(1-k),1700,1.18,GOSSE,(-100,-250),(150*k+40,-330),eyes='^',brow=.5,mouth='S',look=(.8,0),t=t,pas=t*9 if k<.97 else None); ballon(c,250-200*(1-k)-112,1440,58,t*.5); bulle(c,390,830,"Tu viens ?",ez((t-mt(3,"viens")+.2)/.22),100,-1); teinte(c,(1,.96,.92)); glow(c,250,1100,700,(1,.84,.5),.3)
    def foot(c,u,d,t):
        cam(c,1.05,540,1200); recre(c,t); X=540+260*sin(u*2.6); Y=1560-220*abs(sin(u*5.2)); joue(c,300,1650,.98,NOE,t,0,look=(.6,0)); joue(c,800,1670,1.10,GOSSE,t,2,look=(-.6,0)); joue(c,120,1800,.9,KIDS[0],t,4); joue(c,980,1820,.9,KIDS[1],t,5); ballon(c,X,Y,54,t*6); teinte(c,(1,.96,.90)); glow(c,540,900,900,(1,.86,.5),.25)
    def sockg(c,u,d,t):
        cam(c,1.0+.12*ez(u/d),540,1000); gv(c,-300,1300,[(0,hx("CFE6F2")),(1,hx("FFF0D0"))]); gv(c,1260,2300,[(0,hx("D9C3A0")),(1,hx("A88460"))]); el(c,560,1400,330,40,(0,0,0),.18); ballon(c,600,1200,210,.3); ln(c,[(250,-100),(250,1160)],190,GOSSE['bas']); el(c,270,1350,170,80,GOSSE['chau']); ln(c,[(520,-100),(560,640)],190,GOSSE['bas']); ln(c,[(556,640),(590,930)],150,OR); box(c,474,590,180,70,mix(OR,(0,0,0),.18),26); el(c,620,985,175,78,GOSSE['chau'],1,.12); glow(c,580,800,560,(1,.6,.25),.35)
    def montre_(c,u,d,t):
        cam(c,1.05+.06*ez(u/d),540,1180); gv(c,-300,1500,[(0,hx("5A5A9A")),(.6,hx("E59A80")),(1,hx("FFD9A0"))]); [maison(c,x,w,h,i,1480) for i,(x,w,h) in enumerate(((-120,230,520),(860,250,560)))]; tour(c,t,5.5,.0,.6,620,.86); gv(c,1480,2300,[(0,hx("D9B48E")),(1,hx("8A6A6A"))]); joue(c,910+60*u,1590,.62,GOSSE,t,0,look=(.5,0)); fig(c,300,1700,1.14,SOLJ,(-90,-190),(60,-220),eyes='o',brow=.7,mouth='s',look=(.7,.1),t=t); fig(c,580,1700,.84,NOE,(-90,-200),(170,-380),eyes='^',brow=.5,mouth='S',look=(-.5,-.3),t=t); bulle(c,500,860,["Lui, c'est","mon frère !"],ez((t-mt(4,"lui")+.15)/.22),82,1); teinte(c,(1,.90,.86))
    def grav(c,u,d,t):
        k=ez(u/(d*.85)); cam(c,1.0+.10*ez(u/d),540,900); gravee(c,[("Gus",540,760,1)],t,1,(540,880),250); s="et son petit frère"; c.select_font_face("Comic Relief",0,1); c.set_font_size(86); e=c.text_extents(s)[4]; n=int(len(s)*k+.5); w=c.text_extents(s[:n])[4] if n else 0
        for dx,dy,col in((3,4,hx("E0AE80")),(0,0,hx("22121A"))): c.select_font_face("Comic Relief",0,1); c.set_font_size(86); c.move_to(540-e/2+dx,945+dy); src(c,col); c.show_text(s[:n]); c.new_path()
        X=540-e/2+w; Y=930+8*sin(t*30)*(k<1); c.save(); c.translate(X+6,Y); c.rotate(2.5); box(c,-9,-150,18,150,hx("C9CCD8"),4); box(c,-22,-290,44,150,hx("8A5A3E"),14); c.restore(); ln(c,[(X+420,Y+900),(X+190,Y+300)],150,SOL['haut']); el(c,X+140,Y+210,78,70,SOL['peau']); [el(c,X+rn(i,4)*60-30,Y+20+((t*200+i*40)%160),5,5,hx("E0AE80")) for i in range(6) if k<1]
    def lit_(c,u,d,t):
        cam(c,1.16-.06*ez(u/d),540,1100); gravee(c,[("Gus",700,560,1)],t,1,(620,800),150); c.select_font_face("Comic Relief",0,1); c.set_font_size(58); s="et son petit frère"; e=c.text_extents(s)[4]; c.move_to(700-e/2,660); src(c,hx("22121A")); c.show_text(s); c.new_path(); fig(c,370,2040,1.9,GB,(-60,-150),(230,-430),eyes='O',brow=1.1,mouth='o',look=(.8,-.5),t=t,obj=(1,lambda c:(box(c,-4,0,8,40,hx("20181C")),el(c,0,76,30,38,hx("FFD98A"))))); glow(c,810,1290,640,(1,.72,.34),.6)
    def sonne(c,u,d,t):
        o=ez((u-.25)/.5); cam(c,1.05+.05*ez(u/d),540,1180); perron(c,t,o); o>.3 and fig(c,650,1610,1.10,NOEA,(-90,-190),(90,-190),eyes='o',brow=.9,mouth='m',look=(-.7,0),t=t); w=380*(1-.84*o); o<.6 and (c.move_to(820,720),c.line_to(820-w,720-10*o),c.line_to(820-w,1486+16*o),c.line_to(820,1486),c.close_path(),src(c,hx("C9573F")),c.fill()); fig(c,250,1720,1.14,GB,(-90,-190),(150 if o<.5 else 70,-330 if o<.5 else -215),eyes='o',brow=.8,mouth='m',look=(.8,0),t=t); neige(c,t,46,110); teinte(c,(.88,.86,1))
    def excuse(c,u,d,t): gp(GB,'L',1.7,'p',(.5,.1),1,("3A4468","A89AB0"),1,y=2060)(c,u,d,t)
    def normal(c,u,d,t): gp(NOEA,'^' if u<1.0 else 'o',.6,'p',(-.4,0),-1,("5A3A30","E0A060"),0,y=2060)(c,u,d,t)
    def match(c,u,d,t):
        cam(c,1.08,540,1180); recre(c,t); [ln(c,[(620,1560),(620,1180),(1020,1180),(1020,1560)],16,(1,1,1))]; [ln(c,[(x,1184),(x,1556)],2.5,(1,1,1),.5) for x in range(650,1020,36)]; [ln(c,[(622,y),(1018,y)],2.5,(1,1,1),.5) for y in range(1215,1556,36)]; q=ez(u/(d*.55)); fig(c,330,1690,1.16,GOSSE,(-130,-420),(130,-420),eyes='^',brow=.4,mouth='S',look=(.5,0),t=t); ballon(c,430+400*q,1590-420*sin(pi*q*.7),48,t*5); teinte(c,(1,.95,.86))
    def peur_(c,u,d,t):
        k=ez(u/(d*.9)); cam(c,1.05+.12*k,540,1200); parcf(c,t,330); sacdos(c,500,1700,1.1); joue(c,530,1700,1.12,NOE,t,0,look=(.7,0)); box(c,850,1180,20,420,hx('6E4A34')); rr(c,720,1130,280,92,14); src(c,hx('33405E')); c.fill(); txt(c,'ÉCOLE',860,1196,60,hx('F6EBD8')); glow(c,800,700,900,(1,.86,.5),.3*k); teinte(c,(1,.95,.88))
    def cant(c,t): gv(c,-300,1480,[(0,hx("F2E2C4")),(1,hx("F7EEDC"))]); box(c,-300,1130,1700,350,hx("7FB0A8")); box(c,-300,1118,1700,16,hx("FBF6EC")); [fen(c,x,620,210,270,1,hx("BFE0F2")) for x in(90,435,780)]; gv(c,1480,2300,[(0,hx("C9A888")),(1,hx("8A6A58"))])
    def plateau(c,x,y): box(c,x-90,y-14,180,16,hx("E0602A"),8); el(c,x-20,y-20,46,12,(1,1,1)); el(c,x-20,y-28,28,14,hx("E9B04E")); box(c,x+42,y-62,26,46,hx("BFE3FF"),6)
    SE={**FEMME,'haut':hx("3F8A94"),'peau':hx("F0C3A4"),'chev':hx("8A4A2A"),'long':0,'coupe':0,'chignon':1}
    def lec1(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1180); cant(c,t); [fig(c,x,1420,.62,p,(-60,-200),(60,-280+30*sin(t*6+i)),eyes='^',brow=.3,mouth='S',look=(l,0),t=t+i) for i,(x,p,l) in enumerate(((90,GARS,.5),(240,MARC,0),(390,SOEUR,-.5)))]; box(c,10,1290,460,24,hx("9A6A40"),8); fig(c,770,1640,1.08,SE,(-60,-262),(60,-262),eyes='s',brow=1.5,mouth='t',look=(0,.6),t=t); box(c,520,1390,500,34,hx("9A6A40"),12); [box(c,x,1424,26,260,hx("7E5434"),6) for x in(560,954)]; plateau(c,770,1390); teinte(c,(.86,.84,.94))
    def lec2(c,u,d,t):
        k=ez(u/.4); cam(c,1.04+.06*ez(u/d),540,1180); cant(c,t); fig(c,770,1640,1.08,SE,(-60,-262),(60,-262),eyes='O',brow=1,mouth='o' if u<1 else 's',look=(-.8,-.2),t=t); box(c,520,1390,500,34,hx("9A6A40"),12); [box(c,x,1424,26,260,hx("7E5434"),6) for x in(560,954)]; plateau(c,770,1390); fig(c,290-240*(1-k),1700,1.16,GARS,(-90,-190),(150,-340),eyes='^',brow=.5,mouth='S',look=(.8,0),t=t,pas=t*8 if k<.97 else None); bulle(c,420,820,"Tu viens ?",ez((t-mt(7,"viens")+.2)/.22),100,-1); teinte(c,(1,.95,.92)); glow(c,300,900,800,(1,.84,.5),.3)
    def lec3(c,u,d,t):
        cam(c,1.04+.08*ez(u/d),540,1180); cant(c,t); L=((160,GARS,.5),(400,SE,.1),(660,MARC,-.1),(910,SOEUR,-.5)); [fig(c,x,1640,1.04,p,(-70,-262),(70,-262 if i%2 else -380-30*sin(t*7)),eyes='^',brow=.3,mouth='S',look=(l,0),tilt=.05*sin(t*4+i),t=t+i) for i,(x,p,l) in enumerate(L)]; box(c,-60,1390,1200,36,hx("9A6A40"),12); [plateau(c,x,1390) for x in(160,400,660,910)]; teinte(c,(1,.95,.88)); glow(c,540,900,900,(1,.84,.45),.35)
    def cles(c,u,d,t):
        k=ez(u/.5); cam(c,1+.07*u/d); flou(c,t,hx("4A3038"),hx("C98A5A")); fig(c,400,2060,2.0,NOEA,(-60,-150),(190,-430*k-150*(1-k)),eyes='o',brow=.8,mouth='s',look=(.7,-.1),t=t); c.save(); c.translate(790,1180+560*(1-k)); c.rotate(.08*sin(t*5)); trousseau(c,t,1.7); c.restore(); el(c,786,1086+560*(1-k),52,44,NOEA['peau']); glow(c,800,1100,620,(1,.8,.4),.35)
    def garde(c,u,d,t):
        k=ez(u/(d*.8)); cam(c,1.34-.28*k,540,1060); hangar(c,t); fig(c,430,1640,.92,NOEA,(-150,-330),(90,-190),eyes='^',brow=.5,mouth='p',look=(.4,0),t=t); fig(c,690,1660,.95,GB,(-60,-200),(60,-200),eyes='O',brow=1,mouth='o',look=(.3*sin(t*2),-.6),t=t); teinte(c,(.94,.88,.94))
    def cart(c,u,d,t):
        q=min(1,u/d); cam(c,1.05+.20*ez(q),540,1150,540,790); hangar(c,t); box(c,330,1440,420,40,hx("6E4A34"),6); cart_nom(c,540,1440,1.15); teinte(c,(.72,.66,.80)); glow(c,540,1260,640,(1,.76,.38),.6)
    AMB[:]=[('vent',T(4),mt(4,"gravé")-.3,.4),('vent',mt(5,"sonné")-.3,T(6),.8),('feu',T(8),DUR,.4)]; FX.extend([(mt(1,"grand")-.1,'clo'),(mt(1,"faux")-.2,'myst'),(mt(3,"viens")-.1,'clo'),(mt(3,"manque"),'clac'),(mt(3,"joueur"),'clac'),(mt(4,"gravé")+.1,'clac'),(mt(4,"gravé")+.5,'clac'),(mt(5,"sonné")-.2,'clo'),(mt(6,"match"),'clac'),(mt(7,"viens")-.1,'clo'),(mt(8,"trousseau")-.1,'clac'),(mt(8,"garde")-.2,'porte'),(mt(9,"carton")-.2,'myst')]); MUS.update(style='tendre',creux=[(mt(2,"récré")-.2,T(3)-.1,.06)]); creux(T(9)-.1)
    return [(0,ment),(mt(1,"c'était")-.1,faux_),(T(2)-.1,arrive),(mt(2,"récré")-.35,seul),(T(3)-.1,viens),(mt(3,"manque")-.3,foot),(mt(3,"ce",-1)-.1,sockg),(T(4)-.1,montre_),(mt(4,"gravé")-.55,grav),(T(5)-.1,lit_),(mt(5,"sonné")-.35,sonne),(mt(5,"pardon")-.1,excuse),(T(6)-.1,normal),(mt(6,"pour")-.1,match),(mt(6,"pour",1)-.1,peur_),(T(7)-.1,lec1),(mt(7,"dis-lui")-.1,lec2),(mt(7,"changer")-.5,lec3),(T(8)-.1,cles),(mt(8,"garde")-.3,garde),(T(9)-.1,sus(1,1.05,cart,.15)),(T(10)-.1,suite(cart))]
# ---------- 62
def telesc(c,k=1,rot=-.5):
    """longue-vue sur pied"""
    c.save(); c.scale(k,k); [ln(c,[(0,-190),(s*90,0)],13,hx("7E5434")) for s in(-1,0,1)]; c.translate(0,-200); c.rotate(rot); box(c,-130,-26,190,52,hx("B87333"),10); box(c,50,-36,120,72,hx("C99A3A"),10); box(c,-170,-17,50,34,hx("8E5A2A"),6); box(c,160,-42,20,84,hx("8E5A2A"),6); c.restore()
def toile(c,x,y,k): c.save(); c.translate(x,y); c.scale(k,k); [ln(c,[(0,0),(150*cos(a),150*sin(a))],2.5,(1,1,1),.5) for a in(0,.4,.8,1.2,1.57)]; [cu(c,[(r*cos(a),r*sin(a)) for a in(0,.4,.8,1.2,1.57)],2.5,(1,1,1),.5) for r in(45,85,125)]; c.restore()
def regonfle(c,x,y,q): c.save(); c.translate(x,y); box(c,-60,-14,120,14,hx("2A2638"),5); box(c,-22,-190,44,180,hx("E3AE3E"),8); box(c,-6,-250-70*q,12,80+70*q,hx("AEB6CC")); box(c,-64,-268-70*q,128,24,hx("8E3B45"),12); c.restore()
def s62():
    def vis_(c,u,d,t):
        cam(c,1.10+.10*ez(u/d),540,1180); hangar(c,t); box(c,500,1560,420,44,hx("6E4A34"),8); velo(c,700,1562,1.05,.4,0,1); fig(c,270,1700,1.10,{**HOM,'casq':None},(-50,-215),(60,-225),assis=1,eyes='L' if u>d*.5 else 'o',brow=1.0,mouth='s',look=(.8,0),t=t,obj=(1,lambda c:([ln(c,[(0,20),(x,-66)],6,hx("5E8A4E")) for x in(-26,0,26)],[el(c,x,y,19,18,hx(q)) for x,y,q in((-28,-74,"F2B93B"),(0,-92,"F08BB0"),(28,-74,"FFFFFF"))]))); glow(c,700,1350,520,(1,.84,.5),.35)
    def depot(c,u,d,t):
        q=u/d; cam(c,1.30,540+330*(1-2*ez(q)),900); hangar(c,t); [(box(c,x-130,1490-h,260,h,hx(co),8),box(c,x-130,1490-h,260,h*.2,mix(hx(co),(0,0,0),.2),8)) for x,h,co in((540,170,"8A6242"),)]; nounours(c,540,1322,1.5); etqf(c,600,1290,.1*sin(t)); glow(c,540,1200,600,(1,.84,.5),.3)
    def assoit(c,u,d,t):
        cam(c,1.0+.05*ez(u/d),540,1180); hangar(c,t); k=ez((t-mt(2,"repart")+.25)/.3); velo(c,760,1640,.95,.4,0,1)
        if k<.5: fig(c,300,1690,1.08,HOM,(-50,-215),(50,-215),assis=1,eyes='s',brow=1.2,mouth='m',look=(.8,0),t=t)
        else: chaisette(c,300,1690,.9); fig(c,300-420*ez((t-mt(2,"repart")-.05)/.9),1700,1.10,HOM,(-90,-190),(90,-190),eyes='s',brow=1.4,mouth='t',look=(-.8,.3),t=t,pas=t*6)
        teinte(c,(.84,.80,.92))
    def demande(c,u,d,t):
        cam(c,1.06+.06*ez(u/d),540,1180); hangar(c,t); velo(c,545,1640,.80,.4,0,1); fig(c,860,1700,1.12,GB,(-90,-190),(-60,-270),eyes='o',brow=.7,mouth='p',look=(-.7,.1),t=t); fig(c,220,1700,1.10,HOM,(-50,-215),(50,-215),eyes='o',brow=.9,mouth='m',look=(.8,0),t=t); glow(c,545,1400,520,(1,.84,.5),.3)
    def fille(c,u,d,t): gp(HOM,'^' if u<.9 else 'L',.9,'p',(.2,.1),1,("3A3048","8A6A62"),0,y=2060)(c,u,d,t)
    def apprend(c,u,d,t):
        cam(c,1.10+.04*ez(u/d),540,1300); parcf(c,t,300); cycl(c,600,1740,1.0,FIL,t,6,eyes='O',brow=1,mouth='o',lean=.05*sin(t*6)); fig(c,250,1770,1.08,HOMJ,(-90,-190),(210,-310),eyes='^',brow=.5,mouth='S',look=(.8,0),t=t,pas=t*9); teinte(c,(1,.90,.74)); glow(c,800,500,900,(1,.84,.5),.35)
    def trente(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,960); table_(c); c.save(); c.translate(540,900); c.rotate(-.04); portrait(c,0,0,FILA,1.9); c.restore(); etiq(c,540,1370,"30 ans","FFE3A0",1.7*ez((t-mt(3,"trente")+.1)/.2)+.001) if 0 else None; glow(c,820,400,800,(1,.8,.45),.3)
    def tenais(c,u,d,t):
        cam(c,1.04+.04*ez(u/d),540,1300); parcf(c,t,520); cycl(c,640,1740,1.0,FIL,t,9,brow=.6); fig(c,300,1770,1.10,HOMJ,(-120,-250),(200,-310),eyes='o',brow=.7,mouth='S',look=(.8,0),lean=.10,t=t,pas=t*12); teinte(c,(1,.90,.74)); glow(c,800,500,900,(1,.84,.5),.35)
    def lache1(c,u,d,t): lacher(c,t,FIL,HOMJ,ez((t-mt(4,"lâché")+.15)/.5)); teinte(c,(1,.90,.74))
    def envole(c,u,d,t):
        q=ez(u/d); cam(c,1.06,540,1260); parcf(c,t,420); fig(c,210-130*q,1770,1.06-.16*q,HOMJ,(-130,-430-20*sin(t*9)),(130,-430+20*sin(t*9)),eyes='^',brow=.5,mouth='S',look=(.7,0),t=t); cycl(c,620+110*q,1740,1.02,FIL,t,10); teinte(c,(1,.90,.74)); glow(c,800,500,900,(1,.84,.5),.4)
    def pense(c,u,d,t): gp(GB,'O',.9,'o',(.5,-.7),1,("3A3048","8A6A62"),0,hr=(70,-330),y=2060)(c,u,d,t)
    def courr(c,t,f,k=1,h=7.95):
        """une rue du village le matin, qui défile"""
        ciel(c,.85); o=t*430*k; [maison(c,(x*250-o)%1750-350,240,620+70*(x%3),x,1480) for x in range(7)]; [fen(c,(x*250-o)%1750-350+90,1020,60,84,.4) for x in range(7)]; gv(c,1480,2300,[(0,hx("D9E0F4")),(1,hx("9AA6CF"))]); f(); [ln(c,[((i*420-t*1300*k)%1700-300,y),((i*420-t*1300*k)%1700-120,y)],8,(1,1,1),.45) for i,y in enumerate((1560,1800,1880,1700))]; teinte(c,(1,.96,.92))
    def samic(c,u,d,t):
        cam(c,1.10,540,1230); courr(c,t,lambda:(sacdos(c,490,1670,1.15,"D2553F"),fig(c,560,1670,1.25,SAMI,(-130,-250+50*sin(t*13)),(130,-250-50*sin(t*13)),eyes='O',brow=1.3,mouth='o',look=(.8,0),lean=.14,t=t,pas=t*14),etiq(c,560,850,"Sami","FFE3A0",1.5*ez(u/.2)+.001))); [el(c,470-90*i,1120+40*i+20*sin(t*9+i),9,14,hx("7FC4F0"),.9) for i in range(3)]
    def hesite(c,u,d,t):
        cam(c,1.10+.12*ez(u/d),500,1250); hangar(c,t); velo(c,690,1660,1.10,.4,0,1); fig(c,350,1690,1.12,HOM,(-60,-200),(262,-318),eyes='L',brow=1.5,mouth='m',look=(.6,.6),tilt=.04,t=t); teinte(c,(.84,.80,.92)); glow(c,690,1380,460,(1,.84,.5),.3)
    def pompe(c,u,d,t):
        p=ez(u/(d*.85)); q=.5+.5*sin(t*11); cam(c,1.06+.05*ez(u/d),540,1250); hangar(c,t); velo(c,640,1690,1.5,.4,p,1-p); fil(c,[(215,1690),(330,1740),(415,1640)],t,7); regonfle(c,210,1700,q); ln(c,[(-160,1100),(190,1410-70*q)],96,HOM['haut']); el(c,206,1428-70*q,46,40,HOM['peau']); glow(c,640,1450,620,(1,.84,.5),.25+.25*p)
    def tient2(c,u,d,t):
        cam(c,1.04+.04*ez(u/d),540,1300); courr(c,t,lambda:(cycl(c,640,1740,1.0,SAMI,t,9,eyes='O',brow=.9,mouth='S'),fig(c,290,1770,1.10,HOM,(-120,-250),(210,-310),eyes='o',brow=.7,mouth='S',look=(.8,0),lean=.10,t=t,pas=t*12)),1.1); glow(c,860,500,900,(1,.84,.5),.3)
    def lache2(c,u,d,t): lacher(c,t,SAMI,HOM,ez((t-mt(7,"lâché")+.15)/.5),1,("B9C4E6","D9E0F4")); glow(c,800,500,900,(1,.84,.5),.25)
    def lec1(c,u,d,t):
        cam(c,1.05+.10*ez(u/d),540,1180); grenier(c,t); c.save(); c.translate(540,1560); telesc(c,1.7); c.restore(); toile(c,330,1010,1.5); c.save(); c.translate(700,1120); c.scale(-1,1); toile(c,0,0,.9); c.restore(); poudre(c,t,40,.8); teinte(c,(.84,.80,.94)); glow(c,540,430,760,(.7,.8,1),.45)
    def lec2(c,u,d,t):
        cam(c,1.04+.07*ez(u/d),540,1150); ciel(c); sh(c,[(-300,2300),(-300,1460),(200,1400),(700,1440),(1400,1380),(1400,2300)],hx("35507A")); [el(c,rn(i,51)*1080,rn(i,52)*900+100,3+3*abs(sin(t*2+i)),3+3*abs(sin(t*2+i)),(1,.97,.85)) for i in range(40)]; el(c,800,420,110,110,hx("FFF3D0")); [el(c,800+x,420+y,r,r,hx("E9D9AE")) for x,y,r in((-30,-20,20),(34,26,26),(20,-50,12))]; c.save(); c.translate(560,1640); telesc(c,1.45,-.62); c.restore(); fig(c,300,1690,1.0,{**ZOE,'haut':hx("F2B93B")},(-60,-200),(70,-330),eyes='O',brow=1,mouth='S',look=(.8,-.5),tilt=-.06,t=t); fig(c,930,1710,1.12,{**DAME,'robe':1},(-60,-210),(60,-210),eyes='^',brow=.4,mouth='s',look=(-.7,0),t=t); q=(t*.6)%1; q<1 and ln(c,[(200+500*q,250+200*q),(120+500*q,218+200*q)],6,(1,1,1),1-q); teinte(c,(.92,.90,1)); glow(c,800,420,700,(1,.94,.7),.4)
    def fond(c,u,d,t):
        cam(c,1.02+.12*ez(u/d),540,1150); hangar(c,t,1,.25); box(c,330,1480,420,44,hx("6E4A34"),6); cart_nom(c,540,1482,1.0); k=ez(u/1.0); x=150+70*k; fig(c,x,1730,1.12,GB,(-90,-190),(130,-330),eyes='O',brow=.9,mouth='o',look=(.8,0),t=t,pas=t*6 if k<.97 else None,obj=(1,lambda c:(box(c,-4,0,8,40,hx("20181C")),el(c,0,76,30,38,hx("FFD98A"))))); teinte(c,(.70,.66,.84)); glow(c,x+150,1430,640,(1,.72,.34),.7)
    def mamie(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,900); gv(c,-300,2300,[(0,hx("6A5A86")),(1,hx("3A2A3E"))]); [el(c,40+i*150+(75 if j%2 else 0),40+j*130,10,10,hx("C9A8D8"),.25) for i in range(8) for j in range(17)]; portrait(c,540,860,GM,1.9); glow(c,540,760,820,(1,.78,.42),.4)
    def couv(c,u,d,t):
        q=min(1,u/d); cam(c,1.0+.16*ez(q),540,900); table_(c); b=hx("C99A64"); box(c,90,380,900,1020,b,16); box(c,90,380,900,40,mix(b,(0,0,0),.15),10); ln(c,[(540,380),(540,1400)],6,mix(b,(0,0,0),.3)); box(c,470,380,140,1020,mix(b,(1,1,1),.25),0,.5); c.save(); c.translate(540,690); c.rotate(-.03); papier(c,760,480,lignes=0); w=1 if u>90 else ez((t-mt(10,"surtout")+.2)/1.5); ecrit(c,["Surtout,","ne fais pas","comme moi."],-96,104,hx("3F4E8A"),w,124); c.restore(); [(ln(c,[(540+s*760,1900),(540+s*470,1330)],150,mix(GUSV['haut'],(0,0,0),.1)),el(c,540+s*430,1260,80,74,PEAU)) for s in(-1,1)]; teinte(c,(.90,.84,.88)); glow(c,700,600,800,(1,.74,.36),.4)
    AMB[:]=[('vent',T(4)-.1,T(5),.4),('tic',T(1),T(3),.5),('vent',T(7)-.1,T(8),.5),('vent',T(9),DUR,.6)]; FX.extend([(mt(1,"vélo")-.1,'clo'),(mt(2,"déposent"),'clac'),(mt(2,"repart")-.1,'porte'),(mt(3,"fille")-.1,'clo'),(mt(4,"lâché"),'clo'),(mt(6,"regonflé"),'clac'),(mt(6,"regonflé")+.55,'clac'),(mt(7,"lâché"),'clo'),(mt(9,"carton")-.1,'myst'),(T(10)-.1,'page')]); MUS.update(style='tendre',creux=[(mt(4,"moment")-.3,mt(4,"elle",-1),.05),(T(6)-.1,mt(6,"regonflé")-.4,.05)]); creux(T(10)-.1)
    return [(0,vis_),(T(2)-.1,depot),(mt(2,"s'assoit")-.3,assoit),(T(3)-.1,demande),(mt(3,"fille")-.3,fille),(mt(3,"là-dessus")-.4,apprend),(mt(3,"trente")-.5,trente),(T(4)-.1,tenais),(mt(4,"moment")-.4,lache1),(mt(4,"elle",-1)-.1,envole),(T(5)-.1,pense),(mt(5,"sami")-.15,samic),(T(6)-.1,hesite),(mt(6,"regonflé")-.45,pompe),(T(7)-.1,tient2),(mt(7,"moment")-.4,lache2),(T(8)-.1,lec1),(mt(8,"fabriquer")-.4,lec2),(T(9)-.1,fond),(mt(9,"grand")-.5,mamie),(T(10)-.1,sus(1,1.05,couv,.18)),(T(11)-.1,suite(couv))]
# ---------- 63
BL=hx("2F5FA8")
def assiette(c,x,y,r,k=1,rot=0,plat=1,mange=0):
    """belle assiette blanche, bleue et or ; plat < 1 : vue de côté"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(r,r*plat); el(c,.02,.07,1,1,(.1,.05,.2),.28); el(c,0,0,1,1,hx("FBF7EE")); c.arc(0,0,.955,0,2*pi); c.set_line_width(.035); src(c,hx("E3AE3E")); c.stroke(); c.arc(0,0,.66,0,2*pi); c.set_line_width(.022); src(c,BL); c.stroke(); el(c,0,0,.62,.62,hx("F3EDE0"))
    for i in range(12):
        c.save(); c.rotate(i*pi/6); [el(c,.80+.07*cos(q),.07*sin(q),.045,.045,BL) for q in(0,1.257,2.513,3.77,5.03)]; el(c,.80,0,.032,.032,hx("E3AE3E")); c.rotate(pi/12); el(c,.80,-.05,.06,.022,hx("5E8AC8"),1,.5); el(c,.80,.05,.06,.022,hx("5E8AC8"),1,-.5); c.restore()
    if not mange: [el(c,.26*cos(q),.26*sin(q),.11,.17,BL,1,q+pi/2) for q in(i*pi/3 for i in range(6))]; el(c,0,0,.13,.13,hx("E3AE3E"))
    else: sh(c,[(-.44,.10),(-.30,-.26),(.16,-.32),(.46,-.04),(.24,.22),(-.16,.30)],hx("F6C94E")); cu(c,[(-.34,.02),(0,-.12),(.34,-.02)],.05,hx("DDA030")); [el(c,a,b,.035,.025,hx("6A9A5A")) for a,b in((-.15,.12),(.05,.02),(.2,.1),(-.02,-.2))]
    c.restore()
def pile_a(c,x,y,n,k=1):
    """pile d'assiettes vues de côté ; y = bas"""
    c.save(); c.translate(x,y); c.scale(k,k); [(sh(c,[(-150,-16-i*17),(150,-16-i*17),(96,4-i*17),(-96,4-i*17)],mix(hx("FBF7EE"),(.2,.2,.45),.10*(i%2)+.04)),ln(c,[(-146,-15-i*17),(146,-15-i*17)],5,BL if i%2 else hx("E3AE3E"))) for i in range(n)]; c.restore(); assiette(c,x,y-(20+n*17)*k,152*k,plat=.20)
def sapin(c,x,y,k,t):
    c.save(); c.translate(x,y); c.scale(k,k); box(c,-26,-70,52,70,hx("6E4A34"),4)
    for i,(w,a,b) in enumerate(((210,-60,-300),(170,-220,-430),(122,-360,-560))): c.move_to(-w,a); c.line_to(0,b); c.line_to(w,a); c.close_path(); src(c,mix(hx("2F6B4E"),(0,0,0),.06*i)); c.fill()
    [el(c,X,Y,15,15,hx(q)) for X,Y,q in((-110,-96,"D2553F"),(20,-120,"F2B93B"),(120,-90,"6FA8D8"),(-60,-250,"F2B93B"),(66,-262,"D2553F"),(-20,-390,"6FA8D8"),(36,-440,"F2B93B"))]; [el(c,rn(i,61)*260-130,-90-rn(i,62)*330,5,5,(1,.95,.7),.4+.6*abs(sin(t*3+i))) for i in range(18)]; P=[(r*cos(i*pi/5-pi/2),-574+r*sin(i*pi/5-pi/2)) for i in range(10) for r in((44 if i%2==0 else 19),)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); src(c,hx("F6C667")); c.fill(); c.restore()
def salon(c,t):
    """la salle à manger de la grand-mère, avec le buffet"""
    gv(c,-300,1480,[(0,hx("8A6A7E")),(1,hx("D9A894"))]); [ln(c,[(x,-300),(x,1480)],26,hx("E9C4AE"),.14) for x in range(-280,1400,110)]; gv(c,1480,2300,[(0,hx("8A5A48")),(1,hx("4A2F2E"))])
def buffet(c,x,y,k=1,plein=1,w=560):
    c.save(); c.translate(x,y); c.scale(k,k); b=hx("7E4D34"); box(c,-w/2-14,-960,w+28,40,mix(b,(0,0,0),.15),10); box(c,-w/2,-930,w,930,b,10); box(c,-w/2+30,-890,w-60,510,hx("4A2A26"),6); [box(c,-w/2+30,-890+170*(r+1)-12,w-60,14,hx("9A6440")) for r in range(2)]; [box(c,-w/2+30+i*(w-60)/2+8,-340,(w-60)/2-16,300,mix(b,(1,1,1),.10),8) for i in range(2)]; [el(c,s*22,-200,10,10,hx("E3AE3E")) for s in(-1,1)]
    if plein: [assiette(c,-w/2+30+(i+.5)*(w-60)/4,-890+84+r*170,62) for r in range(3) for i in range(4)]
    c.restore()
def poele(c,x,y,k,t,saut=0):
    c.save(); c.translate(x,y); c.scale(k,k); box(c,150,-34,250,30,hx("2A2638"),12); sh(c,[(-180,-50),(180,-50),(140,10),(-140,10)],hx("3A364E")); el(c,0,-50,180,30,hx("23202E")); c.save(); c.translate(0,-58-300*saut); c.rotate(.35*sin(saut*6)); el(c,0,0,150,26+34*saut,hx("F6C94E")); el(c,-20,-6,110,15+20*saut,hx("FBE08A")); [el(c,a,-4+(a%7),9,6,hx("6A9A5A")) for a in(-80,-30,24,70)]; c.restore(); c.restore()
CH={**LINA,'tab':None,'farine':0}
VS={**DAME}
def tablee(c,t,rire=1,y=1640):
    L=((150,MARC,1.02,.5),(405,CH,.86,.2),(665,GUS,1.04,-.2),(925,VS,.96,-.5))
    for i,(x,p,k,l) in enumerate(L): h=rire and i%2==0; fig(c,x,y,k,p,(-75,-262),(75,-262) if not h else (120,-400-26*sin(t*6+i)),eyes='^' if rire else 'o',brow=.4,mouth='S' if rire else 's',look=(l,0),tilt=.05*sin(t*4+i) if rire else 0,t=t+i)
    box(c,-100,1392,1300,40,hx("9A6A40"),12); box(c,-100,1428,1300,70,hx("F2E6D6")); [el(c,-40+i*130,1498,66,24,hx("F2E6D6")) for i in range(10)]; [assiette(c,x,1388,104,plat=.34,mange=1) for x in(150,405,665,925)]; [(box(c,x-16,1310,32,62,hx("BFE3FF"),7),box(c,x-16,1336,32,36,hx("C0455A"),7)) for x in(270,545,815)]
def carte_(c,k=1):
    """le plan du village dessiné en bleu, repère 0..900 x 0..1200"""
    E=lambda P,w=9,a=1:cu(c,P,w,BL,a); box(c,0,0,900,1200,hx("F6F1E4")); L=[(450+270*cos(q)*(1+.05*sin(3*q)),480+225*sin(q)*(1+.06*cos(2*q))) for q in(k_*pi/8 for k_ in range(16))]; sh(c,L,hx("CFE0F2")); sm(c,L); c.set_line_width(10); src(c,BL); c.stroke(); [E([(x,y),(x+26,y-10),(x+52,y),(x+78,y-10)],6,.6) for x,y in((250,470),(590,440),(300,590),(520,620),(420,330))]
    E([(0,190),(200,215),(450,225),(700,205),(900,170)],12); E([(140,1200),(170,900),(330,800),(600,810),(900,860)],12)
    for x,y,w,h in((70,90,90,80),(200,100,80,90),(360,110,100,80),(520,100,80,80),(780,60,80,90),(50,900,80,80),(270,870,90,80),(430,880,110,90),(640,900,90,80),(780,920,80,80),(330,1070,90,80),(560,1060,90,90)): c.rectangle(x,y,w,h); c.set_line_width(8); src(c,BL); c.stroke(); E([(x-12,y),(x+w/2,y-50),(x+w+12,y)],8)
    c.rectangle(660,40,56,140); c.set_line_width(8); src(c,BL); c.stroke(); c.arc(688,80,20,0,2*pi); c.stroke(); E([(652,40),(688,-10),(724,40)],8); [(E([(x,y),(x,y-34)],8),(c.arc(x,y-58,28,0,2*pi),c.set_line_width(7),src(c,BL),c.stroke())) for x,y in((70,420),(110,560),(64,720),(820,380),(850,540),(800,700))]
def maison_l(c,x,y,k,q=1):
    """la petite maison au milieu du lac"""
    c.save(); c.translate(x,y); c.scale(k,k); R=hx("C0392B"); [(c.move_to(*P[0]),[c.line_to(*z) for z in P[1:]],c.set_line_width(9),src(c,R,q),c.stroke()) for P in(((-46,40),(-46,-20),(46,-20),(46,40),(-46,40)),((-62,-16),(0,-74),(62,-16)),((-12,40),(-12,6),(12,6),(12,40)),((26,-50),(26,-80),(42,-80),(42,-34)))]; c.restore()
def dos(c,x,y,r,i,j,q=1,ms=0):
    """dos d'une assiette : un morceau du plan (colonne i, ligne j)"""
    c.save(); c.translate(x,y); el(c,r*.03,r*.07,r,r,(.1,.05,.2),.3); el(c,0,0,r,r,hx("F6F1E4")); c.save(); c.arc(0,0,r*.94,0,2*pi); c.clip(); s=r/150; c.scale(s,s); c.translate(-(150+i*300),-(150+j*300)); carte_(c); ms and maison_l(c,450,462,1.15,ms); c.restore(); c.arc(0,0,r*.97,0,2*pi); c.set_line_width(r*.05); src(c,hx("DDD3BE")); c.stroke(); c.restore()
def s63():
    def hero(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,900); flou(c,t,hx("2A2A52"),hx("6A5A8A")); assiette(c,540,820,390,rot=.10*t); q=(t*.5)%1.4; c.save(); c.arc(540,820,380,0,2*pi); c.clip(); c.move_to(100+900*q-120,300); c.line_to(100+900*q,300); c.line_to(900*q-240,1400); c.line_to(900*q-360,1400); c.close_path(); src(c,(1,1,1),.35); c.fill(); c.restore(); k=ez((t-mt(1,"jamais")+.15)/.22); k>0 and (c.save(),c.translate(730,1240),c.rotate(-.08),c.scale(k,k),box(c,-230,-64,460,128,hx("D2553F"),40),txt(c,"Jamais servi",0,24,66,(1,1,1)),c.restore()); glow(c,300,300,900,(1,.86,.55),.35)
    def attend(c,u,d,t):
        k=ez(u/d); cam(c,1.02+.10*k,540,1000); salon(c,t); buffet(c,540,1560,1.18); toile(c,210,460,1.1); n=int(1+49.9*ez(u/(d*.8))); box(c,390,210,300,120,hx("20233C"),26,.9); txt(c,f"{n} an{'s' if n>1 else ''}",540,294,76,hx("FFE3A0")); poudre(c,t,34,.7); teinte(c,mix((1,.92,.86),(.80,.74,.88),k))
    def anniv(c,u,d,t):
        cam(c,1.05+.05*ez(u/d),540,1180); salon(c,t); [ (ln(c,[(x,520),(x+8*sin(t+x),700)],3,(1,1,1),.6),el(c,x+6*sin(t+x),460,54,66,hx(q))) for x,q in((120,"D2553F"),(230,"F2B93B"),(960,"6FA8D8"))]; k=ez((u-d*.45)/.5); fig(c,690,1690,1.16,GM,(-130+40*k,-215),(130-40*k,-215),eyes='o' if k<.5 else 's',brow=.6+.4*k,mouth='s' if k<.4 else 'm',look=(-.7+1.2*k,.1),tilt=.06*sin(t*9)*k,t=t); pile_a(c,690,1440,7,.8); fig(c,250,1700,.80,{**GOSSE,'casq':0},(-70,-200),(110,-370),eyes='^',brow=.4,mouth='S',look=(.7,-.2),t=t); c.save(); c.translate(250,1270); c.move_to(-46,0); c.line_to(0,-130); c.line_to(46,0); c.close_path(); src(c,hx("F2B93B")); c.fill(); el(c,0,-130,15,15,hx("D2553F")); c.restore(); bulle(c,620,640,"Trop belles…",ez((t-mt(2,"trop")+.1)/.22),84,1); teinte(c,(1,.95,.90))
    def noel(c,u,d,t):
        cam(c,1.05+.05*ez(u/d),540,1180); salon(c,t); sapin(c,250,1640,1.45,t); k=ez((u-.2)/.5); fig(c,740,1690,1.16,GM,(-96,-215),(96,-215),eyes='s',brow=1,mouth='m',look=(.4*sin(t*6),.1),tilt=.07*sin(t*8),t=t); pile_a(c,740,1440,7,.8); teinte(c,(.84,.78,.94)); glow(c,250,1100,760,(1,.82,.45),.5)
    def laisse(c,u,d,t):
        cam(c,1.0+.08*ez(u/d),540,960); table_(c); b=hx("B98752"); box(c,110,420,860,960,mix(b,(0,0,0),.35),14); box(c,150,460,780,880,hx("5E4230"),8); [assiette(c,340+j*400,650+i*400,185,rot=i+j) for i in range(2) for j in range(2)]; assiette(c,540,850,195,rot=.4); q=ez((t-mt(3,"mot")+.5)/.4); c.save(); c.translate(540,820+700*(1-q)); c.rotate(-.05); papier(c,700,400,lignes=0); ecrit(c,["Surtout,","ne fais pas","comme moi."],-70,92,hx("3F4E8A"),ez((t-mt(3,"surtout")+.15)/1.3),106); c.restore(); glow(c,760,460,800,(1,.76,.4),.3)
    def range_(c,u,d,t):
        k=ez(u/(d*.6)); cam(c,1.05+.06*ez(u/d),540,1150); intj(c,t); box(c,330,730,720,26,hx("5E3D34"),6); pile_a(c,560,730+160*(1-k),12,.9); box(c,430,1400,260,36,hx("9A6A40"),8); [ln(c,[(560+s*100,1420),(560+s*130,1740)],22,hx("7E5434")) for s in(-1,1)]; fig(c,560,1405,1.10,GUS,(-130,-470-60*k),(130,-470-60*k),eyes='o' if k<.95 else '^',brow=.6,mouth='s',look=(0,-.9),t=t); teinte(c,(1,.92,.86))
    def pluie_(c,u,d,t): cam(c,1.02+.08*ez(u/d),550,1150); rue(c,t,.9,.25); pluie(c,t,110); teinte(c,(.66,.72,.94)); glow(c,540,1240,700,(1,.68,.3),.5); etiq(c,540,420,"Mardi soir","FFE3A0",1.7)
    def trempe(c,u,d,t):
        k=ez(u/.5); cam(c,1.08+.05*ez(u/d),600,1180); seuil(c,t,0,.1); pluie(c,t,30); fig(c,700,1660,1.16,MARC,(-150,-240),(150,-240),eyes='s',brow=1.3,mouth='t',look=(-.3,.3),tilt=.03*sin(t*12),t=t); [el(c,700+q,1180+((t*420+i*170)%470),8,14,hx("9CC8EE"),.95) for i,q in enumerate((-150,-92,-40,30,84,142,-120,110))]; el(c,700,1680,190,26,hx("6FA0C8"),.6); teinte(c,(.90,.86,.94))
    def rate(c,u,d,t):
        cam(c,1+.07*u/d); flou(c,t,hx("4A3A5A"),hx("8A6A7A")); fig(c,540,2010,2.1,CH,(-110,-185),(110,-185),eyes='L',brow=1.7,mouth='t',look=(0,.5),t=t); c.save(); c.translate(540,1690); c.rotate(.04); papier(c,430,330,(1,1,1)); ecrit(c,["4 / 20"],20,130,hx("D2402F")); c.restore()
    def moral(c,u,d,t): gp(VS,'L',1.7,'t',(.2,.5),1,("3A3A5E","8A7A9A"),0,y=2060)(c,u,d,t); pluie(c,t,16)
    def descend(c,u,d,t):
        k=ez((u-.15)/(d*.7)); cam(c,1.0+.08*ez(u/d),540,1000); flou(c,t,hx("6B4B45"),hx("C98A5A")); box(c,560,760-900*k,700,30,hx("5E3D34"),6); fig(c,330,2080,1.95,GUS,(-110,-190),(215,-470+40*k),eyes='o' if k<.6 else '^',brow=.7,mouth='s',look=(.8,-.6+.4*k),t=t); pile_a(c,752,1140+78*k,12,1.1); glow(c,735,900,700,(1,.84,.5),.35)
    def omel(c,u,d,t):
        k=max(0,sin(u*3.2)); cam(c,1.05+.05*ez(u/d),540,1180); interieur(c,t,1); fig(c,320,1690,1.16,GUS,(-90,-190),(190,-250-50*k),eyes='^' if k<.5 else 'O',brow=.6,mouth='S',look=(.7,-.3-.5*k),t=t); poele(c,690,1420-40*k,1.1,t,k); glow(c,760,1200,620,(1,.66,.28),.4)
    def fete(c,u,d,t):
        cam(c,1.0+.05*ez(u/d),500,1180); interieur(c,t,1); tablee(c,t,0); teinte(c,(.94,.84,.84)); bulle(c,580,800,["Mais on fête","quoi ?"],ez((t-mt(7,"fête")+.25)/.22),88,-1); glow(c,540,1100,800,(1,.74,.4),.3)
    def mardi(c,u,d,t):
        gp(GUS,'^' if u<.6 or u>1.6 else 'o',.5,'p',(-.1,0),1,("6A3E34","E0A060"),0,y=2060)(c,u,d,t)
    def tous(c,u,d,t): cam(c,1.08-.08*ez(u/d),540,1180); interieur(c,t,1); tablee(c,t,1); teinte(c,(1,.90,.82)); glow(c,540,1000,950,(1,.78,.42),.45); poudre(c,t,24,.6)
    RB={**FEMME,'haut':hx("C0455A"),'robe':1,'peau':hx("E8B48E"),'chev':hx("3A2620"),'long':0,'coupe':0,'chignon':1}
    def lec1(c,u,d,t):
        cam(c,1.02+.08*ez(u/d),540,1100); gv(c,-300,2300,[(0,hx("5A4A6E")),(1,hx("3A2E4A"))]); box(c,150,420,780,1180,hx("7E5434"),14); box(c,190,460,700,1100,hx("3A2A34"),8); ln(c,[(190,560),(890,560)],16,hx("AEB6CC")); [(sh(c,[(x-60,620),(x+60,620),(x+74,1180),(x-74,1180)],hx(q)),cu(c,[(x-10,556),(x,590),(x-56,624)],7,hx("AEB6CC"))) for x,q in((270,"5E6A7E"),(810,"6A6258"))]; X=540+6*sin(t*1.6); cu(c,[(X-10,556),(X,590),(X-80,640)],8,hx("AEB6CC")); cu(c,[(X,590),(X+80,640)],8,hx("AEB6CC")); sh(c,[(X-84,640),(X-36,670),(X+36,670),(X+84,640),(X+70,860),(X+170,1260),(X-170,1260),(X-70,860)],hx("D2455E")); [el(c,X-120+rn(i,71)*240,900+rn(i,72)*330,6,6,hx("FFE3A0"),.5+.5*sin(t*4+i)) for i in range(18)]; c.save(); c.translate(X+120,760); c.rotate(.14+.05*sin(t*2)); ln(c,[(-40,-60),(0,-34)],4,hx("EBD5A6")); box(c,-96,-36,210,92,hx("F8EBCB"),8); txt(c,"plus tard",9,26,42,hx("A83E3A")); c.restore(); glow(c,540,800,620,(1,.8,.5),.3)
    def lec2(c,u,d,t):
        cam(c,1.05+.06*ez(u/d),540,1180); cuisine(c,t); a=sin(t*5); fig(c,540,1660-12*abs(a),1.20,RB,(-150,-360-60*a),(150,-360+60*a),eyes='^',brow=.4,mouth='S',tilt=.08*a,lean=.05*a,t=t,obj=(1,lambda c:cuil(c,.9))); notes(c,760,960,t,3); box(c,90,1360,230,30,hx("9A6A40"),8); [box(c,x,1390,22,280,hx("7E5434"),5) for x in(110,280)]; c.save(); c.translate(205,1330); marmite(c,t,.72); c.restore(); teinte(c,(1,.92,.88)); glow(c,540,1000,800,(1,.8,.45),.4)
    def evier(c,u,d,t):
        k=ez((t-mt(9,"retourné")+.2)/.5); cam(c,1+.07*u/d); flou(c,t,hx("4A4A6E"),hx("9A8AA0")); fig(c,540,2030,2.1,CH,(-150,-250),(150,-250),eyes='O' if k>.5 else 'o',brow=.9,mouth='o' if k>.5 else 's',look=(0,.6),t=t); w=abs(1-2*k)+.02; c.save(); c.translate(540,1600); c.scale(w,1); assiette(c,0,0,215) if k<.5 else dos(c,0,0,215,1,0); c.restore(); [el(c,150+rn(i,81)*780,1500+rn(i,82)*300-((t*50+i*60)%300),12+14*rn(i,83),12+14*rn(i,83),(1,1,1),.45) for i in range(16)]; [el(c,540+s*214,1610,46,42,CH['peau']) for s in(-1,1)]
    def bout_(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,880); table_(c); dos(c,540,830,400,0,0); [(ln(c,[(540+s*700,1900),(540+s*420,1260)],120,CH['haut']),el(c,540+s*372,1170,72,66,CH['peau'])) for s in(-1,1)]; glow(c,780,420,800,(1,.8,.45),.3)
    def plan(c,u,d,t,z=0,m=0):
        table_(c)
        for n in range(12): i,j=n%3,n//3; q=1 if u>90 else ez((u-.10-n*.09)/.32); x=540+(i-1)*322; y=380+j*322; a=rn(n,91)*6.28; dos(c,x+1500*cos(a)*(1-q),y+1500*sin(a)*(1-q),158,i,j,1,m)
    def plan1(c,u,d,t): cam(c,.98+.05*ez(u/d),540,870); plan(c,u,d,t); glow(c,800,300,900,(1,.8,.45),.25)
    def lac(c,u,d,t):
        q=min(1,u/d); k=1 if u>90 else ez((t-mt(11,"dessiné")+.35)/.8); cam(c,1.0+1.0*ez(q*1.15),540,702,540,702+150*ez(q*1.15)); plan(c,99,d,t,0,k); glow(c,540,702,300,(1,.72,.36),.35*k); teinte(c,(.90,.84,.88))
    def rien(c,u,d,t):
        cam(c,1.0+.08*ez(u/d),540,1100); ciel(c); el(c,540,520,110,110,hx("FFF3D0")); [maison(c,x,120,150+50*(i%3),i,1060,k=.5) for i,x in enumerate((-60,80,210,760,900,1020))]; sh(c,[(-300,1100),(-300,1010),(100,1030),(540,1046),(980,1030),(1400,1000),(1400,1100)],hx("2A3A5E")); eau(c,t,1080,hx("35457E"),hx("141B3E")); [ln(c,[(540-w,1110+i*50),(540+w,1110+i*50)],9,(1,.95,.8),.35) for i,w in enumerate((50,90,60,110,80,130))]; box(c,-300,1660,1700,700,hx("3A2F4A")); glow(c,540,520,700,(.8,.88,1),.45)
    AMB[:]=[('vent',0,T(2),.3),('feu',T(4),T(5),.5),('vent',T(5)-.1,T(6),1.6),('feu',T(6),T(8),.8),('vent',mt(11,"lac")-.4,DUR,.7)]; FX.extend([(mt(1,"jamais")-.1,'clac'),(mt(2,"trop")-.1,'clo'),(mt(3,"mot")-.4,'page'),(mt(4,"haut"),'clac'),(mt(5,"marcel")-.2,'porte'),(mt(5,"raté")-.2,'page'),(mt(6,"omelette")-.2,'clac'),(mt(7,"fête")-.2,'clo'),(mt(7,"tous")-.2,'clo'),(mt(9,"retourné")-.1,'myst'),*[(T(10)+.15+.18*i,'clac') for i in range(6)],(mt(11,"dessiné")-.2,'myst')]); MUS.update(style='joyeux',creux=[(T(5)-.1,T(6)-.2,.05)]); creux(T(11)-.1)
    return [(0,hero),(mt(1,"elles")-.1,attend),(T(2)-.1,anniv),(mt(2,"même")-.35,noel),(T(3)-.1,laisse),(T(4)-.1,range_),(T(5)-.1,pluie_),(mt(5,"marcel")-.1,trempe),(mt(5,"lina")-.1,rate),(mt(5,"voisine")-.4,moral),(T(6)-.1,descend),(mt(6,"omelette")-.7,omel),(T(7)-.1,fete),(mt(7,"gus")-.1,mardi),(mt(7,"tous")-.4,tous),(T(8)-.1,lec1),(mt(8,"grande")-.25,lec2),(T(9)-.1,evier),(mt(9,"derrière")-.1,bout_),(T(10)-.1,plan1),(T(11)-.1,rien),(mt(11,"grand-mère")-.25,sus(1,1.03,lac,.12)),(T(12)-.1,suite(lac))]
