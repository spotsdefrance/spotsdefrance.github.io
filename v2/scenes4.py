# épisodes 49 à 51 (mêmes outils que scenes2.py et scenes3.py) : Nora, l'homme à la capuche, la photo de demain
NORA=dict(haut=hx("2E6E73"),bas=hx("2E6E73"),peau=hx("EDB792"),chev=hx("8A3F2E"),chau=hx("3A2A26"),chignon=1,robe=1,manteau=1,ech=hx("E3AE3E"))
NORAJ=dict(haut=hx("D98A5A"),bas=hx("4A5A86"),peau=hx("EDB792"),chev=hx("8A3F2E"),chau=hx("3A2A26"),long=1,coupe=1)
VGUS={**GUSV,'chev':hx("F1EFEC"),'haut':hx("5B4A7E"),'sockh':52}
SW=hx("5F7486")
CAPU=dict(haut=SW,bas=hx("38405C"),peau=hx("D9A07A"),chev=mix(SW,(0,0,0),.12),chau=hx("2A2226"),coupe=1,long=1)
MONS={**GP,'toque':0,'tab':None,'coupe':1}
LUC={**CAPU,'chev':hx("3A2620"),'long':0}
def violon(c,k=1):
    """violon couché, manche vers la droite, centré sur la caisse"""
    c.save(); c.scale(k,k); b=hx("B4622E"); ln(c,[(60,0),(230,0)],16,hx("3A2418")); el(c,238,0,18,14,hx("3A2418")); el(c,-46,0,62,58,b); el(c,44,0,48,46,b); el(c,0,0,46,34,b); el(c,-46,-8,44,36,hx("CC7A40"),.6); [cu(c,[(X,-26*s),(X+10,-20*s),(X+4,-12*s)],4,hx("3A2418")) for s in(-1,1) for X in(-8,)]; [ln(c,[(-80,y),(230,y*.5)],2,(1,.95,.85),.8) for y in(-7,0,7)]; box(c,-100,-10,34,20,hx("3A2418"),6); c.restore()
def etui(c,k=1): c.save(); c.scale(k,k); sh(c,[(-150,0),(-130,-56),(-60,-62),(0,-40),(120,-34),(170,0),(120,34),(0,40),(-60,62),(-130,56)],hx("3A2A3E")); cu(c,[(-20,-44),(10,-78),(50,-40)],10,hx("5E4A5E")); [box(c,x,-8,18,16,hx("E3AE3E"),4) for x in(-90,60)]; c.restore()
def marcheur(c,t,off):
    """campagne enneigée la nuit, qui défile"""
    champs(c,off/90,90); gv(c,1470,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); [lampad(c,(i*560-off)%1680-300,1500) for i in range(3)]
def salle(c,t,vide=1):
    """salle de concert : orchestre et chaise vide sous un projecteur"""
    gv(c,-300,2300,[(0,hx("3A1420")),(1,hx("7A2A34"))]); [box(c,x,-300,70,1500,hx("8E3040"),30,.55) for x in range(-100,1200,120)]; box(c,-300,1200,1700,1200,hx("8A5A3E")); box(c,-300,1200,1700,22,hx("B98456"))
    for x,k,p,s in((150,.86,GARS,1),(935,.86,FEMME,-1),(330,.80,SOEUR,1),(760,.80,MONS,-1)):
        a=.10*sin(t*6+x*.0); fig(c,x,1360 if k>.82 else 1290,k,{**p,'haut':hx("20233C"),'bas':hx("20233C"),'sock':0},(-70,-300),(80+30*sin(t*6),-255),assis=1,eyes='-',mouth='s',brow=.3,t=t+x)
        c.save(); c.translate(x-10,(1360 if k>.82 else 1290)-300*k); c.rotate(2.75); violon(c,.66); c.restore(); ln(c,[(x-90,1360-250*k-40),(x+120+30*sin(t*6),1360-300*k-40)],6,hx("F4ECDC"))
    c.move_to(470,-300); c.line_to(610,-300); c.line_to(760,1640); c.line_to(320,1640); c.close_path(); src(c,(1,.93,.72),.20); c.fill(); el(c,540,1640,225,46,(1,.93,.72),.35)
    box(c,445,1290,190,190,hx("5E2A2E"),18); box(c,432,1470,216,36,hx("9A4A4A"),10); [box(c,x,1500,18,140,hx("3A2024"),4) for x in(446,616)]
def lit_(c,x,y,t,main=0):
    """la mère de Nora dans son lit (x,y : pied du lit à gauche)"""
    box(c,x-20,y-330,40,340,hx("5E3A2A"),14); box(c,x+470,y-190,30,200,hx("5E3A2A"),12); box(c,x,y-150,480,130,hx("E9E2EE"),20); rr(c,x+14,y-262,190,130,46); src(c,(1,1,1)); c.fill()
    c.save(); c.rectangle(x-60,y-600,600,560); c.clip(); c.translate(x+118,y-118); c.rotate(-.16); fig(c,0,250,.80,dict(haut=hx("C9B8D8"),bas=hx("C9B8D8"),peau=hx("EBC3A8"),chev=hx("B9A79E"),chau=OR,coupe=1,long=1),(-40,-200),(40,-200),eyes='s',brow=1,mouth='s',look=(.5,0),t=t); c.restore()
    sh(c,[(x+30,y-110),(x+160,y-140),(x+330,y-150),(x+490,y-120),(x+500,y+10),(x+20,y+10)],hx("7A9AB8")); [cu(c,[(x+90+i*110,y-120),(x+120+i*110,y-60),(x+100+i*110,y)],7,hx("6486A6"),.8) for i in range(4)]
def appart(c,t,crie=0):
    """chez Nora, vingt ans plus tôt : salon à gauche, porte ouverte sur la chambre à droite"""
    gv(c,-300,1480,[(0,hx("5A4A78")),(1,hx("B07A6E"))]); gv(c,1480,2300,[(0,hx("8A5A44")),(1,hx("4A2F2E"))]); fen(c,90,640,190,260,.15); box(c,-300,1452,1700,30,hx("6E4A44"))
    box(c,640,700,400,790,hx("4A2F2A"),10); c.save(); c.rectangle(664,724,352,766); c.clip(); gv(c,700,1490,[(0,hx("F0B46A")),(1,hx("C97A54"))]); el(c,930,900,36,46,hx("FFF0C0")); ln(c,[(930,940),(930,1486)],10,hx("5E3A2A")); c.save(); c.translate(676,1470); c.scale(.72,.72); lit_(c,0,0,t); c.restore(); c.restore()
    box(c,60,1330,330,26,hx("7E5434"),8); [box(c,x,1350,22,150,hx("5E3D28"),5) for x in(80,350)]; c.save(); c.translate(200,1290); c.rotate(-.06); violon(c,.85); c.restore()
def combine(c): c.save(); c.rotate(1.2); box(c,-54,-16,108,32,hx("20233C"),14); [box(c,x,-22,32,44,hx("20233C"),12) for x in(-60,28)]; c.restore()
def cadre(c,u=0):
    """fenêtre du train par-dessus une image"""
    b=hx("6A4060"); g=hx("B98A4E")
    for a_ in((-300,-300,1700,560),(-300,1330,1700,1300),(-300,-300,390,2600),(990,-300,500,2600)): box(c,*a_,b)
    rr(c,76,246,928,1098,60); c.set_line_width(34); src(c,g); c.stroke(); ln(c,[(180,1250),(420,300)],26,(1,1,1),.07); ln(c,[(260,1290),(520,300)],14,(1,1,1),.07)
def s49():
    sac=lambda c,x,y,k=1:(c.save(),c.translate(x,y),c.rotate(-1.15),etui(c,k),c.restore())
    def a(c,u,d,t): cam(c,1.42-.22*ez(u/d),560,1230); marcheur(c,t,u*420); sac(c,470,1300,1.05); fig(c,540,1660,1.12,NORA,(-90,-230+30*sin(t*9)),(95,-230-30*sin(t*9)),eyes='O',brow=1.2,mouth='o',look=(.8,0),lean=.12,t=t,pas=t*11); neige(c,t,140,420,(4,11)); teinte(c,(.62,.64,.94)); glow(c,560,1050,700,(1,.74,.4),.55)
    def min_(c,u,d,t):
        cam(c,1+.14*ez(u/d),540,900); gv(c,-300,2300,[(0,hx("0C1130")),(1,hx("3A2F6E"))]); neige(c,t,60,110,(3,8),.7); el(c,540,900,420,420,hx("C99A3A")); el(c,540,900,384,384,hx("FBF3E0")); k=ez((u-.55)/(max(.5,d-.9)))
        A=-pi/2+.42; c.move_to(540,900); c.arc(540,900,372,A,A+pi/30*2.2); c.close_path(); src(c,hx("D2553F"),1-k); c.fill()
        [ln(c,[(540+(346 if i%5 else 318)*cos(i*pi/30),900+(346 if i%5 else 318)*sin(i*pi/30)),(540+372*cos(i*pi/30),900+372*sin(i*pi/30))],5 if i%5 else 11,hx("3A2A3A")) for i in range(60)]
        ln(c,[(540,900),(540+200*cos(-2.4),900+200*sin(-2.4))],24,hx("3A2A3A")); ln(c,[(540,900),(540+300*cos(A+.11),900+300*sin(A+.11))],14,hx("3A2A3A")); el(c,540,900,22,22,hx("3A2A3A"))
        r=230+60*sin(u*16)*(1-k*.6); X,Y=540+r*cos(A+.11),900+r*sin(A+.11); c.save(); c.translate(X,Y); c.rotate(.5); box(c,-62,-34,124,68,hx("F08BA0"),14); box(c,-62,-34,44,68,hx("4F86B8"),14); c.restore(); teinte(c,(.92,.88,.98)); glow(c,540,900,620,(1,.8,.5),.22)
    def ren(c,u,d,t): cam(c,1.05+.12*ez(u/d),560,1180); ancien(c,t,.2); fig(c,300,1660,1.10,{**GUSV,'sockh':52},(-90,-170),(70,-240),eyes='O',brow=.8,mouth='m',look=(.8,0),t=t,obj=(1,lambda c:(c.translate(0,50),montre(c,.32,t)))); sac(c,860,1290,.95); fig(c,780,1660,1.06,NORA,(-100,-240),(90,-190),eyes='o',brow=.9,mouth='p',look=(-.8,0),t=t); neige(c,t,100,140); teinte(c,(.70,.70,.94)); glow(c,540,1000,860,(1,.72,.36),.5)
    def mon(c,u,d,t):
        cam(c,1.0+.14*ez(u/d),540,1000); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); c.save(); c.translate(540,900); montre(c,2.3,t); c.restore(); [(ln(c,[(540+s*620,1720),(540+s*300,1240)],170,mix(GUSV['haut'],(0,0,0),.1)),el(c,540+s*262,1180,100,92,PEAU),ln(c,[(540+s*250,1160),(540+s*190,1090)],62,PEAU)) for s in(-1,1)]; teinte(c,(.90,.84,.94)); glow(c,540,880,620,(1,.76,.4),.35)
    def orch(c,u,d,t): cam(c,1.0+.20*ez(u/d),540,1350); salle(c,t); teinte(c,(.86,.74,.80)); glow(c,540,1350,560,(1,.8,.45),.45); poudre(c,t,40,.8)
    def vol(c,u,d,t):
        cam(c,1.06-.06*ez(u/d),540,960); gv(c,-300,2300,[(0,hx("0C1130")),(.6,hx("3A2F6E")),(1,hx("7A4A7E"))]); [el(c,(rn(i,1)*1300+t*90*rn(i,3))%1300-100,rn(i,2)*2000-50,2+3*rn(i,3),2+3*rn(i,3),(1,1,1),.4+.5*rn(i,4)) for i in range(120)]
        for i in range(6): q=(t*.16+i/6)%1; horloge(c,-200+1500*q,330+rn(i,6)*1300,52+46*rn(i,7),12-(t*1.6+i)%12)
        c.save(); c.translate(540,1010+16*sin(t*2)); c.rotate(.08); train(c,700,0,1,.74); c.restore(); glow(c,540,960,760,(1,.72,.35),.5)
    def jeune(c,t,eyes='o',mouth='m',look=(.3,0),x=470,brow=.9): fig(c,x,1660,1.06,NORAJ,(-80,-190),(74,-395),eyes=eyes,brow=brow,mouth=mouth,look=look,t=t,obj=(1,combine))
    def vit(c,u,d,t):
        q=ez(u/.5); cam(c,1.0+.10*ez(u/d),540,860); c.save(); c.translate(60,-190); appart(c,t); jeune(c,t,'o','p' if u<d*.7 else 'm'); teinte(c,(.94,.82,.86)); glow(c,840,1000,560,(1,.70,.34),.45); c.restore(); cadre(c); box(c,-300,1330,1700,1300,hx("4A3048")); fig(c,190,2150,1.4,NORA,(-60,-190),(150,-470),eyes='O',brow=1,mouth='o',look=(.7,-.5),t=t) if u>.5 else None
        txt(c,"20 ans plus tôt",540,200,66,hx("FFE3A0"),a=q)
    def crie(c,u,d,t): gp(NORA,'O',1.2,'p',(.5,-.1),1,("4A3048","8A5A78"),0,hr=(150,-330),sc=2.5,y=2230)(c,u,d,t)
    def cha(c,u,d,t): k=ez(u/(d*.85)); cam(c,1.0+.85*k,540+300*k,960+210*k); appart(c,t); jeune(c,t,'L','m',(.9,.1)) if k<.95 else None; teinte(c,(.86,.76,.84)); glow(c,840,1120,620,(1,.68,.32),.5)
    def chev(c,u,d,t):
        cam(c,1.16-.12*ez(u/d),540,1230); gv(c,-300,1480,[(0,hx("9A6A58")),(1,hx("D99A64"))]); gv(c,1480,2300,[(0,hx("8A5A44")),(1,hx("4A2F2E"))]); fen(c,700,640,200,270,.0); box(c,60,1190,170,300,hx("7E5434"),10); el(c,145,1100,52,66,hx("FFF0C0")); box(c,136,1150,18,46,hx("5E3A2A")); lit_(c,300,1560,t); fig(c,880,1660,1.02,NORAJ,(-150,-215),(-90,-200),eyes='s',brow=1.1,mouth='s',look=(-.8,.3),lean=-.06,t=t); ln(c,[(560,1400),(700,1430)],34,hx("EBC3A8")); el(c,712,1434,30,26,hx("EBC3A8")); el(c,726,1424,28,24,NORAJ['peau']); teinte(c,(.90,.76,.80)); glow(c,145,1100,820,(1,.66,.3),.55); poudre(c,t,30,.7)
    def bai(c,u,d,t):
        k=ez(u/.9); gp(NORA,'L',1.4-.5*k,'t' if t<mt(8,"j'avais")-.1 else 'p',(.4*(1-k),.3),1,("4A3048","8A5A78"),0,hr=(150-90*k,-330+170*k),sc=2.5,y=2230)(c,u,d,t); [el(c,540+s*96,1010+((t*110+s*50)%170),12,18,hx("BFE3FF"),.9) for s in(-1,1)]
    def lec(c,u,d,t):
        cam(c,1.10-.08*ez(u/d),540,1150); k=ez((t-mt(9,"mais")+.2)/.7)
        for i in(0,1):
            c.save(); c.rectangle(-300 if i==0 else 552,-300,828,2600); c.clip()
            if i==0: gv(c,-300,2300,[(0,hx("8A5A6E")),(1,hx("D9925E"))]); fig(c,300,1700,1.30,NORAJ,(-80,-190),(150,-190-70*k),eyes='L' if k<.5 else 'o',brow=1.2-.8*k,mouth='m' if k<.5 else 's',look=(.8,0),t=t); glow(c,120,900,700,(1,.7,.35),.4)
            else: gv(c,-300,2300,[(0,hx("241C40")),(1,hx("5A4270"))]); neige(c,t,40,120,x0=540); fig(c,790,1700,1.30,NORA,(-150,-190-70*k),(80,-190),eyes='L' if k<.5 else '^',brow=1.2-.8*k,mouth='m' if k<.5 else 's',look=(-.8,0),t=t+1); glow(c,960,900,700,(.6,.65,1),.3)
            c.restore()
        box(c,528,-300,24,2600,hx("B98A4E")); glow(c,540,1360,420,(1,.8,.45),.75*k)
    def joue(c,u,d,t):
        cam(c,1.05+.12*ez(u/d),540,1180); wagon2(c,t,1,(1,3),0); [ (banc(c,x,1560,380),fig(c,x,1580,.98,p,(-40,-225),(40,-225),assis=1,eyes='^',brow=.3,mouth='s',look=(l,0),tilt=.06*sin(t*2+x),t=t+x)) for x,p,l in((190,{**GUSV,'sockh':52},.6),(900,GARS,-.6))]
        a_=sin(t*4.2); fig(c,545,1730,1.18,{**NORA,'manteau':0,'ech':None},(-150,-345),(96+34*a_,-318+10*a_),tilt=-.16,eyes='-',brow=.4,mouth='s',t=t); c.save(); c.translate(462,1330); c.rotate(pi+.20); violon(c,.92); c.restore(); el(c,545-150*1.18+4,1730-345*1.18+16,26,24,NORA['peau']); ln(c,[(545+(96+34*a_)*1.18,1730-(318-10*a_)*1.18),(330+44*a_,1300)],8,hx("F4ECDC"))
        for i in range(6): q=(t*.32+i/6)%1; txt(c,"♪♫"[i%2],540+(260 if i%2 else -260)*q+40*sin(t*2+i),1200-640*q,90,hx("FFE3A0"),font="DejaVu Sans",a=sin(pi*q)*.9)
        teinte(c,(.98,.86,.86)); glow(c,540,900,900,(1,.72,.38),.45)
    def desc(c,u,d,t): cam(c,1.22-.12*ez(u/d),540,1230); ancien(c,t,.4); fig(c,320,1660,1.10,{**GUSV,'sockh':52},(-90,-170),(90,-170),eyes='o',brow=.5,mouth='s',look=(.8,0),t=t); fig(c,760,1660,1.06,NORA,(-90,-200),(90,-190),eyes='^' if u<1.2 else 'o',brow=.4,mouth='p',look=(-.8,0),t=t); neige(c,t,90,130); teinte(c,(.74,.72,.94)); glow(c,540,1000,860,(1,.72,.36),.5)
    def monsieur(c,u,d,t):
        k=ez((t-mt(11,"chaussette")+.5)/.7); cam(c,1.05+.85*k,540+20*k,1180+260*k); rue(c,t,0); lampad(c,770,1520); c.push_group(); fig(c,560,1650,1.10,{**VGUS,'sock':0},(-54,-190),(100,-190),t=t); g_=c.pop_group(); c.set_source_rgb(*hx("10142E")); c.mask(g_); ln(c,[(560+42*1.1,1650-74*1.1),(560+42*1.1,1650-24)],44,OR); ln(c,[(560+16*1.1,1650-74*1.1),(560+68*1.1,1650-74*1.1)],17,mix(OR,(0,0,0),.18)); ln(c,[(664,1440),(690,1640)],10,hx("10142E")); neige(c,t,100,140); teinte(c,(.62,.64,.92)); glow(c,770,870,600,(1,.72,.34),.5); glow(c,606,1600,210,(1,.55,.2),.25+.6*k)
    def trois(c,u,d,t):
        gp(GUSV,'O',1.1,'m' if t<mt(12,"trois") else 'o',(0,-.5),1,sc=2.3,y=2300)(c,u,d,t)
        for i in range(3):
            q=ez((t-mt(12,"trois")+.25-i*.22)/.3)
            if q>0: c.save(); c.translate(540+(i-1)*300,600+10*sin(t*2+i)); c.scale(q,q); el(c,0,0,128,128,hx("20233C")); el(c,0,0,112,112,hx("FFD27A")); rr(c,-62,-70,124,120,28); src(c,hx("A83E3A")); c.fill(); box(c,-44,-52,88,44,hx("20284C"),8); el(c,-32,22,12,12,hx("FFF3D0")); el(c,32,22,12,12,hx("FFF3D0")); ln(c,[(-50,72),(50,72)],9,hx("3A2A3A")); c.restore()
    def loin(c,u,d,t):
        cam(c,1.02+.08*ez(min(u,4)/4),560,1150); ancien(c,t,.5); c.push_group(); fig(c,800,1560,.72,{**VGUS,'sock':0},(-54,-190),(54,-190),t=t); g_=c.pop_group(); c.set_source_rgb(*hx("10142E")); c.mask(g_); ln(c,[(830,1507),(830,1543)],30,OR); neige(c,t,110,130); fig(c,300,2130,1.9,GUSV,(-54,-190),(54,-190),eyes='O',brow=1,mouth='o',look=(-.2,-.2),t=t); teinte(c,(.54,.56,.88)); glow(c,930,900,560,(1,.72,.34),.5); glow(c,830,1525,190,(1,.55,.2),.8)
    AMB[:]=[('vent',0,T(5),1),('train',T(5)-.2,mt(5,"fenêtre"),.8),('train',T(10),T(11),.6),('vent',T(11),DUR,1),('tic',mt(1,"seule")-.2,T(2),1.2)]; FX.extend([(.1,'myst'),(mt(4,"orchestre")-.3,'clo'),(mt(5,"fenêtre")-.3,'myst'),(mt(6,"chambre")-.5,'porte'),(mt(9,"mais"),'clo'),(mt(11,"chaussette")-.3,'myst')]); MUS.update(creux=[(T(7),T(8),.07)]); creux(T(12)-.1)
    return [(0,a),(mt(1,"effacer")-.15,min_),(T(2)-.1,ren),(mt(2,"c'est")-.2,gp(NORA,'o',1,'p',(-.3,0),1,sc=2.4,y=2200)),(T(3)-.1,mon),(mt(3,"depuis")-.2,gp(GUSV,'o',.5,'p',(.3,-.1),-1)),(T(4)-.1,orch),(mt(4,"s'en")-.4,gp(NORA,'s',1.5,'t',(-.2,.8),1,sc=2.4,y=2200)),(T(5)-.1,vol),(mt(5,"fenêtre")-.45,vit),(T(6)-.1,crie),(mt(6,"puis")-.15,cha),(T(7)-.1,chev),(T(8)-.1,bai),(T(9)-.1,lec),(T(10)-.1,gp(NORA,'^',.4,'s',(0,0),1,("4A3048","8A5A78"),0,sc=2.4,y=2200)),(mt(10,"train")-.45,joue),(T(11)-.1,desc),(mt(11,"vieux")-.1 if 0 else mt(11,"portait")-.35,monsieur),(T(12)-.1,gp(NORA,'o',.9,'p',(-.3,0),1,sc=2.4,y=2200)),(mt(12,"reste")-.6,sus(1,1.08,trois,.2)),(T(13)-.1,suite(lambda c,u,d,t:(c.translate(0,-330),loin(c,u,d,t))))]
# ---------- 50 : le stade
GENS=[GARS,FEMME,DAME,SOEUR,{**GARS,'haut':hx("6A9A5A"),'chev':hx("2A1B1A"),'peau':hx("A86B45")},{**FEMME,'haut':hx("D9A24A"),'peau':PEAU,'chev':hx("C98A4A")},{**MONS,'lun':0,'haut':hx("4E6A9A")}]
def projo(c,x,y,k=1): ln(c,[(x,y),(x,y+900)],14*k,hx("20233C")); box(c,x-90*k,y-50*k,180*k,90*k,hx("20233C"),10); [el(c,x-60*k+40*k*i,y-24*k+38*k*j,15*k,15*k,hx("FFF6D8")) for i in range(4) for j in range(2)]; glow(c,x,y,420*k,(.9,.95,1),.55)
def foule(c,y0,y1,t,dens=1,vide=0):
    gv(c,y0,y1,[(0,hx("1C2348")),(1,hx("3A4478"))]); n=int((y1-y0)/46)
    for r in range(n):
        Y=y0+30+r*46; box(c,-300,Y+16,1700,8,hx("20284C"))
        for i in range(26):
            X=i*56-160+(28 if r%2 else 0); s=rn(i*31+r,5)
            if s<dens and not vide: co=hx(("C9573F","4E8A72","D9A24A","8E6BB0","5F8FC0","E9E2D6")[int(rn(i*17+r,6)*6)]); h=4*sin(t*5+s*30); el(c,X,Y+4+h,22,18,mix(co,hx("1C2348"),.25)); el(c,X,Y-18+h,13,14,mix((hx("F2BE97"),hx("A86B45"),hx("D9A07A"))[int(s*9)%3],hx("1C2348"),.2))
            elif vide: box(c,X-18,Y-14,36,30,hx("4E5A92"),8)
def stade(c,t,vide=0):
    gv(c,-300,700,[(0,hx("0C1130")),(1,hx("27305F"))]); [projo(c,x,330) for x in(110,970)]; foule(c,640,1060,t,.9,vide); box(c,-300,1060,1700,60,hx("E9E2D6")); [box(c,x,1066,200,48,hx(co),6) for x,co in((-60,"D2553F"),(170,"24487A"),(400,"3F7F6A"),(630,"D9A24A"),(860,"8E6BB0"))]
    [box(c,-300,1120+i*120,1700,121,hx(("4E9A5A","458C52")[i%2])) for i in range(9)]
def but_(c): [ln(c,[(200,1240),(200,760),(880,760),(880,1240)],22,(1,1,1))]; [ln(c,[(x,770),(x,1236)],2.5,(1,1,1),.35) for x in range(230,880,34)]; [ln(c,[(204,y),(876,y)],2.5,(1,1,1),.35) for y in range(790,1236,34)]; ln(c,[(-300,1240),(1400,1240)],8,(1,1,1),.8)
def ballon(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); el(c,0,0,r,r,(.98,.98,.96)); c.arc(0,0,r,0,2*pi); c.clip(); P=lambda X,Y,q:[(X+q*cos(a*2*pi/5-pi/2),Y+q*sin(a*2*pi/5-pi/2)) for a in range(5)]
    for X,Y in [(0,0)]+[(r*.92*cos(a*2*pi/5+pi/10*3),r*.92*sin(a*2*pi/5+pi/10*3)) for a in range(5)]: p=P(X,Y,r*.36); c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.close_path(); src(c,hx("2A2A3E")); c.fill()
    [ln(c,[(r*.34*cos(a*2*pi/5-pi/2),r*.34*sin(a*2*pi/5-pi/2)),(r*.8*cos(a*2*pi/5-pi/2),r*.8*sin(a*2*pi/5-pi/2))],r*.05,hx("2A2A3E")) for a in range(5)]; el(c,r*.5,r*.5,r*.8,r*.8,(.1,.05,.2),.12); c.restore()
def gradins(c,t,vide=0,sauf=()):
    """tribune vue de face : 4 rangées de sièges, spectateurs assis"""
    gv(c,-300,760,[(0,hx("0C1130")),(1,hx("27305F"))]); [projo(c,x,200,.8) for x in(150,930)]
    for r in range(4):
        y=720+r*250; k=.62+.10*r; box(c,-300,y,1700,260,mix(hx("2A3260"),hx("4A5490"),r/3)); box(c,-300,y,1700,14,hx("6A74AE")); n=5
        for i in range(n):
            X=540+(i-2)*(236+16*r)+(60 if r%2 else 0); box(c,X-70*k*1.4,y-120*k,140*k*1.4,190*k,hx("D2553F") if (i+r)%2 else hx("C04A38"),18); box(c,X-74*k*1.4,y+20*k,148*k*1.4,40*k,hx("9A3A2E"),10)
            if not vide and (r,i) not in sauf and rn(r*7+i,2)<.9: fig(c,X,y+96*k,k,GENS[(r*3+i*2)%7],(-60,-190),(60,-190),assis=1,eyes='o',brow=.3,mouth=('m','s','p')[(r+i)%3],look=((-1)**i*.5,0),t=t+i*1.7+r)
    gv(c,1722,2400,[(0,hx("39427E")),(1,hx("1C2348"))]); box(c,-300,1712,1700,24,hx("6A74AE"))
def photo_(c,f,k=1,date=0):
    """tirage photo carré centré ; f dessine la scène dans un repère 700x740 centré"""
    c.save(); c.scale(k,k); rr(c,-388,-438,800,960,10); src(c,(0,0,0),.3); c.fill(); box(c,-400,-460,800,960,hx("F7F1E4"),10); c.save(); c.rectangle(-350,-410,700,740); c.clip(); f(c); c.restore(); c.restore()
def ferm_b(c,t=3.0):
    """la boulangerie abandonnée, dans le repère d'une photo"""
    c.save(); c.scale(.80,.80); c.translate(-550,-1080); rue(c,t,0,.55); 
    for x,y,w,r in((750,1150,300,.10),(750,1270,300,-.13),(750,1390,300,.06),(420,1160,440,-.07),(420,1300,440,.08)): c.save(); c.translate(x,y); c.rotate(r); box(c,-w/2,-26,w,52,hx("8A7460"),5); [el(c,s*(w/2-20),0,6,6,hx("2A2438")) for s in(-1,1)]; c.restore()
    [ln(c,[(560+q*30,900),(600+q*22,960),(580+q*36,996)],5,hx("0E2C2A")) for q in(-1,3)]; c.restore()
    c.save(); c.translate(-60,150); c.rotate(-.06); box(c,-262,-88,524,176,hx("20233C"),12); box(c,-250,-76,500,152,hx("F4ECDC"),8); txt(c,"FERMÉ",0,-8,72,hx("C9302A")); txt(c,"POUR TOUJOURS",0,50,46,hx("C9302A")); c.restore(); neige(c,3.0,46,100,(3,8),.9,3,-380,380,-420,340); teinte(c,(.86,.84,.92))
def table_(c): gv(c,-300,2300,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); [ln(c,[(-200,y),(1300,y+30)],7,hx("4A322A"),.6) for y in range(-100,2200,230)]
def s50():
    VI=("3E2A4E","8A5A78"); ST=("0C1130","3A4A86")
    def moit(c,u,d,t):
        k=ez((t-mt(1,"quarante")+.35)/.7); cam(c,1.12+.10*ez(u/d),540,1060); w=540+0*u
        for i,p in enumerate((GUSV,VGUS)):
            X=1500-960*k; c.save(); c.rectangle(-300 if i==0 else X,-300,(X+300) if i==0 else 2000,2700); c.clip(); flou(c,t,hx(("151C44","3A2440")[i]),hx(("4B5596","A8684A")[i])); fig(c,540,2160,2.4,p,(-60,-200),(60,-200),eyes='O' if i==0 else 'o',brow=.7,mouth='m' if i==0 else 's',look=(0,0),t=1.0); c.restore()
        if k>0: X=1500-960*k; ln(c,[(X,-300),(X,2300)],10,(1,.96,.88)); glow(c,X,1000,460,(1,.85,.55),.55)
        c.save(); c.translate(540,2160-215*2.4+40); c.rotate(-.03+.02*sin(t*2)); lettre(c,1.35); c.restore(); q=ez((t-mt(1,"quarante"))/.35); c.save(); c.translate(770,560); c.scale(q+.001,q+.001); box(c,-190,-76,380,140,hx("D2553F"),30); txt(c,"+ 40 ans",0,24,78,(1,1,1)); c.restore()
    def mess(c,u,d,t):
        cam(c,1.02+.08*u/d); table_(c); c.save(); c.translate(540,880); c.rotate(-.03); papier(c,860,860); ecrit(c,["Il ne te reste","que trois trains."],-170,82,k=(t-mt(2,"reste")+.4)/1.2,pas=112); ecrit(c,["Choisis bien."],110,82,hx("A83E3A"),(t-mt(2,"choisis")+.2)/.7); ecrit(c,["Gus"],270,82,k=1); c.restore(); teinte(c,(1,.90,.78)); glow(c,820,420,900,(1,.7,.35),.3)
    def arr(c,u,d,t): cam(c,1.0+.12*ez(u/d),540,1150); ancien(c,t,.1); k=ez(u/min(1.4,d)); train(c,200+900*k,1470,1,1); fig(c,300,1690,1.12,{**GUSV,'sockh':52},(-90,-170),(90,-170),eyes='o',brow=.5,mouth='m',look=(.9,0),t=t); neige(c,t,110,150+200*(1-k)); teinte(c,(.62,.64,.92)); glow(c,800,1300,700,(1,.7,.32),.55)
    def capw(c,u,d,t): cam(c,1.12+.30*ez(u/d),540,1200); wagon2(c,t,0,lab=0); banc(c,540,1590,460); fig(c,540,1620,1.16,CAPU,(-46,-214),(46,-214),assis=1,eyes='s',brow=1.6,mouth='t',look=(0,1),tilt=.05,t=t); teinte(c,(.60,.56,.78)); glow(c,540,700,700,(1,.75,.42),.35)
    def tir(c,u,d,t):
        s=mt(4,"raté")-T(4)-.25; cam(c,1.0+.06*ez(u/d),540,1080); stade(c,t); but_(c); q=cl((u-s)/.9); e=q*q*(3-2*q)
        fig(c,420+(90 if u>s else 90*ez(u/s)),1800,1.10,{**LUC,'haut':hx("E9E2D6"),'bas':hx("24487A")},(-130,-260),(130,-260),eyes='O',brow=.6,mouth='o' if u>s else 'm',look=(.2,-.8),t=t,pas=t*12 if u<s else 1.4,lean=-.06); X=600+60*e; Y=1760-1360*e; ballon(c,X,Y,58-24*e,t*9 if u>s else 0); neige(c,t,30,120,a=.5); teinte(c,(.80,.82,1)); [glow(c,x,330,560,(.85,.92,1),.4) for x in(110,970)]
    def aie(c,u,d,t):
        cam(c,1.05+.05*u/d,540,1100); gradins(c,t); teinte(c,(.55,.55,.80)); txt(c,"OOOH…",540,520,190,(1,1,1),a=ez(u/.2)*.95)
    def cache(c,u,d,t): cam(c,1.05+.14*ez(u/d),500,1200); rue(c,t,1); fig(c,860+18*sin(t*1.4),1660,1.04,CAPU,(-54,-200),(54,-200),eyes='s',brow=1.6,mouth='t',look=(-.9,.2),t=t); lampad(c,770,1530); [fig(c,x,1650,.94,p,(-60,-190),(60,-190),eyes='^',brow=.3,mouth='S',look=(l,0),t=t+x) for x,p,l in((300,FEMME,.5),(500,MONS,-.5))]; neige(c,t,90,140); teinte(c,(.66,.68,.94)); glow(c,430,1240,560,(1,.66,.28),.5)
    def assis(c,u,d,t,rire=0,z=1.05,s=0):
        cam(c,z+.10*ez(u/d),540,1330); gradins(c,t,0,((2,2),(2,3),(1,2),(3,2))); r=1.4; Y=1300
        fig(c,470,1470,1.06,{**GUSV,'sockh':52},(-80,-190),(80,-190),assis=1,eyes='^' if rire else 'o',brow=.4,mouth='S' if rire else 's',look=(.7,0),t=t); fig(c,740,1470-(8*abs(sin(t*9)) if rire else 0),1.04,LUC if rire else CAPU,(-60,-200) if not rire else (-70,-215),(60,-200) if not rire else (70,-215),assis=1,eyes='^' if rire else 'O',brow=.2 if rire else 1.4,mouth='S' if rire else 'm',look=(-.3,0),tilt=-.08*rire,t=t+1); teinte(c,(.90,.88,1)); glow(c,600,1150,640,(1,.8,.5),.35)
    def chrono(c,s,q): c.save(); c.translate(540,420); c.scale(q+.001,q+.001); box(c,-230,-100,460,180,hx("20233C"),40); txt(c,s,0,34,120,hx("FFE3A0")); c.restore()
    def cles(c,u,d,t):
        cam(c,1.02+.06*u/d); flou(c,t,hx("1C2348"),hx("5A5490")); p=GENS[6]; a_=sin(t*8); fig(c,540,2120,2.2,p,(-100,-190+30*a_),(100,-190-30*a_),eyes='O',brow=.8,mouth='t',look=(.6*sin(t*3),.7),t=t); txt(c,"?",830,900,170,hx("FFE3A0"),a=ez((u-.4)/.3)); chrono(c,"1 min",ez(u/.25)); glow(c,900,800,700,(1,.8,.5),.3)
    def bulle(c,x,y,f,k,s): c.save(); c.translate(x,y); c.scale(k+.001,k+.001); el(c,0,0,170,130,(1,1,1)); c.move_to(-30*s,110); c.line_to(-90*s,200); c.line_to(30*s,120); c.close_path(); src(c,(1,1,1)); c.fill(); f(c); c.restore()
    def cinq(c,u,d,t):
        cam(c,1.02+.05*u/d,540,1100); gradins(c,t,0,((3,1),(3,2),(3,3),(2,1),(2,2),(2,3))); fig(c,260,1720,1.34,GENS[1],(-60,-190),(90,-240),eyes='^',brow=.3,mouth='p',look=(.8,0),t=t); fig(c,810,1720,1.34,GENS[4],(-90,-240),(60,-190),eyes='^',brow=.3,mouth='S',look=(-.8,0),t=t+1); teinte(c,(.84,.82,.98)); glow(c,540,1200,800,(1,.8,.5),.3)
        bulle(c,320,860,lambda c:pain(c,0,46,1.7,2),ez((u-.5)/.3),1); bulle(c,770,800,lambda c:(c.move_to(-84,10),c.curve_to(-70,-90,70,-90,84,10),c.close_path(),src(c,hx("D2553F")),c.fill(),ln(c,[(0,6),(0,70)],9,hx("5E3A22")),cu(c,[(0,70),(14,86),(28,70)],9,hx("5E3A22"))),ez((u-1.0)/.3),-1); chrono(c,"5 min",ez(u/.25))
    def enl(c,u,d,t):
        k=mt(8,"éclaté")-T(8)-.1; r=u>k; o=u>.75; cam(c,1+.08*u/d); flou(c,t,hx("1C2348"),hx("5A5490")); fig(c,540,2160-(16*abs(sin(t*9)) if r else 0),2.3,LUC if o else CAPU,(-150,-400) if not o else (-60,-150),(150,-400) if not o else (60,-150),eyes='^' if r else 'o',brow=.3 if r else .9,mouth='S' if r else 'm',look=(0,0),tilt=.06*sin(t*7) if r else 0,t=t); glow(c,1000,800,850,(1,.76,.42),.45)
    def lec(c,u,d,t):
        k=ez((t-mt(9,"oubliée")+.3)/.7); cam(c,1.04+.06*ez(u/d),540,1150); stade(c,t,1); [fig(c,x+(80 if x>500 else -80)*u,1400,.62,GENS[i],(-60,-190),(60,-190),eyes='^',brow=.3,mouth='s',look=((.8 if x>500 else -.8),0),t=t,pas=t*7) for i,x in((0,130),(5,300),(4,800),(3,960))]
        r=230*(1-k)+58*k; X=470; fig(c,X+50*u*(1-k)*.4+90,1800,1.12,LUC,(-70,-330) if k<.5 else (-90,-170),(20,-345) if k<.5 else (90,-170),lean=.30*(1-k),eyes='s' if k<.5 else '^',brow=1.5*(1-k),mouth='t' if k<.5 else 'S',look=(.4,.4*(1-k)),t=t,pas=t*4 if k<.4 else None); BX=X+20*u*(1-k)-90*(1-k)+300*k; BY=1240*(1-k)+1770*k-120*sin(pi*k); ballon(c,BX,BY,r,.3+k*4)
        if k<.6: c.save(); c.translate(BX,BY); c.rotate(-.1); box(c,-130,-46,260,92,hx("D2553F"),20,1-k); txt(c,"15 ans",0,22,64,(1,1,1),a=1-k); c.restore()
        teinte(c,(.86,.86,1)); glow(c,560,1300,760,(1,.8,.5),.25+.25*k)
    def haut(c,u,d,t):
        k=ez(u/d); cam(c,1.0+.9*k,540+80*k,960-190*k); gradins(c,t,1); fig(c,640,790,.62,VGUS,(-54,-190),(54,-190),assis=1,eyes='o',brow=.3,mouth='s',look=(0,.2),t=t); teinte(c,(.46,.48,.78)); glow(c,640,620,360,(1,.80,.45),.75); neige(c,t,60,110,a=.7)
    def pied(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1000); gv(c,-300,2300,[(0,hx("141A40")),(1,hx("2A3260"))]); box(c,40,-200,1000,900,hx("9A3A2E"),60); box(c,-300,1230,1700,1200,hx("39427E")); box(c,-300,1230,1700,22,hx("6A74AE"))
        for s in(-1,1): X=540+s*170; ln(c,[(X,200),(X,760 if s>0 else 1100)],190,GUS['bas']); s>0 and (ln(c,[(X,830),(X,1090)],150,OR),box(c,X-92,770,184,72,mix(OR,(0,0,0),.18),26),[ln(c,[(X-60+30*i,784),(X-60+30*i,828)],7,mix(OR,(0,0,0),.38)) for i in range(5)]); el(c,X+22,1180,168,86,GUS['chau'])
        neige(c,t,40,110,a=.7); teinte(c,(.60,.60,.86)); glow(c,710,960,480,(1,.60,.24),.65)
    def pose(c,u,d,t):
        s=mt(11,"disparu")-T(11)-.15; g=ez((u-s)/.35); cam(c,1.02+.10*ez(u/d),540,1200); gv(c,-300,2300,[(0,hx("1C2348")),(1,hx("3A4478"))]); box(c,-300,1560,1700,900,hx("4A5490")); box(c,-300,1560,1700,18,hx("6A74AE")); [box(c,X-150,980,300,470,hx("C04A38"),40) or box(c,X-160,1390,320,90,hx("9A3A2E"),20) for X in(130,540,950)]
        if g<1: c.push_group(); fig(c,250,1720,1.5,VGUS,(-60,-190),(150,-226),eyes='^',brow=.4,mouth='s',look=(.6,.3),t=t); c.pop_group_to_source(); c.paint_with_alpha(1-g)
        c.save(); c.translate(560,1340); c.rotate(.08); photo_(c,ferm_b,.24); c.restore(); [el(c,250+rn(i,1)*300-150,1000+rn(i,2)*600-120*(u-s),9*rn(i,3)+3,9*rn(i,3)+3,(1,.9,.6),(1-cl((u-s)/1.2))*(u>s)) for i in range(40)]; teinte(c,(.66,.66,.92)); glow(c,560,1330,420,(1,.76,.4),.5)
    def ph(c,u,d,t): cam(c,1.0+.10*ez(u/d),540,880); table_(c); c.save(); c.translate(540,860); c.rotate(-.03); photo_(c,ferm_b,1.12); c.restore(); teinte(c,(.90,.80,.80)); glow(c,800,460,800,(1,.7,.35),.25)
    def dos(c,u,d,t):
        cam(c,1.0+.12*ez(u/d),540,880); table_(c); q=ez(u/.35); c.save(); c.translate(540,820); c.rotate(.03); c.scale(max(.02,q),1); box(c,-448,-515,896,1075,hx("E9DFC8"),12); ecrit(c,["12 janvier"],-90,150,hx("A83E3A"),(t-mt(12,"date")+.35)/.8); c.restore()
        c.save(); c.translate(790,1130); c.rotate(.12); box(c,-150,-150,300,300,(1,1,1),16); box(c,-150,-150,300,84,hx("D2553F"),16); txt(c,"aujourd'hui",0,-94,44,(1,1,1)); txt(c,"11",0,104,170,hx("20233C")); c.restore(); f_=.8+.2*sin(t*9)*sin(t*5.3); teinte(c,(.80,.70,.72)); glow(c,540,760,700,(1,.66,.3),.3*f_)
    AMB[:]=[('vent',T(2),T(4),.7),('train',T(3),mt(3,"cachait"),.8),('vent',T(5),T(6),.8),('vent',T(10),DUR,1),('tic',T(7),T(8),1.1)]; FX.extend([(mt(1,"quarante")-.3,'myst'),(T(2)-.1,'page'),(mt(4,"raté")-.25,'clac'),(mt(6,"stade")-.4,'clo'),(T(8)+.6,'page'),(mt(9,"oubliée"),'clo'),(T(10)-.1,'myst'),(mt(11,"photo")-.2,'page'),(mt(12,"dos")-.2,'page')]); MUS.update(style='tendre',creux=[(mt(4,"tir")+.2,T(6),.07)]); creux(T(10)-.1)
    return [(0,moit),(T(2)-.1,gp(GUSV,'O',.9,'o',(0,.7),1,obj=(1,lambda c:(c.translate(-50,0),lettre(c,.62))),hr=(70,-215))),(mt(2,"reste")-.6,mess),(T(3)-.1,arr),(mt(3,"cachait")-.2,capw),(T(4)-.1,tir),(mt(4,"stade")-.35,aie),(T(5)-.1,gp(CAPU,'L',1.6,'p',(.2,.5),1,VI,0)),(mt(5,"n'ose")-.4,cache),(T(6)-.1,lambda c,u,d,t:(cam(c,1.0+.10*ez(u/d),540,1100),stade(c,t),but_(c),train(c,-300+1500*ez(u/d),880,1,.62),teinte(c,(.74,.76,1)),glow(c,540,820,700,(1,.75,.4),.5))),(mt(6,"assis")-.5,assis),(T(7)-.1,cles),(mt(7,"cinq")-.75,cinq),(T(8)-.1,enl),(mt(8,"pendant")-.15,lambda c,u,d,t:assis(c,u,d,t,1,1.12)),(T(9)-.1,lec),(T(10)-.1,sus(1,1.04,haut,.1)),(mt(10,"seule")-.1,pied),(T(11)-.1,pose),(T(12)-.1,ph),(mt(12,"dos")-.35,sus(1,1.08,dos,.2)),(T(13)-.1,suite(ph))]
# ---------- 51 : la photo de demain
def crois(c,j,k=1):
    """croissants aux drôles de formes"""
    c.save(); c.scale(k,k); b=hx("D98E3F"); h=hx("F6CB83"); d=hx("A85F22")
    if j==0: P=[(r*cos(i*pi/5-pi/2),r*sin(i*pi/5-pi/2)) for i in range(10) for r in[78 if i%2==0 else 40]]; sh(c,P,b); [ln(c,[(0,0),(60*cos(i*2*pi/5-pi/2),60*sin(i*2*pi/5-pi/2))],6,d,.7) for i in range(5)]; el(c,-10,-14,16,10,h,.8)
    elif j==1: cu(c,[((10+7.5*a)*cos(a),(10+7.5*a)*sin(a)) for a in [i*.45 for i in range(18)]],26,b); cu(c,[((10+7.5*a)*cos(a)-3,(10+7.5*a)*sin(a)-5) for a in [i*.45 for i in range(18)]],6,h,.8)
    elif j==2: sh(c,[(0,74),(-80,-6),(-62,-62),(-20,-60),(0,-30),(20,-60),(62,-62),(80,-6)],b); cu(c,[(-50,-34),(-34,-46),(-18,-38)],8,h); [cu(c,[(x,-20),(x*.7,10),(x*.4,34)],5,d,.7) for x in(-44,0,44)]
    else: sh(c,[(-90,30),(-70,-10),(-20,-34),(30,-30),(60,-60),(96,-50),(84,-10),(96,26),(58,14),(10,40),(-50,46)],b); el(c,-54,2,7,7,hx("3A2016")); [cu(c,[(x,-24),(x+10,4),(x,32)],5,d,.7) for x in(-20,14)]
    c.restore()
def cle_(c,k=1): c.save(); c.scale(k,k); g=hx("E3AE3E"); c.arc(-70,0,46,0,2*pi); c.set_line_width(24); src(c,g); c.stroke(); ln(c,[(-24,0),(120,0)],22,g); ln(c,[(84,0),(84,40)],18,g); ln(c,[(114,0),(114,48)],18,g); c.restore()
FEU=("4A3038","A8684A")
def ouv_b(c,t=3.0,g=0):
    """la même photo, boulangerie ouverte et tout le quartier devant, une place vide au milieu"""
    c.save(); c.scale(.80,.80); c.translate(-550,-1150); rue(c,t,1,.8)
    if g>0: c.push_group(); fig(c,622,1640,1.0,GUS,(-70,-190),(70,-190),t=1.0); m_=c.pop_group(); c.push_group(); c.set_source_rgb(1,.97,.90); c.mask(m_); c.pop_group_to_source(); c.paint_with_alpha(.88*g)
    for i,(x,p,k) in enumerate(((175,GP2,.92),(320,DAME,.92),(430,FEMME,.98),(810,GARS,1.0),(950,SOEUR,.94))): fig(c,x,1640,k,p,(-70,-190),(70,-190) if i!=3 else (90,-430),eyes='^',brow=.3,mouth='S',look=(0,0),t=1.0+i)
    fig(c,330,1700,.70,LINA,(-70,-240),(90,-330),eyes='^',brow=.3,mouth='S',t=1.0,obj=(1,lambda c:crois(c,0,.55))); c.restore(); neige(c,3.0,24,100,(3,7),.9,3,-380,380,-420,340)
GP2={**GARS,'chev':hx("4A3A30"),'haut':hx("6A5A86"),'peau':hx("A86B45")}
def s51():
    def dev(c,u,d,t): 
        cam(c,1.16-.12*ez(u/d),540,900); table_(c); k=ez(.42+u/1.1); c.save(); c.translate(540,860); c.rotate(-.05+.02*sin(t)); photo_(c,lambda c:(ferm_b(c),box(c,-400,-460,800,900,hx("F3E9D6"),0,1-k)),1.10); c.rotate(.0); q=ez((t-mt(1,"demain")+.12)/.18); c.translate(0,-250); c.rotate(-.10); c.scale(1.8-.8*q,1.8-.8*q); rr(c,-240,-70,480,140,16); src(c,hx("C9302A"),q); c.set_line_width(12); c.stroke(); txt(c,"DEMAIN",0,38,104,hx("C9302A"),a=q); c.restore(); teinte(c,(.94,.86,.84)); glow(c,820,420,800,(1,.72,.38),.3)
    def det(c,u,d,t): k=ez(u/d); q=ez((t-mt(2,"pancarte")+.3)/.7); cam(c,1.0+.75*q+.12*k,540-20*q,860+140*q); table_(c); c.save(); c.translate(540,860); photo_(c,ferm_b,1.5); c.restore(); teinte(c,(.90,.86,.94)); glow(c,540,960,700,(1,.72,.4),.18)
    def part(c,u,d,t): q=u/d; cam(c,1.05,540,1150); ancien(c,t,.6); train(c,1250+1500*q*q,1470,1,1); fig(c,560-560*q*q,1690,1.14,{**GUSV,'sockh':52},(-100,-230+30*sin(t*10)),(100,-230-30*sin(t*10)),eyes='O',brow=.9,mouth='o',look=(-.8,0),lean=-.12,t=t,pas=t*12); neige(c,t,120,200); teinte(c,(.60,.62,.92)); glow(c,900,1250,700,(1,.72,.35),.5)
    def court(c,u,d,t): cam(c,1.12,540,1200); marcheur(c,t,u*620); fig(c,540,1680,1.20,{**GUSV,'sockh':52},(-100,-230+34*sin(t*11)),(100,-230-34*sin(t*11)),eyes='O',brow=1,mouth='o',look=(.8,0),lean=.14,t=t,pas=t*13); neige(c,t,150,480,(4,11)); teinte(c,(.58,.62,.94)); glow(c,540,1200,680,(1,.72,.38),.45)
    L2={**LINA,'farine':0,'ech':hx("6FBFB0")}
    def att(c,u,d,t): cam(c,1.05+.28*ez(u/d),600,1250); rue(c,t,0); lampad(c,960,1520); fig(c,640,1640,.82,L2,(-44+4*sin(t*24),-235),(44+4*sin(t*24),-235),eyes='L',brow=1.3,mouth='t',look=(-.6,0),t=t); neige(c,t,130,170); teinte(c,(.58,.62,.92)); glow(c,960,880,620,(1,.72,.34),.6)
    def ver(c,u,d,t): cam(c,1.0+.10*ez(u/d),540,960); gv(c,-300,2300,[(0,hx("143F3D")),(1,hx("0E2C2A"))]); box(c,120,-300,840,2600,hx("1F5A57")); box(c,190,260,700,800,hx("20284C"),16); ln(c,[(250,980),(560,300)],24,(1,1,1),.08); el(c,740,1230,120,140,hx("C99A3A")); el(c,740,1230,100,120,hx("E3AE3E")); el(c,740,1205,24,24,hx("2A1C1E")); box(c,728,1215,24,64,hx("2A1C1E"),6); z=8*sin(t*22)*(u%1.2<.5); ln(c,[(-40,2000),(300,1500)],150,LINA['haut']); el(c,370+z,1400,100,92,LINA['peau']); ln(c,[(400+z,1370),(520+z,1290)],52,LINA['peau']); txt(c,"FERMÉ",540,640,130,hx("8A94C0")); neige(c,t,50,140,(4,9),.8); teinte(c,(.70,.72,.94)); glow(c,740,1230,460,(1,.76,.4),.35)
    def donne(c,u,d,t):
        k=ez((t-mt(8,"clé")+.75)/.6); cam(c,1.0+.12*ez(u/d),540,1000); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); X=540-150*(1-k); ln(c,[(-160,700),(X-230,880)],190,GUSV['haut']); el(c,X-170,920,110,98,PEAU); c.save(); c.translate(X+30,960); c.rotate(.25); cle_(c,1.5); c.restore(); ln(c,[(X-160,940),(X-60,960)],58,PEAU); ln(c,[(1240,1560),(860,1190)],150,LINA['haut']); el(c,780,1110,96,84,LINA['peau']); [ln(c,[(760,1090+12*i),(650-10*i,1060+30*i)],40,LINA['peau']) for i in range(3)]; teinte(c,(.90,.84,.96)); glow(c,560,960,480,(1,.76,.36),.35+.35*k)
    G2={**GUS}
    def laisse(c,u,d,t):
        cam(c,1.02+.06*ez(u/d),540,1180); interieur(c,t,1); box(c,765,1470,170,30,hx("8E6440"),8); [box(c,x,1490,18,150,hx("6E4A30"),4) for x in(781,901)]; a_=sin(t*7); fig(c,850,1590,.98,G2,(-30+6*sin(t*20),-150),(30-6*sin(t*20),-150),assis=1,eyes='O',brow=1.1,mouth='t',look=(-.9,.1),t=t); fig(c,400,1520,.92,LINA,(-70+16*a_,-225),(70+16*a_,-225),eyes='^',brow=.2,mouth='S',look=(0,.5),t=t); comptoir(c,1330); [el(c,x,1330,w,14,(1,1,1),.9) for x,w in((200,120),(560,170))]; c.save(); c.translate(400,1300); crois(c,3,.9); c.restore(); poudre(c,t,60,.9,(1,1,1)); teinte(c,(.98,.86,.82)); glow(c,800,1150,760,(1,.55,.2),.4)
    def plat(c,u,d,t):
        cam(c,1.02+.08*u/d,540,900); table_(c); box(c,110,420,860,960,hx("4A5060"),40); box(c,136,446,808,908,hx("6A7288"),30)
        for i,(x,y,j) in enumerate(((330,650,0),(750,650,2),(330,1000,1),(750,1000,3),(330,1250,2),(750,1250,0))): q=ez((u-.08*i)/.25); c.save(); c.translate(x,y); c.rotate(.2*(-1)**i+.03*sin(t*2+i)); crois(c,j,(1.75 if i<4 else 1.1)*q+.001); c.restore()
        [cu(c,[(X+14*sin(t*3+X),470),(X-16,380),(X+16,290)],12,(1,1,1),.4) for X in(330,540,750)]; teinte(c,(1,.92,.82)); glow(c,540,850,800,(1,.72,.36),.35)
    def file(c,u,d,t):
        cam(c,1.0+.04*u/d,540+40*ez(u/d),1150); rue(c,t,1,1); fig(c,745,1640,.80,LINA,(-80,-250),(90,-300+16*sin(t*7)),eyes='^',brow=.2,mouth='S',t=t,obj=(0,lambda c:crois(c,2,.6))); [fig(c,x,1660+20*(i%2),.98,p,(-60,-190),(60,-190) if i%2 else (80,-250),eyes='^',brow=.3,mouth='s' if i%2 else 'S',look=(.8 if x<700 else -.8,0),t=t+i,obj=(1,lambda c:crois(c,0,.5)) if i==2 else None) for i,(x,p) in enumerate(((-20,GARS),(150,DAME),(330,GP2),(510,FEMME),(985,SOEUR)))]; neige(c,t,40,90,a=.7); teinte(c,(1,.96,.92)); glow(c,430,1240,500,(1,.72,.35),.3)
    def lec(c,u,d,t):
        k=ez((t-mt(10,"autrement")+.3)/.5); cam(c,1.20-.14*ez(u/d),540,1200); interieur(c,t,1); fig(c,740,1670,1.20,G2,(-130,-300-30*k),(80,-180),eyes='o' if k<.5 else '^',brow=.6,mouth='m' if k<.5 else 's',look=(-.8,.2),t=t,obj=(0,lambda c:pain(c,0,30,1.0,2))); fig(c,310,1690,.90,LINA,(-70,-190),(185,-300-20*k),eyes='^',brow=.2,mouth='S',look=(.8,-.4),t=t,obj=(1,lambda c:crois(c,0,.85))); teinte(c,(1,.88,.82)); glow(c,520,1300,620,(1,.66,.3),.3+.35*k); poudre(c,t,40,.8)
    def main_(c,u,d,t):
        k=ez((u-.55)/.8); cam(c,1.0+.06*u/d,540,900); flou(c,t,hx("4A3038"),hx("A8684A")); c.save(); c.translate(540,880); c.rotate(-.03); photo_(c,lambda c:(ferm_b(c),c.push_group(),ouv_b(c),c.pop_group_to_source(),c.paint_with_alpha(k)),1.05); c.restore(); [(ln(c,[(540+s*760,1900),(540+s*430,1330)],170,GUS['haut']),el(c,540+s*408,1250,92,84,PEAU),ln(c,[(540+s*400,1220),(540+s*330,1170)],54,PEAU)) for s in(-1,1)]; glow(c,540,860,700,(1,.85,.55),.9*sin(pi*k))
    def ph(c,u,d,t): cam(c,1.0+.10*ez(u/d),540,900); table_(c); c.save(); c.translate(540,860); photo_(c,ouv_b,1.42); c.restore(); teinte(c,(1,.94,.88))
    def cher(c,u,d,t):
        q=u/max(d,.1); a=cl(q*1.0); X=[-330,330,-140,60][min(3,int(a*4))]; Xn=[330,-140,60,60][min(3,int(a*4))]; f=ez((a*4%1)); xx=(X+(Xn-X)*f)*1.0 if a<1 else 60; c.save(); cam(c,1.55+.25*ez(q),540+xx,1080); table_(c); c.translate(540,860); photo_(c,lambda c:ouv_b(c,3.0,ez((q-.5)/.3)),1.42)
        teinte(c,(.92,.86,.88)); c.restore()
    def trou(c,u,d,t): c.save(); c.translate(0,-120); cher(c,99,100,t); c.restore()
    AMB[:]=[('vent',0,T(3),.7),('train',T(3),mt(3,"couru"),.8),('vent',mt(3,"couru"),mt(8,"assis"),1),('feu',mt(8,"assis"),T(9),.9),('feu',T(10),T(11),.7),('vent',T(12),DUR,.6)]; FX.extend([(.05,'page'),(mt(1,"demain")-.05,'clac'),(mt(2,"pancarte")-.2,'myst'),(mt(5,"pourquoi")-.2,'clac'),(T(7)+.3,'clo'),(mt(8,"clé")-.2,'clo'),(T(9)-.1,'porte'),(mt(10,"autrement"),'clo'),(T(11)+.5,'myst')]); MUS.update(style='tendre',creux=[(T(2),T(3),.05),(T(6),T(8),.06)]); creux(T(13)-.2)
    return [(0,dev),(T(2)-.1,det),(T(3)-.1,part),(mt(3,"couru")-.3,court),(T(4)-.1,att),(T(5)-.1,gp(L2,'L',1.2,'p',(.3,-.3),1,sc=2.5,y=2230)),(mt(5,"pourquoi")-.15,ver),(T(6)-.1,gp(GUSV,'o',-.3,'p',(-.3,.2),1)),(T(7)-.1,gp(L2,'^',.2,'p',(.2,-.2),1,sc=2.5,y=2230)),(mt(7,"comme")-.15,page(["Pain brûlé.","Encore raté."],rat='brule')),(T(8)-.1,gp(GUSV,'O',.9,'m',(.5*0,.4),1)),(mt(8,"donné")-.75,donne),(mt(8,"assis")-.35,laisse),(T(9)-.1,plat),(mt(9,"toute")-.3,file),(T(10)-.1,lec),(T(11)-.1,main_),(T(12)-.1,ph),(T(13)-.1,gp(GUS,'O',.9,'m',(0,.6),1,FEU,0)),(mt(13,"cherché")-.45,sus(1,1.05,cher,.2)),(T(14)-.1,suite(trou))]
