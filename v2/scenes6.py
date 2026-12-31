# épisodes 55 à 57 : la soupe de la voisine, le gardien de l'école, la porte de l'île
def bol(c,x,y,col,t,k=1,vap=1):
    c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-62,-56); c.line_to(62,-56); c.arc(0,-56,62,0,pi); c.close_path(); src(c,hx(col)); c.fill(); el(c,0,-56,62,13,hx("E9A24E")); vap and [cu(c,[(j+8*sin(t*2+j),-74),(j-12,-122),(j+10,-170)],8,(1,1,1),.55) for j in(-20,18)]; c.restore()
def marmite(c,t=0,k=1,vap=1):
    c.save(); c.scale(k,k); vap and [cu(c,[(j+9*sin(t*2+j),-128),(j-15,-190),(j+14,-262)],11,(1,1,1),.5) for j in(-44,2,46)]; rr(c,-104,-92,208,128,34); src(c,hx("C9402F")); c.fill(); box(c,-112,-104,224,24,hx("E05A44"),12); [(c.arc(s*112,-52,20,0,2*pi),c.set_line_width(12),src(c,hx("8E2B22")),c.stroke()) for s in(-1,1)]; el(c,0,-104,96,14,hx("E9A24E")); el(c,-58,-30,16,34,(1,1,1),.22); c.restore()
def cuil(c,k=1): c.save(); c.scale(k,k); box(c,-6,-110,12,120,hx("D9DDEA"),6); el(c,0,-132,24,34,hx("D9DDEA")); el(c,0,-132,15,24,hx("AEB6CC")); c.restore()
def bulle(c,x,y,s,q=1,size=62,dirx=-1,w=None):
    """bulle de parole, pointe vers le bas du côté dirx"""
    if q<=0: return
    c.save(); c.translate(x,y); c.scale(q+.001,q+.001); c.select_font_face("Poppins",0,1); c.set_font_size(size); L=s if isinstance(s,(list,tuple)) else [s]; w=w or max(c.text_extents(z)[4] for z in L)+90; h=size*1.25*len(L)+58
    c.move_to(dirx*w*.18,h/2-8); c.line_to(dirx*w*.34,h/2+62); c.line_to(dirx*w*.36,h/2-8); c.close_path(); src(c,(1,1,1)); c.fill(); rr(c,-w/2,-h/2,w,h,48); src(c,(1,1,1)); c.fill(); [txt(c,z,0,-h/2+29+size*1.25*(i+.78),size,hx("3B3150")) for i,z in enumerate(L)]; c.restore()
def seuil(c,t,ferme_=0,jour=0):
    """la porte de la boulangerie vue de l'intérieur ; ferme_ 0..1"""
    gv(c,-300,1480,[(0,hx("6B4B45")),(1,hx("A8775A"))]); [box(c,-300+i*150+(75 if j%2 else 0),200+j*110,138,98,hx("B98468"),8,.35) for i in range(13) for j in range(-6,12) if rn(i*31+j,5)<.35]; gv(c,1480,2300,[(0,hx("7A4F3E")),(1,hx("4A2F2A"))])
    box(c,500,690,440,800,hx("4A2F2A"),14); c.save(); c.rectangle(526,716,388,770); c.clip(); ciel(c,jour); maison(c,470,250,420,1,1330); fen(c,540,1010,60,84,.9); maison(c,730,260,520,2,1330); gv(c,1330,1600,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); neige(c,t,60,120,(4,8),.9,3,480,960,680,1500); c.restore()
    for r in range(2): box(c,60,640+r*200,360,20,hx("5E3D34"),6); [pain(c,120+j*110,640+r*200,.9,(1,0,2)[(j+r)%3]) for j in range(3)]
def battant(c,q):
    """la porte qui se referme (0 ouverte, 1 fermée)"""
    w=388*q
    if w<6: return
    box(c,526,716,w,770,hx("1F5A57"),6); box(c,526+w*.14,790,w*.72,330,hx("2B3468"),6); box(c,526+w*.14,1180,w*.72,230,hx("17403E"),6); el(c,526+w*.92,1180,10,14,hx("F6C667"))
def cuisine(c,t,vide=1):
    """la cuisine de la voisine : table mise pour deux"""
    gv(c,-300,1480,[(0,hx("5E5A86")),(1,hx("C98F8A"))]); [el(c,40+i*150+(75 if j%2 else 0),140+j*120,9,9,hx("F0C3B0"),.35) for i in range(8) for j in range(11)]; gv(c,1480,2300,[(0,hx("7A5A68")),(1,hx("3A2A3E"))]); fen(c,100,560,240,300,0); c.save(); c.rectangle(100,560,240,300); c.clip(); neige(c,t,24,110,(3,6),.9,5,90,350,550,870); c.restore()
    [sh(c,[(220+s*135,545),(220+s*185,545),(220+s*180,900),(220+s*140,850)],hx("E3AE3E"),.95) for s in(-1,1)]; box(c,600,600,360,22,hx("7E5434"),6); [el(c,650+i*88,566,36,36,hx(q)) for i,q in enumerate(("4F86B8","F0DDB6","D98A5A","F0DDB6"))]; box(c,660,740,220,170,hx("5E3A2A"),10); box(c,678,758,184,134,hx("8FB0D0"),4); [el(c,730+j*72,842,24,28,hx(q)) for j,q in enumerate(("C98A5E","F0C3A4"))]; box(c,660,884,220,26,hx("5E3A2A"),6)
def tabled(c,t,x0=170,x1=910,pot=1,b=1):
    box(c,x0,1352,x1-x0,36,hx("9A6A40"),12); [box(c,x,1386,26,290,hx("7E5434"),6) for x in(x0+46,x1-72)]; b and (bol(c,350,1350,"4F86B8",t),bol(c,730,1350,"D98A5A",t)); pot and (c.save(),c.translate(540,1318),marmite(c,t,.86),c.restore())
def carton(c,x,y,k=1,col="C99A64"): c.save(); c.translate(x,y); c.scale(k,k); box(c,-120,-150,240,150,hx(col),8); box(c,-18,-150,36,150,mix(hx(col),(1,1,1),.35)); box(c,-120,-150,240,14,mix(hx(col),(0,0,0),.18),6); c.restore()
def cage(c,t):
    """entrée d'immeuble, jour de déménagement"""
    gv(c,-300,1480,[(0,hx("7FA8B8")),(1,hx("CFE0D8"))]); box(c,-300,1080,1700,400,hx("6E98A0")); box(c,-300,1070,1700,18,hx("F2F0E4")); gv(c,1480,2300,[(0,hx("C9B08E")),(1,hx("8A6E56"))]); N_=7; c.move_to(1500,1480); c.line_to(560,1480); [c.line_to(560+i*130,1480-(i+1)*92) or c.line_to(560+(i+1)*130,1480-(i+1)*92) for i in range(N_)]; c.close_path(); src(c,hx("8E6E5A")); c.fill(); [box(c,552+i*130,1480-(i+1)*92,146,16,hx("E3CDA8"),4) for i in range(N_)]; box(c,70,640,230,300,hx("F2F0E4"),10); box(c,88,658,194,264,hx("BFE3FF"),4); ln(c,[(185,658),(185,922)],8,hx("F2F0E4"))
def ecole_n(c,t,on=1,omb=0):
    """l'école la nuit : une seule fenêtre allumée, une ombre passe"""
    ciel(c); el(c,240,330,80,80,hx("FFF3D0")); [maison(c,x,250,h,i,1480) for i,(x,h) in enumerate(((-220,620),(960,680)))]
    m=hx("8A5A58"); box(c,60,700,960,780,m); c.move_to(20,700); c.line_to(540,470); c.line_to(1060,700); c.close_path(); src(c,hx("3A3152")); c.fill(); ln(c,[(24,694),(540,464),(1056,694)],24,hx("E8ECFA")); horloge(c,540,610,62,3); rr(c,350,745,380,96,14); src(c,hx("33405E")); c.fill(); txt(c,"ÉCOLE",540,818,72,hx("F6EBD8"))
    for r in range(2):
        for j in range(4):
            x=120+j*230; y=890+r*290; l=on if (r,j)==(0,2) else 0
            if r==1 and j in(1,2): continue
            fen(c,x,y,150,190,l)
            if l and omb: c.save(); c.rectangle(x,y,150,190); c.clip(); X=x-40+230*((omb)%1); c.push_group(); fig(c,X,y+385,.58,BAS,(-70,-190),(90,-200),t=t); m_=c.pop_group(); c.set_source_rgb(*hx("3A2438")); c.mask(m_); c.restore(); ln(c,[(x+75,y),(x+75,y+190)],5,hx("39335A"))
    box(c,420,1190,240,290,hx("33405E"),10); box(c,436,1206,100,274,hx("24304C"),4); box(c,544,1206,100,274,hx("24304C"),4); gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); [ln(c,[(x,1500),(x,1380)],14,hx("2C3152")) for x in(-20,60,140,220,300,780,860,940,1020,1100)]; [ln(c,[(a,1410),(b,1410)],12,hx("2C3152")) for a,b in((-60,320),(760,1140))]
    on and glow(c,655,985,430,(1,.74,.34),.75*on)
def s55():
    def mains(c,u,d,t):
        cam(c,1.02+.10*ez(u/d),540,1000); flou(c,t,hx("6A4A6E"),hx("E0A070")); fig(c,540,1960,1.75,GUS,(-120,-300+8*sin(t*7)),(120,-300-8*sin(t*7)),eyes='^',brow=.5,mouth='s',tilt=.06*sin(t*5),t=t); glow(c,540,700,800,(1,.8,.5),.3)
        for i,(x,y,s,col,h) in enumerate(((60,720,1,"B874A0",0),(1020,720,-1,"4E8A72",1),(70,1120,1,"C9573F",2),(1010,1100,-1,"8E6BB0",3))):
            q=ez((u-.1-i*.16)/.35); X=x+s*(-420*(1-q)+(205 if i<2 else 185)+10*sin(t*3+i)); ln(c,[(X-s*520,y+130),(X-s*70,y+34)],104,hx(col)); ln(c,[(X-s*90,y+38),(X,y+20)],62,PEAU if i%2 else hx("A86B45")); el(c,X,y+14,46,42,PEAU if i%2 else hx("A86B45")); c.save(); c.translate(X+s*24,y-6)
            if h==0: marmite(c,t,.75)
            elif h==1: ln(c,[(0,30),(0,-190)],12,hx("5E3A22")); c.move_to(-120,-150); c.arc(0,-150,120,pi,0); c.close_path(); src(c,hx("4F86B8")); c.fill(); [ln(c,[(0,-266),(p,-152)],5,(1,1,1),.5) for p in(-50,50)]
            elif h==2: sh(c,[(-80,0),(-76,-70),(0,-92),(76,-70),(80,0)],hx("F2D9B0")); box(c,-82,-34,164,14,hx("C9573F")); el(c,0,-98,14,14,hx("D2553F"))
            else: carton(c,0,10,.72)
            c.restore()
    def non(c,u,d,t):
        gp(GUS,'^',.5,'p',(0,0),1,("6A4A6E","E0A070"),0,hl=(-120,-300),hr=(120,-300))(c,u,d,t); bulle(c,540,560,["Je n'ai besoin","de rien."],ez((t-mt(1,"besoin")+.4)/.25),78)
    def cav(c,u,d,t): cam(c,1.0+.26*ez(u/d),540+90*ez(u/d),960-40*ez(u/d)); k=ez((t-mt(2,"allume")+.3)/.35); cave(c,t,{(2,5):k*(1-ez((t-mt(2,"allume")-1.2)/.4)*.0)})
    def sienne(c,u,d,t): cam(c,1.0+.12*ez(u/d),540,1000); gl6(c,t,[("Gus","la boulangerie")],[1])
    def souf(c,u,d,t):
        s=ez(u/.3); fl=.72+.28*sin(t*31)*sin(t*19); cam(c,1.06+.05*ez(u/d),540,1120); flou(c,t,hx("0E0C1E"),hx("2A2440")); fig(c,250,2180,1.95,GUS,(-60,-150),(70,-170),eyes='-',brow=-.6,mouth='o',look=(1.0,.1),lean=.10*s,t=t); [el(c,430+260*((t*1.7+i/7)%1),1290+14*sin(i*9+t*9),13,8,(1,1,1),.55*(1-((t*1.7+i/7)%1))) for i in range(7)]; box(c,620,1500,700,34,hx("6A4A36")); lampe_(c,830,1500,2.6,fl,None,t*3); glow(c,830,1290,780,(1,.70,.30),.85*fl)
    def torch(c,u,d,t):
        q=ez((u-.05)/.35); cam(c,1.0+.10*ez(u/d),540,1040); gl6(c,t,[("Gus","la boulangerie")],[1],0); y=1050-520*(1-q); sh(c,[(350,y-20),(400,y-330),(470,y-470),(610,y-476),(690,y-320),(740,y-20),(640,y-40),(540,y-12),(440,y-40)],hx("B9A88E")); [ln(c,[(415+i*4,y-300+i*62),(690-i*2,y-306+i*66)],11,hx("C9573F"),.75) for i in range(4)]; glow(c,540,y-200,640,(1,.62,.26),.62+.12*sin(t*5))
    def trav(c,u,d,t):
        cam(c,1.12+.06*ez(u/d),520,1230); interieur(c,t,1); fig(c,430,1640,1.14,GUS,(-60+14*sin(t*5),-255),(70+14*sin(t*5),-255),eyes='s',brow=.4,mouth='s',look=(.9 if int(u*1.4)%2 else -.6,-.2),tilt=.03*sin(t*8),t=t); box(c,-100,1322,1300,46,hx("9A6A40"),8); box(c,-100,1366,1300,300,hx("6E4632")); petrin(c,t,436,None,1.0); [ln(c,[(x,1690),(x+190,1690)],9,(1,.86,.45),.85) for x in(-60,180,420,660,900)]; teinte(c,(.92,.80,.78)); glow(c,540,1700,620,(1,.74,.34),.65+.15*sin(t*5)); glow(c,820,1140,600,(1,.62,.26),.35)
    def frap(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),620,1150); seuil(c,t); fig(c,725,1560,1.06,{**DAME,'ech':hx("6FBFB0")},(-92,-215),(92,-215),eyes='o',brow=.9,mouth='p',look=(-.7,.1),t=t); c.save(); c.translate(725,1350); marmite(c,t,1.0); c.restore(); fig(c,250,1650,1.12,GUS,(-90,-190),(90,-190),eyes='o',brow=.7,mouth='m',look=(.8,0),t=t); teinte(c,(.92,.82,.84)); glow(c,300,900,700,(1,.68,.34),.35)
    def soup(c,u,d,t):
        cam(c,1+.09*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); fig(c,540,2160,2.3,{**DAME,'ech':hx("6FBFB0")},(-108,-190),(108,-190),eyes='o' if u<d*.6 else 'L',brow=1.0,mouth='p',look=(-.3,0),t=t); c.save(); c.translate(540,1800); marmite(c,t,2.3); c.restore(); [el(c,540+s*262,1690,60,52,DAME['peau']) for s in(-1,1)]; glow(c,80,800,850,(1,.66,.32),.45)
    def refus(c,u,d,t): gp(GUS,'^',.5,'p',(.3,0),1,FO,0,hl=(-60,-150),hr=(120,-320))(c,u,d,t)
    def seule(c,u,d,t):
        q=ez(u/.6); cam(c,1.04+.10*ez(u/d),640,1180); rue(c,t,1,0); fig(c,745-90*ez((u-.6)/1.6),1640,1.02,{**DAME,'ech':hx("6FBFB0")},(-92,-215),(92,-215),eyes='L',brow=1.5,mouth='t',look=(0,.7),tilt=-.05,t=t); c.save(); c.translate(745-90*ez((u-.6)/1.6),1428); marmite(c,t,.96); c.restore(); neige(c,t,130,140,(4,10)); teinte(c,(.62,.64,.92)); glow(c,745,1240,520,(1,.72,.32),.5*(1-.7*q))
    def deux(c,u,d,t): cam(c,1.0+.10*ez(u/d),540,960); k=ez((u-.25)/.35); cave(c,t,{(2,5):1,(3,2):k}); fig(c,540,1800,.95,GUS,(-90,-190),(90,-190),eyes='O',brow=1,mouth='o',look=(-.6*k,-.7),t=t); teinte(c,(.92,.86,.96))
    def deuxg(c,u,d,t): cam(c,1.0+.08*ez(u/d),540,1000); gl6(c,t,[("Gus","la boulangerie"),("Mme Petit","2, rue du Puits")],[1,ez((t-mt(6,"voisine")+.6)/.35)])
    def comp(c,u,d,t): gp(GUS,'O' if u<d*.55 else 'L',1.4,'m',(0,.2),1,("1A1530","5A4060"),0)(c,u,d,t)
    def tseule(c,u,d,t):
        cam(c,1.02+.16*ez(u/d),540+40*ez(u/d),1180); cuisine(c,t); fig(c,250,1640,1.04,DAME,(20,-262),(70,-262),assis=1,eyes='L',brow=1.5,mouth='t',look=(.8,.1),t=t); tabled(c,t); box(c,790,1180,110,16,hx("5E3A2A"),6); [box(c,x,1180,20,470,hx("5E3A2A"),6) for x in(790,884)]; box(c,770,1440,150,26,hx("7E5434"),8); teinte(c,(.70,.70,.92)); glow(c,560,1150,560,(1,.76,.42),.55)
    def court(c,u,d,t):
        cam(c,1.14,540,1240); ciel(c); o=u*520; [maison(c,(x*250-o)%1750-350,240,640+70*(x%3),x,1480) for x in range(7)]; [fen(c,(x*250-o)%1750-350+90,1000,60,84,.8 if x%2 else 0) for x in range(7)]; gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); fig(c,540,1650,1.14,GUS,(-120,-250+40*sin(t*11)),(150,-330-20*sin(t*11)),eyes='O',brow=.6,mouth='S',look=(.8,0),lean=.14,t=t,pas=t*13,obj=(1,lambda c:[(c.save(),c.rotate(a),cuil(c,1.0),c.restore()) for a in(-.35,.35)])); neige(c,t,140,430,(4,11)); teinte(c,(.68,.68,.95)); glow(c,540,1100,680,(1,.74,.4),.5)
    def cuils(c,u,d,t):
        cam(c,1+.09*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,60,130,(4,9),.8); fig(c,540,2160,2.3,GUS,(-170,-330),(170,-330),eyes='o' if u<d*.5 else '^',brow=.9,mouth='p',look=(0,0),t=t); [(c.save(),c.translate(540+s*390,1360),c.rotate(s*.14),cuil(c,2.3),c.restore(),el(c,540+s*390,1392,60,54,PEAU)) for s in(-1,1)]; glow(c,1000,800,850,(1,.66,.32),.45)
    def repas(c,u,d,t):
        q=.5+.5*sin(t*4); cam(c,1.10-.06*ez(u/d),540,1190); cuisine(c,t); fig(c,240,1640,1.06,DAME,(40,-262),(95,-290-60*q),assis=1,eyes='^',brow=.4,mouth='S',look=(.7,0),tilt=.04*sin(t*6),t=t); fig(c,840,1650,1.06,GUS,(-95,-290-60*(1-q)),(-40,-262),assis=1,eyes='^',brow=.4,mouth='S',look=(-.7,0),tilt=-.04*sin(t*6),t=t); tabled(c,t); teinte(c,(1,.90,.84)); glow(c,540,1050,800,(1,.74,.36),.5)
    def aide1(c,u,d,t):
        cam(c,1.06+.08*ez(u/d),480,1150); cage(c,t); w=.05*sin(t*6); fig(c,420,1650,1.12,GARS,(-105,-165),(105,-165),eyes='O',brow=1.4,mouth='t',look=(0,-.5),tilt=w,t=t,pas=t*3); [carton(c,420+w*(i+1)*110,1520-i*150,1.0-.06*i,("C99A64","B98450","D9AE78")[i]) for i in range(2)]; [el(c,530,1100+j*46+30*((t*1.4)%1),8,13,hx("7FC4F0"),.9) for j in range(2)]; fig(c,860,1650,1.05,SOEUR,(-150*ez(u/.6)-20,-280),(80,-190),eyes='^',brow=.5,mouth='p',look=(-.8,0),t=t); glow(c,185,780,700,(1,.95,.7),.25)
    def aide2(c,u,d,t):
        cam(c,1.10+.05*ez(u/d),540,1150); cage(c,t); b=8*abs(sin(t*6)); fig(c,290,1650-b,1.10,GARS,(-20,-235),(120,-235),eyes='^',brow=.4,mouth='S',look=(.8,0),t=t,pas=t*6); fig(c,790,1650-b,1.05,SOEUR,(-120,-245),(20,-245),eyes='^',brow=.4,mouth='S',look=(-.8,0),t=t,pas=t*6+2); carton(c,540,1440-b,1.5); teinte(c,(1,.97,.92)); glow(c,540,1050,800,(1,.86,.5),.35)
    def etd(c,u,d,t): k=1-ez((t-mt(10,"éteintes")+.35)/.5); cam(c,1.0+.06*ez(u/d),540,1000); gl6(c,t,[("Gus","la boulangerie"),("Mme Petit","2, rue du Puits")],[k,k]); glow(c,540,600,700,(.5,.6,1),.14)
    def troi(c,u,d,t): k=ez((t-mt(10,"allumée")+.5)/.35); cam(c,1.0+.22*ez(u/d),540-60*ez(u/d),960-200*ez(u/d)); cave(c,t,{(1,3):k}); glow(c,420,540,560,(1,.70,.30),.45*k)
    def ecl(c,u,d,t): cam(c,1.0+.14*ez(u/d),540,1000); gl6(c,t,[("L'école","place du Marché")],[1])
    def nuit3(c,u,d,t): c.save(); cam(c,1.0+.30*ez(u/d),540+70*ez(u/d),1010-10*ez(u/d)); ecole_n(c,t,.9+.1*sin(t*9),(.12+u*.20) if d<90 else .5); neige(c,t,90,120); teinte(c,(.72,.72,.94)); c.restore()
    AMB[:]=[('feu',mt(3,"remonté")-.3,T(4),.8),('vent',T(4),T(6),.6),('vent',mt(8,"couru")-.3,mt(8,"cuillères"),.9),('vent',T(11)-.4,DUR,.8)]; FX.extend([(.1,'clo'),(mt(2,"allume")-.3,'clo'),(mt(3,"cachée")-.1,'page'),(mt(4,"frappé")-.55,'toc'),(T(5,1)-.1,'porte'),(mt(6,"deux")-.2,'myst'),(mt(8,"frapper"),'toc'),(mt(9,"coup"),'page'),(mt(9,"oui")-.2,'clo'),(mt(10,"éteintes")-.2,'clac'),(mt(10,"allumée")-.4,'myst'),(mt(11,"normalement")-.2,'myst')]); MUS.update(style='tendre',creux=[(mt(6,"voisine")-.4,T(7)+.6,.04)]); creux(mt(10,"mais")-.1)
    return [(0,mains),(mt(1,"gus")-.15,non),(T(2)-.1,cav),(mt(2,"sienne")-1.0,sienne),(T(3)-.1,souf),(mt(3,"cachée")-.45,torch),(mt(3,"remonté")-.45,trav),(T(4)-.1,frap),(mt(4,"trop")-.6,soup),(T(5)-.1,refus),(mt(5,"mais")-.1,seule),(T(6)-.1,deux),(mt(6,"sienne")-.45,deuxg),(T(7)-.1,comp),(mt(7,"personne")-.75,tseule),(T(8)-.1,court),(mt(8,"cuillères")-.75,cuils),(mt(8,"soupe")-.1+.55,repas),(T(9)-.1,aide1),(mt(9,"feras")-.45,aide2),(T(10)-.1,etd),(mt(10,"mais")-.1,troi),(mt(10,"celle")-.15,ecl),(T(11)-.1,sus(1,1.04,nuit3,.15)),(T(12)-.1,suite(nuit3))]
def gl6(c,t,L,on,lu=1):
    """lampes de près avec étiquettes ; on = intensité de chacune"""
    gv(c,-300,2300,[(0,hx("141026")),(1,hx("2E2646"))]); [box(c,-300+i*210+(105 if j%2 else 0),-200+j*150,194,134,hx("3A3256"),10,.28) for i in range(9) for j in range(16)]; box(c,-300,1050,1700,34,hx("6A4A36")); box(c,-300,1084,1700,16,hx("3A281E"))
    for i,(n,ad) in enumerate(L):
        x=540+(i-(len(L)-1)/2)*450; o=on[i]; lampe_(c,x,1050,3.0,o,None,t+i); box(c,x-200,1120,400,170,mix(hx("A8957A"),hx("F6E8C8"),.35+.65*o),10); el(c,x,1138,8,8,hx("5E4A3A")); txt(c,n,x,1200,54,hx("3B3150")); txt(c,ad,x,1258,38,hx("5E4A6E"),bold=0); lu and glow(c,x,810,760,(1,.72,.32),.75*o)
# ---------- 56 : le gardien
BAS=dict(haut=hx("4F7E8C"),bas=hx("3A4660"),peau=hx("C98A5E"),chev=hx("8A8792"),chau=hx("2A2226"),coupe=1,moust=1,casq=hx("38506E"))
ZOE=dict(haut=hx("E3AE3E"),bas=hx("4A6FA5"),peau=hx("8E5A3C"),chev=hx("2A1B1A"),chau=hx("D2553F"),coupe=1,nattes=1)
TOM=dict(haut=hx("6A9A5A"),bas=hx("5A4A3A"),peau=PEAU,chev=hx("C9803E"),chau=hx("3A2A26"),coupe=1)
KIDS=[ZOE,TOM,{**GOSSE,'sock':0},{**ROSE,'manteau':0,'ech':None},{**ZOE,'haut':hx("C0709A"),'peau':PEAU,'chev':hx("E3BC6A")},{**TOM,'haut':hx("8E6BB0"),'peau':hx("A86B45"),'chev':hx("2A1B1A")},{**TOM,'haut':hx("D2553F"),'chev':hx("4A3428"),'lun':1},{**ROSE,'manteau':0,'ech':None,'haut':hx("4E9A92"),'chev':hx("2E1F1C"),'peau':hx("C98A5E")}]
PRE=("Zoé","Tom","Sami","Rose","Emma","Issa","Léo","Inès")
def etiq(c,x,y,s,col="FFFFFF",k=1,a=1):
    c.save(); c.translate(x,y); c.scale(k,k); c.select_font_face("Poppins",0,1); c.set_font_size(42); w=c.text_extents(s)[4]+50; box(c,-w/2,-34,w,64,hx(col),30,a); txt(c,s,0,14,42,hx("3B3150"),a=a); c.restore()
def couloir(c,t,nuit=0):
    """couloir d'école : portemanteaux, dessins, casiers"""
    gv(c,-300,1480,[(0,hx("F2DDA8")),(1,hx("F6E8C8"))]); box(c,-300,1060,1700,420,hx("6FAFA6")); box(c,-300,1046,1700,18,hx("FBF6EC")); gv(c,1480,2300,[(0,hx("C9A27A")),(1,hx("8A6248"))]); [ln(c,[(x,1484),(x+(x-540)*1.1,2300)],5,hx("A8805E"),.7) for x in range(-300,1500,170)]
    for i,x in enumerate((70,300,690,930)): 
        box(c,x,640+20*(i%2),170,210,(1,1,1),4); q=("F2B93B","4F86B8","D2553F","6A9A5A")[i]; y=640+20*(i%2)
        if i==0: el(c,x+85,y+90,40,40,hx(q)); [ln(c,[(x+85+50*cos(a),y+90+50*sin(a)),(x+85+70*cos(a),y+90+70*sin(a))],6,hx(q)) for a in(0,.8,1.6,2.4,3.2,4,4.8,5.6)]
        elif i==1: box(c,x+45,y+90,80,80,hx(q)); c.move_to(x+35,y+92); c.line_to(x+85,y+40); c.line_to(x+135,y+92); c.close_path(); src(c,hx("D2553F")); c.fill()
        elif i==2: s_=.55; c.save(); c.translate(x+85,y+110); c.scale(s_,s_); sh(c,[(0,70),(-90,-10),(-70,-70),(-22,-66),(0,-34),(22,-66),(70,-70),(90,-10)],hx(q)); c.restore()
        else: el(c,x+85,y+76,44,40,hx(q)); box(c,x+78,y+110,14,60,hx("8A5A3E"))
    box(c,-300,1130,1700,20,hx("8A5A3E"),4)
    for i in range(10): x=20+i*118; el(c,x,1152,9,9,hx("F6C667")); (i*7)%5!=2 and sh(c,[(x-10,1158),(x+10,1158),(x+44,1230),(x+40,1370),(x-40,1370),(x-44,1230)],hx(("C9573F","4A6FA5","E3AE3E","6A4E7A","4E8A72")[i%5]))
    nuit and teinte(c,(.44,.46,.78))
def classe(c,t,nuit=1):
    """salle de classe : tableau, petites tables"""
    gv(c,-300,1480,[(0,hx("E9D9B0")),(1,hx("F2E6CC"))]); gv(c,1480,2300,[(0,hx("B98A64")),(1,hx("7A543E"))]); box(c,90,560,600,360,hx("7E5434"),10); box(c,112,582,556,316,hx("2F5F52"),4); ecr=lambda s,x,y,z:(c.select_font_face("Comic Relief",0,0),c.set_font_size(z),c.move_to(x,y),src(c,(1,1,1),.8),c.show_text(s),c.new_path()); ecr("lundi",150,665,64); ecr("2 + 3 = 5",150,770,72); ln(c,[(150,800),(410,800)],5,(1,1,1),.5)
    fen(c,770,560,230,340,0 if nuit else 1,None if nuit else hx('A9D2EE')); c.save(); c.rectangle(770,560,230,340); c.clip(); neige(c,t,26,110,(3,6),.9,7,760,1010,550,910) if nuit else None; c.restore()
    for x in(30,840): box(c,x,1290,230,26,hx("D9A24A"),8); [box(c,x+q,1314,16,190,hx("6B8494"),4) for q in(20,194)]
def chaisette(c,x,y,k=1,rot=0,casse=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); [ln(c,[(s*62,-120),(s*74,0)],16,hx("6B8494")) for s in(-1,1) if not(casse and s>0)]; [ln(c,[(s*56,-130),(s*52,-290)],14,hx("6B8494")) for s in(-1,1)]; box(c,-80,-138,160,30,hx("E0602A"),12); box(c,-70,-300,140,76,hx("E0602A"),18); c.restore()
def doudou(c,x,y,k=1,rot=0,cou=1):
    """lapin en tissu recousu"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); b=hx("C9B6D8"); d=hx("A890BE"); [sh(c,[(s*14,-150),(s*34,-250),(s*62,-256),(s*66,-190),(s*44,-140)],b) for s in(-1,1)]; [ln(c,[(s*50,-50),(s*96,-10+s*6)],34,b) for s in(-1,1)]; [ln(c,[(s*26,20),(s*36,78)],38,b) for s in(-1,1)]; el(c,0,-20,62,72,b); el(c,0,-124,62,54,b); el(c,0,-8,34,42,hx("EFE6F6")); [el(c,s*22,-130,7,9,hx("2A1D22")) for s in(-1,1)]; el(c,0,-112,9,6,hx("C0709A")); cu(c,[(-12,-100),(0,-94),(12,-100)],4,hx("2A1D22"))
    if cou: ln(c,[(20,-70),(56,-26)],6,hx("D2553F")); [ln(c,[(20+i*9-9,-70+i*11+7),(20+i*9+9,-70+i*11-7)],5,hx("D2553F")) for i in range(5)]
    c.restore()
def tourn(c): ln(c,[(0,0),(46,-60)],12,hx("C9CCD8")); ln(c,[(-24,32),(6,-8)],30,hx("D2553F"))
def brioche(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); el(c,0,-24,46,30,hx("D98E3F")); el(c,0,-52,22,20,hx("EDB062")); el(c,-12,-34,14,7,hx("FBE0AE"),.8); c.restore()
def panier(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); [brioche(c,q,-86+r,.95) for q,r in((-70,0),(0,-4),(70,0),(-36,-34),(36,-34))]; sh(c,[(-130,-92),(130,-92),(104,4),(-104,4)],hx("A8743E")); [ln(c,[(-122+i*4,-70+i*26),(122-i*4,-70+i*26)],8,hx("7E5434")) for i in range(3)]; c.restore()
def s56():
    def foul(c,u,d,t):
        cam(c,1.04+.16*ez(u/d),540,1180); couloir(c,t); fig(c,540,1540,1.42,BAS,(-90,-190),(96,-280),eyes='s',brow=.8,mouth='s',look=(0,.1),t=t,obj=(1,lambda c:(ln(c,[(0,-120),(10,330)],14,hx("A8743E")),box(c,-50,320,120,36,hx("C9573F"),10))))
        for i in range(8):
            s=1 if i%2 else -1; X=((i*230+t*230*s*(1+.12*(i%3)))%1500)-210; k=.80+.05*(i%3); Y=1740+34*(i%3); k*=.86; fig(c,X,Y,k,KIDS[i],(-70,-210+30*sin(t*8+i)),(70,-210-30*sin(t*8+i)),eyes='^',brow=.3,mouth='S',look=(.7*s,0),t=t+i,pas=t*9+i); etiq(c,X,Y-(620+75*(i%3))*k,PRE[i],("FFE3A0","CFE8FF","FFD9C9","D9F0CF")[i%4])
    def qui(c,u,d,t):
        cam(c,1+.09*u/d); flou(c,t,hx("6FAFA6"),hx("F2DDA8")); fig(c,540,2160,2.25,BAS,(-60,-150),(60,-150),eyes='s',brow=1.1,mouth='m',look=(0,.2),t=t); q=ez((u-.1)/.3); etiq(c,540,560,"? ? ?","FFFFFF",2.1*q+.001); glow(c,1000,800,850,(1,.85,.5),.25)
    def trouve(c,u,d,t):
        cam(c,1.02+.06*ez(u/d),520,1180); couloir(c,t,1); box(c,620,820,300,670,hx("5E3A2A"),10); box(c,644,844,252,646,hx("F0B46A"),4); c.save(); c.rectangle(644,844,252,646); c.clip(); fig(c,780,1500,.80,{k:hx("6E4438") if isinstance(v,tuple) else v for k,v in BAS.items()},(-70,-240),(60,-200),eyes='-',mouth='m',assis=1,t=t); c.restore(); fig(c,250+90*ez(u/d),1650,1.12,GUSV,(-90,-190),(120,-330),eyes='O',brow=.9,mouth='o',look=(.8,-.1),t=t,pas=t*5 if u<d*.7 else None,obj=(1,lambda c:(ln(c,[(0,0),(0,40)],6,hx("20181C")),el(c,0,80,30,38,hx("FFD98A")),box(c,-22,34,44,16,hx("2A2024"),6)))); glow(c,770,1150,560,(1,.70,.32),.6); glow(c,440,1330,460,(1,.72,.34),.6)
    def rep(c,u,d,t):
        cam(c,1.08+.08*ez(u/d),560,1210); classe(c,t); a=.10*sin(t*7); fig(c,400,1640,1.10,BAS,(20,-190),(150+10*sin(t*9),-215),assis=1,eyes='o',brow=.2,mouth='s',look=(.7,.7),tilt=.05,t=t,obj=(1,lambda c:(c.rotate(.9+a),tourn(c)))); chaisette(c,690,1650,1.0,.14,0); teinte(c,(.58,.56,.82)); lanterne(c,560,700); glow(c,560,1150,820,(1,.74,.36),.75); fig(c,985,1690,1.0,GUSV,(-90,-190),(90,-190),eyes='o',brow=.7,mouth='m',look=(-.9,0),t=t)
    def bp(eyes,brow,m,look,**k): return gp(BAS,eyes,brow,m,look,1,("3A3460","B07A5E"),0,**k)
    def zoe(c,u,d,t):
        cam(c,1.06+.05*ez(u/d),540,1200); classe(c,t,0); r=.20*sin(t*3.4); c.save(); c.translate(560,1640); c.rotate(r-.12); chaisette(c,0,10,1.75); fig(c,0,-60,.92,ZOE,(-120,-330),(120,-330),assis=1,eyes='^',brow=.5,mouth='S',t=t); c.restore(); box(c,730,1290,330,30,hx("D9A24A"),8); [box(c,x,1318,18,330,hx("6B8494"),4) for x in(760,1010)]; etiq(c,560,800,"Zoé","FFE3A0",1.5); teinte(c,(1,.97,.92)); glow(c,880,740,800,(1,.92,.6),.35)
    def doud(c,u,d,t): cam(c,1.0+.12*ez(u/d),540,1000); flou(c,t,hx("3A3460"),hx("B07A5E")); doudou(c,540,1050,2.7,.04*sin(t*3)); [(ln(c,[(540+s*620,1720),(540+s*300,1240)],170,mix(BAS['haut'],(0,0,0),.1)),el(c,540+s*232,1130,92,84,BAS['peau'])) for s in(-1,1)]; glow(c,540,700,700,(1,.76,.4),.16)
    def tom(c,u,d,t):
        cam(c,1.05+.08*ez(u/d),540,1230); couloir(c,t); k=int(u*1.6)%2; fig(c,540,1640,1.15,TOM,(-150,-250),(150,-250),eyes='L',brow=1.5,mouth='t',look=(.9 if k else -.9,.3),t=t); etiq(c,540,850,"Tom","CFE8FF",1.4); [txt(c,"?",x,y+12*sin(t*2+x),130,hx("C9573F"),a=.85) for x,y in((250,1000),(840,960))]; teinte(c,(.90,.88,.98))
    def dem(c,u,d,t): gp(GUSV,'o',.7,'p',(-.3,0),1,sn=0,fd=("3A3460","B07A5E"))(c,u,d,t)
    def tourv(c,u,d,t):
        k=ez((u-.35)/.5); cam(c,1+.10*u/d); flou(c,t,hx("3A3460"),hx("B07A5E")); fig(c,540,2160,2.25,BAS,(-60,-150),(140,-330+150*k),eyes='o' if k<.4 else 'O',brow=.4+.9*k,mouth='m' if k<.6 else 'o',look=(.2,0),t=t,obj=(1,lambda c:(c.rotate(.4+.8*k),c.scale(1.2,1.2),tourn(c)))); glow(c,1000,800,850,(1,.66,.32),.45)
    def ans(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1100); couloir(c,t,0); k=u/d*4; teinte(c,((.62,.66,.98),(1,.94,.84),(.98,.84,.74),(.70,.70,.98))[int(min(3.9,k))]); fig(c,540,1640,1.10,BAS,(-90,-190),(110,-280),eyes='s',brow=1.1,mouth='m',look=(0,.5),t=t,obj=(1,lambda c:(ln(c,[(0,-120),(10,330)],14,hx("A8743E")),box(c,-50,320,120,36,hx("C9573F"),10)))); rr(c,330,560,420,190,30); src(c,(1,1,1),.95); c.fill(); txt(c,str(min(12,1+int(u/max(.4,d*.8)*12)))+(" an" if u<d*.06 else " ans"),540,690,120,hx("C9573F"))
    def basi(c,u,d,t): gp(BAS,'L' if u<d*.55 else '^',.9,'p' if u<d*.75 else 's',(0,0),1,("6A4A5E","E0A070"),0)(c,u,d,t); q=ez((t-mt(5,"basile",0)+.05)/.25); q>0 and etiq(c,540,540,"Basile","FFE3A0",2.2*q)
    def brio(c,u,d,t):
        cam(c,1.0+.07*ez(u/d),540,1180); couloir(c,t); fig(c,540,1610,1.12,GUS,(-95,-215),(95,-215),eyes='^',brow=.4,mouth='S',t=t); panier(c,540,1420,1.05); [fig(c,x,1720+12*(i%2)-14*abs(sin(t*7+i)),.80,KIDS[j],(-60,-300 if x>540 else -200),(60,-300 if x<540 else -200),eyes='^',brow=.4,mouth='S',look=(.7 if x<540 else -.7,-.4),t=t+i) for i,(x,j) in enumerate(((130,0),(300,6),(800,4),(960,5)))]; teinte(c,(1,.97,.92)); glow(c,540,900,900,(1,.8,.4),.10)
    def rac(c,u,d,t):
        k=ez((t-mt(6,"recousu")+.3)/.3); cam(c,1.04+.08*ez(u/d),540,1230); couloir(c,t); fig(c,330,1630,1.12,GUS,(-90,-190),(130,-300),eyes='o',brow=.6,mouth='p',look=(.8,.3),t=t); fig(c,740,1680,.98,TOM,(-52,-215),(52,-215),eyes='L' if k<.5 else '^',brow=1.1,mouth='o' if k<.5 else 'S',look=(-.6,-.3),t=t); doudou(c,740,1500,.92,.05*sin(t*4)); teinte(c,(1,.96,.92)); glow(c,540,900,900,(1,.8,.4),.10)
    def defi(c,u,d,t):
        cam(c,1.0+.05*ez(u/d),540,1180); couloir(c,t); fig(c,800,1610,1.14,BAS,(-90,-190),(110,-400 if u>d*.5 else -190),eyes='O' if u<d*.4 else 'L',brow=1.1,mouth='o' if u<d*.4 else 's',look=(-.8,.2),t=t)
        for i in range(8): X=1000-(i*240-u*330+80)-420; X=u*430-i*235+430; fig(c,X,1720,.84,KIDS[i],(-70,-200),(95,-420+30*sin(t*10+i)),eyes='^',brow=.4,mouth='S',look=(.8,-.3),t=t+i,pas=t*8+i) if X>-200 else None
        glow(c,540,900,900,(1,.80,.4),.10)
    def bonj(c,u,d,t):
        cam(c,1.02+.05*ez(u/d),540,1180); couloir(c,t); [fig(c,x,1700-16*abs(sin(t*8+i)),.86,KIDS[j],(-70,-200),(80,-430),eyes='^',brow=.5,mouth='S',look=(0,-.2),t=t+i) for i,(x,j) in enumerate(((130,7),(330,0),(540,1),(750,3),(950,5)))]; q=ez(u/.2); bulle(c,540,830,["Bonjour,","Basile !"],q,120); teinte(c,(1,.98,.94)); glow(c,540,1000,900,(1,.8,.4),.10)
    def emu(c,u,d,t): gp(BAS,'L',1.2,'S',(0,.1),1,("6FAFA6","F2DDA8"),0,hl=(-60,-150),hr=(50,-300))(c,u,d,t); [el(c,540+s*88,1192+260*((t*.5+.3*s)%1),11,17,hx("BFE3FF"),.9*(1-((t*.5+.3*s)%1))) for s in(-1,1)]
    def crois_(c,u,d,t):
        n=int(cl(u/d,0,.99)*3); w=u-d*n/3; k=ez(w/.22); cam(c,1.06-.02*k,540,1150)
        if n==0: # chauffeur de bus
            flou(c,t,hx("7FA8D6"),hx("FFE0B8")); fig(c,540,1880,1.5,{**GARS,'haut':hx("33507A"),'casq':hx("24385A"),'chev':hx("4A3428"),'moust':1},(-150,-330),(150,-330),eyes='o',brow=.4,mouth='s',look=(0,0),t=t); box(c,-300,1560,1700,900,hx("3F8A5E"),40); c.arc(540,1500,250,pi,2*pi); c.set_line_width(38); src(c,hx("24283A")); c.stroke(); [box(c,x,300,46,1300,hx("3F8A5E")) for x in(40,994)]; box(c,40,300,1000,120,hx("3F8A5E")); box(c,340,322,400,76,hx("20283A"),10); txt(c,"BUS",540,382,58,hx("FFC14A"))
        elif n==1: # caissière
            gv(c,-300,1480,[(0,hx("BFD8E0")),(1,hx("E9EEF0"))]); [(box(c,-20,620+r*170,1120,18,hx("8A97A8"),4),[box(c,30+j*92,620+r*170-(70+34*rn(j,r+3)),62,70+34*rn(j,r+3),hx(("D2553F","E3AE3E","4F86B8","6A9A5A")[(j+r)%4]),8) for j in range(12)]) for r in range(4)]; fig(c,540,1700,1.35,{**FEMME,'haut':hx("C9573F")},(-60,-240),(110+20*sin(t*6),-250),eyes='o',brow=.5,mouth='s',look=(.2,.2),t=t); box(c,-300,1400,1700,1000,hx("5A6A80")); box(c,-300,1384,1700,40,hx("2A3040")); [brioche(c,(x+t*90)%1300-100,1388,1.1) for x in(0,430,860)]
        else: # facteur
            rue(c,t,1,1); fig(c,420,1680,1.35,{**GP2,'haut':hx("E3AE3E"),'casq':hx("33507A")},(-60,-210),(150,-330),eyes='o',brow=.5,mouth='s',look=(.4,0),t=t,obj=(1,lambda c:(c.translate(20,-30),lettre(c,.6))))
        etiq(c,540,500,"Prénom : ?","FFFFFF",1.7*k+.001)
    def demain(c,u,d,t): 
        cam(c,1.0+.06*ez(u/d),540,1200); rue(c,t,1,1); fig(c,790,1650,1.12,{**GP2,'haut':hx("E3AE3E"),'casq':hx("33507A")},(-90,-190),(90,-190),eyes='^' if u>.7 else 'O',brow=.7,mouth='S' if u>.7 else 'o',look=(-.8,.3),t=t); fig(c,330,1690,.92,ZOE,(-80,-190),(150,-255),eyes='^',brow=.5,mouth='p',look=(.8,-.4),t=t); bulle(c,470,860,["Tu t'appelles","comment ?"],ez((u-.1)/.25),84,-1); glow(c,540,1100,800,(1,.86,.5),.3)
    def soir(c,u,d,t):
        cam(c,1.02+.12*ez(u/d),540,1190); interieur(c,t,1); fig(c,330,1650,1.12,GUS,(-90,-190),(90,-190),eyes='o',brow=.6,mouth='m',look=(.8,0),t=t); fig(c,770,1650,1.12,{**BAS,'manteau':0,'ech':hx("C9573F")},(-110,-300) ,(90,-190),eyes='o',brow=.7,mouth='p',look=(-.8,.1),lean=-.05,t=t); teinte(c,(.80,.68,.74)); glow(c,800,1160,620,(1,.62,.26),.45)
    def gam(c,u,d,t):
        k=u/d; cam(c,1.10,480+200*k,1010+110*k); gv(c,-300,2600,[(0,hx("3A3056")),(1,hx("141024"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("5A4C78"),8,.32) for i in range(12) for j in range(-1,20) if rn(i*31+j,8)<.5]
        c.move_to(-400,2700); c.line_to(-400,1180); [c.line_to(-200+i*125,1180+i*78) or c.line_to(-200+(i+1)*125,1180+i*78) for i in range(12)]; c.line_to(1500,2700); c.close_path(); src(c,hx("241C38")); c.fill(); [box(c,-206+i*125,1174+i*78,137,16,hx("9A8AB0"),4) for i in range(12)]; x=230+470*k; fig(c,x,1180+(x+200)/125*78-70+8*abs(sin(t*6)),.74,{**GOSSE,'sock':0,'peau':BAS['peau'],'chev':hx("3A2A26"),'haut':BAS['haut']},(-90,-240),(120,-260),eyes='O',brow=1,mouth='o',look=(.7,.4),t=t,pas=t*6); teinte(c,(.92,.80,.74)); glow(c,1150,1500,900,(1,.70,.30),.8)
    def murl(c,u,d,t,f=1):
        k=ez((u-.2)/.9) if d<90 else 1; p=k*(.85+.15*sin(t*4.1)); gv(c,-300,2300,[(0,hx("FFC765")),(1,hx("F08A2E"))]); src(c,hx("120E1C"),1-p); c.paint()
        for i in range(9):
            for j in range(16):
                x=-300+i*210+(105 if j%2 else 0); y=-200+j*150; D=math.hypot(x+97-540,(y+67-930)*.8); e=cl(1-D/760); g=16*e*k+1; box(c,x+g/2-6,y+g/2-6,206-g,146-g,mix(mix(hx("2A2440"),hx("4A4068"),.3+.7*rn(i*31+j,9)),hx("A8623E"),.30*e*k),8)
        glow(c,540,930,900,(1,.68,.28),.55*p)
    def mur1(c,u,d,t): c.save(); cam(c,1.0+.10*ez(u/d),540,1000); murl(c,u,d,t); fig(c,235,1780,1.15,GP,(-90,-190),(150,-330),eyes='L',brow=1.3,mouth='t',look=(.8,-.3),t=t); c.restore()
    def brule_(c,u,d,t):
        k=1.0; cam(c,1.0+.06*ez(u/d),540,960); flou(c,t,hx("0E0C1E"),hx("3A2A40")); lampe_(c,540,1150,4.2,1,None,t); glow(c,540,820,900,(1,.70,.30),.95); q=cl(u/max(.5,d*.8)); rr(c,250,1190,580,150,24); src(c,hx("F6E8C8")); c.fill(); txt(c,str(int(1+39*q))+" ans",540,1300,110,hx("C9573F"))
    def murs(c,u,d,t): c.save(); cam(c,1.0+.26*ez(u/d),540,930); murl(c,99,100,t); c.restore()
    AMB[:]=[('tic',T(2),T(4),.7),('vent',mt(2,"trois")-.3,T(3),.4),('feu',T(9),mt(9,"petit"),.8)]; FX.extend([(.05,'clo'),(mt(1,"aucun")-.1,'myst'),(mt(2,"réparer"),'clac'),(mt(3,"balance"),'porte'),(mt(3,"tom")-.1,'page'),(mt(5,"posé")+.1,'clac'),(mt(5,"basile"),'clo'),(mt(6,"recousu")-.1,'clo'),(mt(7,"bonjour")-.1,'clo'),(mt(8,"quelqu"),'page'),(mt(8,"demande"),'clo'),(mt(9,"parlé")-.2,'porte'),(mt(10,"lampe")-.1,'myst')]); MUS.update(style='tendre',creux=[(T(4)-.1,mt(5,"basile")-.2,.04)]); creux(mt(9,"quand")-.3)
    return [(0,foul),(mt(1,"aucun")-.15,qui),(T(2)-.1,trouve),(mt(2,"train")-.4,rep),(T(3)-.1,bp('o',.4,'p',(.3,.1))),(mt(3,"balance")-.75,zoe),(mt(3,"doudou")-.4,doud),(mt(3,"cherche")-.25,tom),(T(4)-.1,dem),(T(5)-.1,tourv),(mt(5,"douze")-.2,ans),(mt(5,"basile")-.35,basi),(T(6)-.1,brio),(mt(6,"raconté")-.35,rac),(T(7)-.1,defi),(mt(7,"bonjour")-.15,bonj),(T(8)-.1,crois_),(mt(8,"demain")-.1,demain),(T(9)-.1,soir),(mt(9,"petit")-.7,gam),(T(10)-.1,mur1),(mt(10,"brûle")-.3,brule_),(mt(10,"jamais")-.35,sus(1,1.04,murs,.10)),(T(11)-.1,suite(murs))]
# ---------- 57 : la porte de l'île
ISA=dict(haut=hx("3F7A86"),bas=hx("3F7A86"),peau=hx("F0C3A4"),chev=hx("DADDE8"),chau=hx("8E5A6A"),coupe=1,long=1,robe=1,manteau=1,ech=hx("D98A5A"))
def eau(c,t,y0,haut_,bas_c,n=9):
    gv(c,y0,2300,[(0,haut_),(1,bas_c)]); [ln(c,[(x+70*sin(t*.6+r+i),y0+16+r*r*9),(x+80+34*r*.5+70*sin(t*.6+r+i),y0+16+r*r*9)],3+r*.9,(.85,.92,1),.28) for r in range(n) for i,x in enumerate(range(-160,1300,190+r*18))]
def maisonnette(c,x,y,k=1,lum=1,t=0):
    c.save(); c.translate(x,y); c.scale(k,k); box(c,-150,-190,300,190,hx("D9D2C8")); c.move_to(-180,-184); c.line_to(0,-310); c.line_to(180,-184); c.close_path(); src(c,hx("7A4A4A")); c.fill(); box(c,78,-318,40,90,hx("8E6A5E")); [el(c,98+26*((t*.4+i/4)%1)+10*sin(t+i),-330-150*((t*.4+i/4)%1),12+24*((t*.4+i/4)%1),10+20*((t*.4+i/4)%1),(.85,.88,.95),.35*(1-((t*.4+i/4)%1))) for i in range(4)]; box(c,-40,-124,64,124,hx("3A5A86"),4); fen(c,60,-130,60,60,lum); fen(c,-122,-130,52,60,0); c.restore()
def ile(c,t,k=1,jour=0,lum=1):
    """la petite maison au bout de l'île"""
    ciel(c,jour); jour<.5 and el(c,800,360,86,86,hx("FFF3D0")); eau(c,t,1080,mix(hx("35457E"),hx("9CC4DC"),jour),mix(hx("141B3E"),hx("4E86AE"),jour)); jour<.5 and [ln(c,[(800-w,1110+i*46),(800+w,1110+i*46)],8,(1,.95,.8),.35) for i,w in enumerate((60,86,54,96,70,40))]
    sh(c,[(180,1130),(300,1010),(470,960),(640,972),(790,1040),(900,1130),(700,1170),(350,1168)],hx("3E5A56")); sh(c,[(200,1132),(360,1080),(720,1090),(880,1132),(700,1170),(350,1168)],hx("5E5A6E")); maisonnette(c,520,985,.80,lum,t); [ln(c,[(690,1010),(700+6*sin(t*1.5),900)],9,hx("3A2A2E")),sh(c,[(640,920),(690,850),(760,860),(800,910),(740,945)],hx("2F5A4E"))]
def porteb(c,t,meteo=0,lum=.0,o=0,z=0,jour=0):
    """la porte bleue vue de face ; lum : filet de lumière dessous ; o : entrouverte"""
    gv(c,-300,1560,[(0,hx("B9AFA6")),(1,hx("D6CDC0"))]); [box(c,-300+i*190+(95 if j%2 else 0),-200+j*110,172,94,hx("A89C94"),16,.45) for i in range(10) for j in range(17) if rn(i*31+j,12)<.55]; gv(c,1560,2300,[(0,hx("8A7F7A")),(1,hx("5A5254"))]); box(c,270,1540,540,46,hx("A89C94"),10); box(c,300,640,480,910,hx("F2EDE4"),14)
    box(c,330,672,420,870,hx("2C4570"),6); lum>0 and glow(c,540,1545,420,(1,.76,.36),.7*lum); 
    if o>0: gv(c,672,1542,[(0,hx("FFD98A")),(1,hx("F0A050"))],330,420)
    w=420*(1-.86*o); box(c,330,672,w,870,hx("33588E"),6); [box(c,330+w*a,y,w*.36,h,hx("28487A"),6) for a in(.09,.55) for y,h in((730,330),(1110,370))]; el(c,330+w*.92,1130,15,15,hx("F6C667")); box(c,330+w*.92-6,1160,12,24,hx("1C2A48"),4); o<.05 and box(c,480,1010,120,34,hx("C99A3A"),6); lum>0 and box(c,336,1534,408,9,(1,.9,.6),4,lum)
    el(c,190,800,36,46,hx("FFD98A") if not jour else hx("E9E2D2")); box(c,160,744,60,20,hx("2A2024"),6)
def pluie(c,t,n=90): [ln(c,[(x,y),(x-16,y+66)],5,(.80,.88,1),.55) for i in range(n) for x,y in(((rn(i,1)*1300-60-t*260*(.6+rn(i,4)*.3))%1300-100,(rn(i,2)*2100+t*2100*(.8+.4*rn(i,3)))%2100-100),)]
def sacp(c,x,y,k=1,date=None,plein=0,rot=0):
    """sac à pain en papier"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); plein and pain(c,0,-120,1.15,1); sh_=[(-52,-150),(-30,-160),(-10,-150),(12,-160),(32,-150),(52,-158),(56,0),(-56,0)]; c.move_to(*sh_[0]); [c.line_to(*q) for q in sh_[1:]]; c.close_path(); src(c,hx("D9B684")); c.fill(); box(c,34,-150,20,150,(0,0,0),0,.08); sh(c,[(-22,-70),(-8,-92),(8,-92),(22,-70),(10,-74),(-10,-74)],hx("8E5A32")); date and txt(c,date,0,-24,24,hx("5E3A2A")); c.restore()
def pile(c,x,y,n,k=1):
    for i in range(n): box(c,x-70*k+3*rn(i+int(x),2),y-(i+1)*17*k,140*k,14*k,mix(hx("D9B684"),hx("C49A62"),rn(i+int(x),1)),4)
def rayons(c,q=1):
    """le mur de sacs pliés"""
    gv(c,-300,2300,[(0,hx("7A4E44")),(1,hx("4A2F34"))])
    for r in range(7): y=470+r*200; box(c,-300,y,1700,20,hx("5E3A2A"),4); [pile(c,-20+j*180,y,7+int(3*rn(j,r)),1.05) for j in range(7)]
def s57():
    G={**GUSV,'ech':hx("6FBFB0")}
    def pz(c,x,y,k,t,**z): fig(c,x,y,k,G,t=t,**z)
    def sais(c,u,d,t):
        n=u/d*4; i=int(min(3.9,n)); cam(c,1.0+.12*ez(u/d),540,1235); porteb(c,t); [None,lambda:[sh(c,[(X,Y),(X+30,Y-16),(X+56,Y+4),(X+26,Y+18)],hx("D9803A")) for q in range(16) for X,Y in(((rn(q,1)*1300+t*170)%1300-100,(rn(q,2)*2000+t*260)%2000),)],lambda:neige(c,t,130,220,(5,12)),lambda:pluie(c,t)][i] and [None,lambda:[sh(c,[(X,Y),(X+30,Y-16),(X+56,Y+4),(X+26,Y+18)],hx("D9803A")) for q in range(16) for X,Y in(((rn(q,1)*1300+t*170)%1300-100,(rn(q,2)*2000+t*260)%2000),)],lambda:neige(c,t,130,220,(5,12)),lambda:pluie(c,t)][i](); teinte(c,((1,.96,.88),(1,.84,.70),(.76,.80,1),(.60,.66,.88))[i]); [(c.save(),c.translate(420+240*rn(j,1),1560+70*rn(j,2)),c.rotate((rn(j,3)-.5)*.9),lettre(c,.52),c.restore()) for j in range(int(cl(u/d*1.15)*15))]; s=ez((u-.02)/.25); c.save(); c.translate(540,555); c.scale(s+.001,s+.001); box(c,-220,-80,440,150,(1,1,1),40); txt(c,str(int(min(40,1+u/(d*.85)*40)))+" ans",0,34,110,hx("C9573F")); c.restore()
    def vieu(c,u,d,t): cam(c,1.02+.12*ez(u/d),540,1050); ile(c,t); teinte(c,(.86,.86,1)); glow(c,592,920,330,(1,.74,.34),.6)
    def barq(c,u,d,t):
        q=ez(u/d); cam(c,1.04,540,1100); c.save(); c.translate(330,140); c.scale(.55,.55); ile(c,t); c.restore(); ciel(c); el(c,220,330,74,74,hx("FFF3D0")); eau(c,t,1080,hx("35457E"),hx("141B3E")); sh(c,[(640,1100),(720,1040),(840,1020),(960,1050),(1040,1100)],hx("3E5A56")); maisonnette(c,840,1040,.42,1,t); y=1500+14*sin(t*2); x=250+150*q; pz(c,x,y+130,1.12,t,hl=(-150+40*sin(t*3),-250),hr=(110,-250),eyes='o',brow=.5,mouth='s',look=(.8,-.2),lean=.05*sin(t*3)); pain(c,x+150,y+20,1.0,1,.5); sh(c,[(x-290,y-20),(x+330,y-30),(x+230,y+130),(x-190,y+130)],hx("8E4A3A")); ln(c,[(x-288,y-18),(x+326,y-28)],20,hx("E9D3AE")); ln(c,[(x-150+40*sin(t*3),y-130),(x-300+70*sin(t*3),y+190)],14,hx("C99A64")); eau(c,t+3,1640,hx("26346A"),hx("10163A"),5); lanterne(c,x+250,y-110) if 0 else (box(c,x+240,y-150,10,130,hx("2A2024")),el(c,x+245,y-170,30,38,hx("FFD98A"))); teinte(c,(.84,.84,1)); glow(c,x+245,y-170,560,(1,.72,.34),.6); glow(c,862,1010,200,(1,.74,.34),.6)
    def dos(c,x,y,k,t,poing=0):
        """Gus de dos"""
        c.save(); c.translate(x,y); c.scale(k,k); [ln(c,[(s*40,-150),(s*42,-30)],56,G['bas']) for s in(-1,1)]; [el(c,s*50,-12,40,21,G['chau']) for s in(-1,1)]; ln(c,[(42,-60),(42,-30)],40,OR); ln(c,[(-84,-318),(-120,-230),(-96,-160)],54,mix(G['haut'],(0,0,0),.1)); el(c,-94,-150,25,25,PEAU); ln(c,[(84,-318),(150,-372),(112-poing*14,-470)],54,mix(G['haut'],(0,0,0),.1)); el(c,108-poing*18,-492,28,28,PEAU); sh(c,[(-86,-348),(0,-364),(86,-348),(114,-240),(104,-120),(0,-108),(-104,-120),(-114,-240)],G['haut']); c.translate(0,-440); el(c,0,14,94,92,hx("6B4A38")); sh(c,[(-98,-6),(-90,-92),(-40,-136),(40,-136),(90,-92),(98,-6),(0,14)],G['bonnet']); rr(c,-102,-34,204,42,20); src(c,mix(G['bonnet'],(0,0,0),.12)); c.fill(); el(c,0,-142,26,26,(1,.97,.92)); rr(c,-70,76,140,44,22); src(c,G['ech']); c.fill(); c.restore()
    def frappe(c,u,d,t): cam(c,1.10+.05*ez(u/d),540,1200); porteb(c,t,0,.5); sacp(c,392,1640,1.0,None,1,-.06); dos(c,520,1720,1.18,t,max(0,sin(t*16)) if (u*1.0)%1.3<.6 else 0); teinte(c,(.60,.62,.92)); glow(c,190,800,640,(1,.74,.36),.6)
    def rien(c,u,d,t): cam(c,1.20+.10*ez(u/d),560,1150); porteb(c,t,0,.5); teinte(c,(.52,.54,.86)); glow(c,190,800,560,(1,.74,.36),.5); glow(c,540,1545,360,(1,.76,.36),.35)
    def pose(c,u,d,t):
        q=ez((u-.1)/.5); r=ez((u-d*.5)/(d*.5)); cam(c,1.10,540,1230); porteb(c,t,0,.5); sacp(c,560,1590-70*(1-q),1.25,None,1); pz(c,310-300*r,1720,1.12,t,hl=(-90,-190),hr=(180-90*r,-160),eyes='s' if r<.1 else '-',brow=1.1,mouth='t',look=(.7*(1-r)-.6*r,.6),lean=.14*(1-r),pas=t*7 if r>.02 else None); teinte(c,(.62,.64,.92)); glow(c,190,800,640,(1,.74,.36),.55)
    def tous(c,u,d,t):
        s1=mt(4,"pluie")-T(4)-.35; s2=mt(4,"vent")-T(4)-.45; m=0 if u<s1 else 1 if u<s2 else 2; cam(c,1.08+.05*ez(u/d),540,1200); porteb(c,t,0,.45); w=.10 if m==2 else 0
        pz(c,400,1700,1.12,t,hl=(-90,-190) if m!=1 else (-60,-330),hr=(110,-240),eyes=('o','-','-')[m],brow=(.6,1.0,-.4)[m],mouth=('s','t','t')[m],look=(.6,.1),lean=w+.02*sin(t*9)*(m==2),obj=(1,lambda c:sacp(c,14,70,.95,None,1)))
        if m==1: c.save(); c.translate(400,1330); c.rotate(-.12); ln(c,[(-60,0),(-60,-330)],12,hx("5E3A22")); c.move_to(-300,-300); c.arc(-60,-300,240,pi,0); c.close_path(); src(c,hx("C9573F")); c.fill(); [ln(c,[(-60,-538),(-60+p,-304)],6,(0,0,0),.15) for p in(-110,0,110)]; c.restore(); pluie(c,t,110)
        if m==2: [cu(c,[(X,Y),(X+120,Y-26),(X+250,Y+14),(X+380,Y-10)],7,(1,1,1),.35) for i in range(9) for X,Y in(((rn(i,1)*1800+t*1300)%1800-400,250+rn(i,2)*1400),)]; neige(c,t,70,520,(4,9),.8)
        if m==0: neige(c,t,60,120)
        teinte(c,((.66,.66,.94),(.52,.58,.84),(.58,.60,.90))[m]); glow(c,190,800,640,(1,.74,.36),.55)
    def ferm(c,u,d,t): cam(c,1.0+.22*ez(u/d),540,1300); porteb(c,t,0,.45); sacp(c,560,1590,1.25,None,1); neige(c,t,60,120); teinte(c,(.50,.52,.86)); glow(c,540,1545,400,(1,.76,.36),.3)
    def mois(c,u,d,t):
        cam(c,1.08+.10*ez(u/d),540,1280); porteb(c,t,0,.6); fig(c,540,1700,1.16,G,(-40,-215),(40,-215),assis=1,eyes='L',brow=1.4,mouth='p' if u>d*.35 else 't',look=(0,.6),tilt=.05,t=t); sacp(c,770,1650,1.0,None,1); neige(c,t,70,120); teinte(c,(.60,.62,.92)); glow(c,190,800,640,(1,.74,.36),.5); glow(c,540,1545,420,(1,.76,.36),.3)
    def der(c,u,d,t): gp(G,'s',1.4,'p',(0,.6),-1,hl=(-60,-150),hr=(60,-150))(c,u,d,t)
    def clef(c,u,d,t):
        k=ez((t-mt(6,"tourner")+.35)/.5); cam(c,1.0+.12*ez(u/d),540,960); gv(c,-300,2300,[(0,hx("33588E")),(1,hx("1F3A66"))]); box(c,-300,-300,560,2600,hx("28487A"),0); box(c,240,-300,24,2600,hx("1C2F58")); rr(c,380,520,320,860,60); src(c,hx("C99A3A")); c.fill(); rr(c,404,544,272,812,46); src(c,hx("A8741E")); c.fill(); el(c,540,740,104,104,hx("F6C667")); el(c,516,712,40,34,(1,1,1),.35); el(c,540,1090,48,48,hx("120E1C")); box(c,520,1100,40,140,hx("120E1C"),10)
        c.save(); c.translate(540,1090); c.rotate(1.57*k); el(c,0,0,26,26,hx("E9E2D2")); box(c,-10,0,20,96,hx("E9E2D2"),6); c.restore(); box(c,955,-300,30,2600,(1,.9,.6),0,k); glow(c,970,960,760,(1,.76,.36),.9*k); teinte(c,(.74,.72,.92))
    def ouv(c,u,d,t):
        o=ez((u-.05)/.9); cam(c,1.06+.05*ez(u/d),540,1200); porteb(c,t,0,1,o); c.save(); c.rectangle(330+420*(1-.86*o),672,420*.86*o,870); c.clip(); c.save(); c.translate(180,300); c.scale(.75,.75); rayons(c); c.restore(); fig(c,590,1550,1.06,ISA,(-90,-190),(70,-250),eyes='L',brow=1.2,mouth='m',look=(-.3,.2),t=t); c.restore(); neige(c,t,60,110); teinte(c,mix((.60,.62,.92),(.92,.84,.86),o)); glow(c,540,1500,560,(1,.72,.34),.28*o)
    def sacs_(c,u,d,t): cam(c,1.30-.28*ez(u/d),540,1000); rayons(c); teinte(c,(1,.90,.80)); glow(c,540,900,900,(1,.74,.36),.4); poudre(c,t,50,.8)
    def sacd(c,u,d,t):
        cam(c,1.0+.08*ez(u/d),540,1000); table_(c); 
        for i,(x,y,r,s) in enumerate(((290,1010,-.09,"3 nov."),(790,1000,.07,"4 nov."),(540,1420,.02,"5 nov."))): q=ez((u-i*.22)/.25); q>0 and sacp(c,x,y-60*(1-q),2.5,s,0,r)
        teinte(c,(1,.92,.84)); glow(c,820,420,900,(1,.74,.4),.3)
    def dit(c,u,d,t): gp(ISA,'L',1.3,'p',(-.2,.2),1,("4A3038","C98A5A"),0)(c,u,d,t)
    def ecou(c,u,d,t):
        """de l'autre côté de la porte, elle écoute"""
        cam(c,1.03+.09*ez(u/d),540,1200); gv(c,-300,1540,[(0,hx("6A4A4E")),(1,hx("A8705A"))]); gv(c,1540,2300,[(0,hx("6E4A3E")),(1,hx("38242A"))]); box(c,500,620,480,930,hx("4A2F34"),12); box(c,530,652,420,890,hx("33588E"),6); [box(c,x,y,150,h,hx("28487A"),6) for x in(566,764) for y,h in((710,330),(1090,370))]; el(c,560,1120,15,15,hx("F6C667")); [pile(c,x,1540,14,1.1) for x in(120,280)]
        a=ez(u/(d*.6)); box(c,536,1532,408,14,(.62,.74,1)); [box(c,X,1530,70,17,hx("20182A"),4) for X in(610+120*(1-a),740+120*(1-a))]; fig(c,440,1690,1.10,ISA,(-60,-170),(108,-330),eyes='-' if u<d*.55 else 'L',brow=1.0,mouth='s',look=(.8,0),lean=.10,tilt=.12,t=t); teinte(c,(.72,.64,.80)); glow(c,150,900,800,(1,.70,.34),.55); glow(c,740,1540,300,(.6,.75,1),.4)
    def telp(c,u,d,t):
        cam(c,1.0+.06*ez(u/d),540,960); flou(c,t,hx("2A2450"),hx("7A5A86")); rr(c,170,300,740,1290,80); src(c,hx("1A1A2E")); c.fill(); rr(c,196,326,688,1238,60); src(c,hx("F2F0F8")); c.fill(); box(c,196,326,688,140,hx("8E6BB0"),60); box(c,196,400,688,66,hx("8E6BB0")); el(c,290,396,40,40,hx("F0C3A4")); txt(c,"Tim",410,414,54,(1,1,1))
        for i,(s,q0) in enumerate((("Coucou",.05),("Je pense à toi",.45),("Pas besoin",.85),("de répondre",.85),("Je suis là",1.45))):
            q=ez((u-q0)/.2); y=560+i*150-(26 if i==3 else 0)
            if q<=0: continue
            c.select_font_face("Poppins",0,1); c.set_font_size(50); w=c.text_extents(s)[4]+80; rr(c,850-w*q,y-60,w*q,104,46); src(c,hx("6A7AE0")); c.fill(); q>.9 and txt(c,s,850-w/2,y+10,50,(1,1,1))
        glow(c,540,900,900,(.7,.7,1),.12)
    def lit2(c,u,d,t):
        cam(c,1.02+.12*ez(u/d),540,1120); gv(c,-300,1480,[(0,hx("1E1A3E")),(1,hx("4A3A66"))]); gv(c,1480,2300,[(0,hx("3A2E4A")),(1,hx("1C1630"))]); fen(c,120,560,230,300,0); neige_=None; box(c,150,1480,780,40,hx("3A2A3A"),10); box(c,120,1180,50,430,hx("5E3A4A"),14); fig(c,520,1690,1.22,{**GARS,'haut':hx("5A6A9A"),'chev':hx("3A2A26")},(-10,-262),(60,-262),assis=1,eyes='L' if u<d*.55 else '^',brow=1.1,mouth='m' if u<d*.55 else 's',look=(0,.7),t=t); sh(c,[(180,1530),(330,1440),(540,1424),(760,1440),(960,1540),(980,1760),(160,1760)],hx("6A5A92")); box(c,508,1352,74,118,hx("20233C"),12); box(c,516,1360,58,102,hx("CFE0FF"),6); teinte(c,(.78,.76,.96)); glow(c,545,1380,520,(.75,.82,1),.65)
        [(c.save(),c.translate(545+130*sin(i*2+t),1300-520*((t*.32+i/4)%1)),c.scale(.34,.34),sh(c,[(0,70),(-90,-10),(-70,-70),(-22,-66),(0,-34),(22,-66),(70,-70),(90,-10)],hx("F0708A"),1-((t*.32+i/4)%1)),c.restore()) for i in range(4)] if u>d*.45 else None
    def sour(c,u,d,t): gp(ISA,'^',.4,'p',(-.2,0),1,("4A3038","C98A5A"),0)(c,u,d,t)
    def dim(c,u,d,t):
        cam(c,1.0+.12*ez(u/d),540,1040); flou(c,t,hx("4A3038"),hx("C98A5A")); sacp(c,540,1360,4.0,"dimanche",1); [(ln(c,[(540+s*640,1760),(540+s*330,1130)],150,ISA['haut']),el(c,540+s*252,1060,80,74,ISA['peau'])) for s in(-1,1)]; glow(c,540,900,700,(1,.74,.36),.22)
    def blanc(c,u,d,t): k=ez(u/.6); gp({**G,'peau':mix(PEAU,hx("E6EAF6"),.75*k)},'O',1.4,'o' if u<d*.6 else 'm',(0,0),1)(c,u,d,t)
    def ombre(c,u,d,t):
        """au loin, sur la jetée, une silhouette avec une toque s'en va dans la brume"""
        c.save(); q=u/d if d<90 else .8; cam(c,1.0+.26*ez(q),540,1090); gv(c,-300,1200,[(0,hx("141A40")),(1,hx("7A86B4"))]); el(c,540,620,120,120,hx("FFF3D0")); glow(c,540,620,600,(.9,.9,1),.45); eau(c,t,1100,hx("5A6AA0"),hx("1A2148")); c.move_to(470,1130); c.line_to(610,1130); c.line_to(980,2300); c.line_to(100,2300); c.close_path(); src(c,hx("3A3450")); c.fill(); [ln(c,[(540-70-(y-1130)*.31,y),(540+70+(y-1130)*.31,y)],3+(y-1130)*.012,hx("241F38"),.8) for y in [1130+i*i*9 for i in range(1,12)]]
        S=hx("1C1830"); k=.92-.12*q; y=1440-70*q; P={a:(S if isinstance(b,tuple) else b) for a,b in GP.items()}; P['lun']=0; c.push_group(); fig(c,540,y,k,P,(-62,-150),(74,-165),eyes='-',mouth='m',t=t,pas=t*4); sacp(c,540+96*k,y-62*k,.7*k,None,1); g=c.pop_group(); c.save(); c.set_source_rgb(*S); c.mask(g); c.restore(); T_=hx('93A0C8'); [el(c,540+a*k,y-b*k,r*k,r*.86*k,T_) for a,b,r in((-54,590,50),(0,610,60),(54,590,50))]; box(c,540-76*k,y-572*k,152*k,58*k,T_,10*k); box(c,540-78*k,y-532*k,156*k,20*k,hx('6A76A2'),6*k)
        for i in range(8): X=(i*230+t*30*(1+.3*(i%3)))%1700-300; el(c,X,1130+30*(i%4),260,40,(.80,.84,.96),.13)
        neige(c,t,60,90,(4,8),.7); c.restore()
    AMB[:]=[('vent',0,T(2),.6),('mer',T(2),T(3),1.6),('vent',T(3),T(5),.9),('vent',mt(4,"vent")-.5,mt(4,"porte")-.2,2),('mer',mt(4,"pluie")-.4,mt(4,"vent")-.4,2.2),('vent',T(5),T(6),.6),('feu',T(7),T(11),.6),('mer',T(11),DUR,1.2)]; FX.extend([(T(1)+.1,'clac'),(mt(2,"frapper")-.1,'toc'),(mt(3,"posé"),'page'),(mt(6,"tourner")-.2,'clac'),(T(7)-.35,'porte'),(mt(7,"pliés"),'page'),(mt(9,"petit"),'clo'),(mt(10,"dimanche"),'myst')]); MUS.update(style='tendre',creux=[(mt(3,"rien")-.3,mt(3,"alors"),.04),(T(6)-.3,T(7)+.1,.02)]); creux(mt(10,"dimanche")-.2)
    return [(0,sais),(T(2)-.1,vieu),(mt(2,"soir")-.5,barq),(mt(2,"frapper")-.3,frappe),(T(3)-.1,rien),(mt(3,"alors")-.1,pose),(T(4)-.1,tous),(mt(4,"porte")-.25,ferm),(T(5)-.1,mois),(mt(5,"dérange")-.35,der),(T(6)-.1,clef),(T(7)-.1,ouv),(mt(7,"sacs")-.4,sacs_),(mt(7,"rangés")-.05,sacd),(T(8)-.1,dit),(mt(8,"mais")-.1,ecou),(T(9)-.1,telp),(mt(9,"garde")-.25,lit2),(T(10)-.1,sour),(mt(10,"encore")-.4,dim),(T(11)-.1,blanc),(mt(11,"grand")-.3,sus(1,1.04,ombre,.10)),(T(12)-.1,suite(ombre))]
