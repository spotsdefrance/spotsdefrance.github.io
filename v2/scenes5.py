# épisodes 52 à 54 (mêmes outils que scenes2 à 4) : la photo, la nuit avec le grand-père, les lampes sous la boulangerie
MARC=dict(haut=hx("4E9A6A"),bas=hx("5A4A6E"),peau=hx("F0C3A4"),chev=hx("B4532A"),chau=hx("3A2A26"),barbe=1,coupe=1)
def intj(c,t,feu=1,ho=None):
    """le fournil en plein jour"""
    interieur(c,t,feu,horl=ho); gv(c,582,1098,[(0,hx("9CC4EC")),(1,hx("FFF0D0"))],92,346); ln(c,[(265,582),(265,1098)],14,hx("4A2F2A")); ln(c,[(92,800),(438,800)],12,hx("4A2F2A"))
def appar(c,k=1,fl=0):
    """vieil appareil photo de face, centré"""
    c.save(); c.scale(k,k); box(c,-120,-70,240,150,hx("3A3448"),22); box(c,-120,-38,240,70,hx("8A5A3E")); box(c,-44,-104,88,44,hx("3A3448"),12); box(c,-30,-94,60,26,hx("FFF3D0") if fl else hx("BFD3E8"),6); el(c,0,6,62,62,hx("C9CCD8")); el(c,0,6,48,48,hx("1C1A2A")); el(c,0,6,28,28,hx("3A4C8A")); el(c,-14,-8,10,10,(1,1,1),.8); el(c,86,-52,13,13,hx("D2553F")); c.restore()
def eclair(c,u,s,d=.35):
    if u>s: src(c,(1,1,1),.95*(1-cl((u-s)/d))); c.paint()
def groupe_(c,t,gus=0,gp=0,jour=1,neig=1,rit=0):
    """tout le quartier devant la vitrine ; gus : Gus au milieu ; gp : le grand-père derrière la porte"""
    ded=(lambda c:(gv(c,1080,1390,[(0,hx("4A3A44")),(1,hx("7A4E3A"))]),fig(c,748,1640,1.0,GP,(-50,-200),(50,-200),eyes='o',brow=.2,mouth='s',look=(-.3,.2),t=1.0),teinte(c,(.80,.78,.92)))) if gp else None
    rue(c,t,.55 if gp else 1,jour,ded)
    for i,(x,p,k) in enumerate(((95,GP2,.92),(250,DAME,.92),(385,FEMME,.98),(915,GARS,1.0),(1040,SOEUR,.94))): fig(c,x,1640-(8*abs(sin(t*8+i)) if rit else 0),k,p,(-70,-190),(70,-190) if i!=3 else (90,-430),eyes='^',brow=.3,mouth='S',t=t+i)
    if gus: fig(c,545,1650,1.0,GUS,(-120,-250),(110,-240),eyes='^',brow=.4,mouth='S',t=t)
    fig(c,655,1700,.70,LINA,(-70,-240),(90,-330),eyes='^',brow=.3,mouth='S',t=t); neig and neige(c,t,34,100,(3,7),.9)
def surtable(c,f,z=1.3,y=860,rot=-.03): table_(c); c.save(); c.translate(540,y); c.rotate(rot); photo_(c,f,z); c.restore()
def ph2(c): c.save(); c.scale(.80,.80); c.translate(-560,-1160); groupe_(c,3.0,1,1); c.restore()
def cahier(c,k=1): c.save(); c.scale(k,k); c.rotate(-.12); box(c,-80,-56,160,112,hx("7A2E2E"),8); box(c,-70,-50,144,100,hx("F3E4C0"),4); box(c,-80,-56,150,112,hx("8E3B3B"),8); txt(c,"RECETTES",-6,8,28,hx("F6C667")); c.restore()
def vide_(c,q,t):
    """silhouette en pointillés de Gus, absent de la photo"""
    if q<=0: return
    c.save(); c.scale(.80,.80); c.translate(-550,-1150); c.translate(622,1640); X=[(-100,0),(-118,-250),(-84,-350),(-92,-440),(-104,-600),(0,-640),(104,-600),(92,-440),(84,-350),(118,-250),(100,0)]; sm(c,X); src(c,(1,.98,.92),.72*q); c.fill(); sm(c,X); c.set_dash([24,18],t*30); c.set_line_width(11); src(c,hx("C9302A"),q); c.stroke(); c.set_dash([]); txt(c,"?",0,-330,200,hx("C9302A"),a=q); c.restore()
def s52():
    def a(c,u,d,t):
        s=mt(1,"sauf",0)-.2; q=ez((t-s)/.4); cam(c,1.04+.10*ez(u/d)+.40*q,540+55*q,860+60*q); table_(c); c.save(); c.translate(540,860); c.rotate(-.03*(1-q)); photo_(c,lambda c:(ouv_b(c,3.0),vide_(c,q,t)),1.30); c.restore(); teinte(c,(1,.93,.88)); glow(c,820,420,800,(1,.74,.4),.25)
    def midi(c,u,d,t):
        k=ez((t-mt(2,"aujourd")+.35)/.9); cam(c,1.02+.06*u/d); surtable(c,ouv_b,.98,700); c.save(); c.translate(790,1080); q=ez(u/.4); c.scale(q+.001,q+.001); horloge(c,0,0,210,9.6+2.4*k); c.restore(); s=ez((t-mt(2,"midi")+.1)/.18); c.save(); c.translate(330,1190); c.rotate(-.09); c.scale(1.7-.7*s,1.7-.7*s); box(c,-250,-74,500,140,hx("C9302A"),16,s); txt(c,"AUJOURD'HUI",0,20,66,(1,1,1),a=s); c.restore(); teinte(c,(.96,.88,.86)); glow(c,790,1080,460,(1,.78,.4),.3)
    def disp(c,u,d,t):
        cam(c,1.04+.12*ez(u/d),540,1000); intj(c,t,1); teinte(c,(.86,.76,.80)); al=.52+.34*sin(t*5); c.push_group(); fig(c,540,1960,1.75,GUS,(-150,-330),(150,-330),eyes='O',brow=1.3,mouth='o',look=(.8*sin(u*3.2),-.1),t=t); c.pop_group_to_source(); c.paint_with_alpha(al); [el(c,540+(rn(i,1)-.5)*760,1650-1000*((rn(i,2)+t*.22)%1),7*rn(i,3)+3,7*rn(i,3)+3,(1,.95,.8),.7*rn(i,4)) for i in range(50)]; glow(c,540,1150,700,(1,.85,.6),.3)
    def cah(c,u,d,t):
        q=ez((u-.35)/.6); cam(c,1.12+.12*ez(u/d),540,1230); intj(c,t,1); fig(c,330,1660,1.12,GUS,(-90,-170),(130+70*q,-235),eyes='L',brow=1.1,mouth='s',look=(.8,.4),t=t); fig(c,770,1670,.88,LINA,(-120*q-50,-255),(80,-190),eyes='O',brow=.7,mouth='o',look=(-.7,-.5),t=t); c.save(); c.translate(330+(150+72*q)*1.12,1660-245*1.12); cahier(c,1.15); c.restore(); teinte(c,(1,.87,.78)); glow(c,800,1150,700,(1,.6,.25),.35)
    def merci(c,u,d,t):
        cam(c,1.0+.06*ez(u/d),540,1100); intj(c,t,1); fig(c,300,1560,1.10,GUS,(-60,-240),(205,-265),eyes='L',brow=1,mouth='p',look=(.8,.1),t=t); n=int(cl(u/d,0,.99)*3); P=(DAME,MONS,FEMME)[n]; w=u-d*n/3; fig(c,760+260*(1-ez(w/.25)),1560,1.02,P,(-175,-275),(80,-190),eyes='o',brow=.9,mouth='s',look=(-.8,0),t=t+n); comptoir(c,1330); el(c,545,1282,40,34,PEAU); el(c,585,1284,36,32,P['peau']); q=ez(w/.2); c.save(); c.translate(500,640); c.scale(q+.001,q+.001); box(c,-190,-86,380,150,(1,1,1),50); c.move_to(-120,50); c.line_to(-170,130); c.line_to(-60,58); c.close_path(); src(c,(1,1,1)); c.fill(); txt(c,"Merci.",0,18,84,hx("3B3150")); c.restore(); teinte(c,(1,.88,.80)); glow(c,800,1150,700,(1,.6,.25),.25)
    def inst(c,u,d,t): cam(c,1.0+.05*ez(u/d),560,1130); groupe_(c,t); teinte(c,(1,.97,.95))
    def ferme_(c,u,d,t):
        k=ez(u/d); cam(c,1.0+.18*k,540,1000); flou(c,t,hx("8FA9D6"),hx("FFE0B8")); neige(c,t,40,110,(4,9),.9); fig(c,540,2160,2.3,GUS,(-60,-150),(60,-150),eyes='-',brow=1.2,mouth='t',tilt=.02*sin(t*14),t=t); src(c,(1,1,1),.62*k*k); c.paint()
    def tend(c,u,d,t): cam(c,1.0+.14*ez(u/d),540,1050); flou(c,t,hx("8FA9D6"),hx("FFE0B8")); neige(c,t,40,110,(4,9),.9); fig(c,540,2250,2.5,LINA,(-70,-235),(70,-235),eyes='^' if t>mt(6,"photo")-.2 else 'o',brow=.5,mouth='p',look=(0,-.3),t=t); c.save(); c.translate(540,1640-60*ez(u/.5)); appar(c,1.75); c.restore(); [el(c,540+s*205,1640-60*ez(u/.5)+20,50,44,LINA['peau']) for s in(-1,1)]; glow(c,1000,700,800,(1,.8,.5),.3)
    def rire(c,u,d,t): cam(c,1+.08*u/d); flou(c,t,hx("8FA9D6"),hx("FFE0B8")); fig(c,540,2160-16*abs(sin(t*9)),2.3,GUS,(-110,-250),(110,-250),tilt=.07*sin(t*7),eyes='^',brow=.5,mouth='S',t=t); neige(c,t,40,110,(4,9),.9); glow(c,1000,700,800,(1,.8,.5),.35)
    def viseur(c,u,d,t):
        s=mt(7,"prenait")-PLT(viseur)-.02; c.save(); cam(c,1.10-.06*ez(u/d),560,1200); groupe_(c,t,rit=1); c.restore(); src(c,(.04,.03,.08),.93); c.rectangle(-300,-300,1700,2600); rr(c,90,420,900,980,70); c.set_fill_rule(K.FILL_RULE_EVEN_ODD); c.fill(); c.set_fill_rule(K.FILL_RULE_WINDING)
        [ln(c,[(540+sx*330,900+sy*370-sy*90),(540+sx*330,900+sy*370),(540+sx*330-sx*90,900+sy*370)],8,(1,1,1),.9) for sx in(-1,1) for sy in(-1,1)]; el(c,540,900,8,8,(1,1,1),.9); eclair(c,u,s)
    def famille(c,t,trou=1,q=0,x0=0):
        """photo de famille au bord d'un lac ; q : la silhouette manquante apparaît"""
        gv(c,-300,900,[(0,hx("7FB2DA")),(1,hx("FCE9C4"))]); sh(c,[(-300,980),(0,640),(260,860),(520,560),(820,880),(1100,680),(1400,980)],hx("7E9AB8")); gv(c,950,1250,[(0,hx("6FA8C8")),(1,hx("4E86AE"))]); gv(c,1230,2300,[(0,hx("B7CC86")),(1,hx("7E9A5A"))]); sh(c,[(840,300),(1240,220),(1240,760),(960,700),(820,520)],hx("5E8A52"))
        for i,(x,p,k) in enumerate(((190,GP2,1.0),(640,{**GOSSE,'sock':0},.72),(860,{**ROSE,'manteau':0,'ech':None},.76))): fig(c,x,1640,k,p,(-80,-190),(80,-190) if i else (90,-240),eyes='^',brow=.3,mouth='S',t=t+i)
        if q>0: 
            c.push_group(); fig(c,425,1640,1.0,{**FEMME,'haut':hx("C9705E")},(-70,-190),(70,-190),t=1.0); m_=c.pop_group(); c.push_group(); c.set_source_rgb(1,.98,.92); c.mask(m_); c.pop_group_to_source(); c.paint_with_alpha(q*.85); txt(c,"?",425,1290,190,hx("8A7F9E"),a=q)
    def fam1(c,u,d,t): q=ez((t-mt(8,"manque")+.2)/.4); cam(c,1.02+.12*ez(u/d),540,880); surtable(c,lambda c:(c.scale(.80,.80),c.translate(-520,-1130),famille(c,3.0,1,q*(.8+.2*sin(t*6)))),1.35,870,.03); teinte(c,(1,.94,.88)); glow(c,820,420,800,(1,.74,.4),.2)
    MAM={**FEMME,'haut':hx("C9705E")}
    def fam2(c,u,d,t): cam(c,1.0+.08*ez(u/d),540,1130); famille(c,t); src(c,(.10,.06,.16),.30); c.rectangle(-300,-300,1700,2600); c.fill(); fig(c,540,2210,2.1,MAM,(-95,-395),(95,-395),eyes='-',brow=.4,mouth='s',t=t); c.save(); c.translate(540,2210-405*2.1); appar(c,1.25,int(t*3)%2); c.restore(); [el(c,540+s*175,2210-392*2.1,46,42,MAM['peau']) for s in(-1,1)]; glow(c,540,1300,640,(1,.86,.55),.45)
    def fam3(c,u,d,t):
        q=ez(u/(d*.75)); cam(c,1.06,540,1200); famille(c,t); X=1080-650*q; fig(c,X,1650,1.02,MAM,(-150,-250),(90,-190),eyes='^',brow=.5,mouth='S',look=(-.6,.2),lean=-.08*(1-q),t=t,pas=t*9 if q<.97 else None); fig(c,X-215+10*(1-q),1660,.74,{**ROSE,'manteau':0,'ech':None,'haut':hx("7A6AB0")},(-80,-200),(105,-330),eyes='^',brow=.3,mouth='S',look=(.6,-.4),lean=-.14*(1-q),t=t,pas=t*11 if q<.97 else None); teinte(c,(1,.96,.92)); glow(c,540,1200,800,(1,.85,.5),.2+.3*q)
    def tire(c,u,d,t): q=ez(u/d); X=900-330*q; cam(c,1.10,540,1230); rue(c,t,1,1); fig(c,X,1650,1.10,GUS,(-165,-245),(90,-190),eyes='O',brow=.9,mouth='S',look=(-.7,.2),lean=-.10,t=t,pas=t*8); fig(c,X-255,1680,.84,LINA,(-100,-230),(118,-335),eyes='^',brow=.2,mouth='S',look=(.5,-.3),lean=-.18,t=t,pas=t*11); neige(c,t,40,110); teinte(c,(1,.97,.95))
    def deuxi(c,u,d,t): cam(c,1.04+.06*ez(u/d),560,1160); groupe_(c,t,1,0,rit=1); teinte(c,(1,.97,.95)); eclair(c,u,d-.42)
    def sort(c,u,d,t):
        q=ez(u/(d*.5)); cam(c,1.02+.05*u/d); flou(c,t,hx("8FA9D6"),hx("FFE0B8")); c.save(); c.translate(540,560+360*q); photo_(c,ph2,.72); box(c,-288,-300,576,540,hx("2A2636"),0,(1-ez((u-.5)/(d*.6)))*.95); c.restore(); c.save(); c.translate(540,470); appar(c,2.9); c.restore(); glow(c,1000,700,800,(1,.8,.5),.25)
    def stop(c,u,d,t): k=ez((t-mt(10,"arrêté")+.2)/.35); cam(c,1+.12*u/d); flou(c,t,mix(hx("8FA9D6"),hx("3A4270"),k),mix(hx("FFE0B8"),hx("7A6A90"),k)); neige(c,t,40,110,(4,9),.9); fig(c,540,2160,2.3,GUS,(-60,-150),(60,-150),eyes='^' if k<.5 else 'O',brow=.4+.7*k,mouth='S' if k<.4 else 'm',look=(0,.6*k),t=t); glow(c,1000,700,800,(1,.8,.5),.3*(1-k))
    def zoom(c,u,d,t): k=ez(u/d); c.save(); cam(c,1.0+2.0*k,540+165*k,880-20*k); surtable(c,ph2,1.42,880,0); c.restore(); teinte(c,(.90,.84,.88))
    def visage(c,u,d,t):
        k=ez(u/d); cam(c,1.0+.12*k,540,1000); gv(c,-300,2300,[(0,hx("3A2A34")),(1,hx("7A4A34"))]); [ (box(c,60,520+r*230,960,20,hx("4A2F2A"),6),[pain(c,160+j*190,520+r*230,1.3,(1,0,2,0,1)[(j+r)%5]) for j in range(5)]) for r in range(2)]; fig(c,540,2150,2.25,GP,(-60,-190),(60,-190),eyes='o',brow=.3,mouth='s',look=(0,.1),t=t); teinte(c,(.74,.70,.88)); glow(c,540,1100,700,(1,.75,.4),.45)
        for x in(20,1060): box(c,x-46,-300,92,2700,hx("143F3D"))
        ln(c,[(160,1700),(520,200)],40,(1,1,1),.07); ln(c,[(280,1700),(640,200)],18,(1,1,1),.07); [el(c,120+rn(i,1)*840,300+rn(i,2)*1500,4+5*rn(i,3),4+5*rn(i,3),(1,1,1),.5) for i in range(30)]
    AMB[:]=[('tic',T(2),T(3),1),('feu',T(3),T(5),.7),('vent',T(5),T(6),.5),('vent',T(10),DUR,.8)]; FX.extend([(.05,'page'),(mt(1,"sauf")-.2,'myst'),(mt(2,"midi")-.1,'clac'),(mt(7,"prenait")-.02,'clac'),(mt(8,"celui"),'clo'),(T(10)-.5,'clac'),(T(11)-.1,'myst')]); MUS.update(style='tendre',creux=[(mt(5,"fermé")-.2,T(6)+.2,.03)]); creux(T(10)+.4)
    L=[(0,a),(T(2)-.1,midi),(T(3)-.1,disp),(T(4)-.1,cah),(mt(4,"merci")-.45,merci),(T(5)-.1,inst),(mt(5,"fermé")-.5,ferme_),(T(6)-.1,tend),(T(7)-.1,rire),(mt(7,"c'est")-.1,viseur),(T(8)-.1,fam1),(mt(8,"celui")-.35,fam2),(mt(8,"prochaine")-.25,fam3),(T(9)-.1,tire),(mt(9,"deuxième")-.5,deuxi),(T(10)-.1,sort),(mt(10,"gus")-.15,stop),(T(11)-.1,zoom),(T(12)-.1,gp(GUS,'L',1.4,'o',(0,.2),1,("3A4270","7A6A90"))),(mt(12,"mort")-.4,sus(1,1.08,visage,.25)),(T(13)-.1,suite(visage))]
    def PLT(f): return next(x for x,g in L if g is f)
    return L
# ---------- 53 : une seule nuit
GPM={**GP,'toque':0,'coupe':1,'haut':hx("5B5A78"),'tab':None,'manteau':1,'ech':hx("B5503C")}
def petrin(c,t,x,col,k=1,ph=0):
    """boule de pâte pétrie, avec farine"""
    a=sin(t*5+ph); el(c,x,1322,150*k,16,(1,1,1),.9); sh(c,[(x-105*k-10*a,1322),(x-84*k,1262+10*a),(x,1236+12*a),(x+84*k,1262-10*a),(x+105*k+10*a,1322)],hx("F6E3BC")); el(c,x-26*k,1268+8*a,30*k,12,(1,1,1),.6)
def four_(c,t,k=0):
    """le vieux four, vu de près ; k : un trait de lumière filtre derrière"""
    gv(c,-300,1500,[(0,hx("4A3436")),(1,hx("7A5444"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("8E6250"),8,.35) for i in range(11) for j in range(-1,15) if rn(i*31+j,5)<.4]; gv(c,1480,2300,[(0,hx("6A4436")),(1,hx("38241F"))])
    c.save(); c.translate(-560,-180); c.scale(1.42,1.13); c.translate(0,0)
    if k>0: glow(c,1050,1160,420,(1,.78,.36),1.3*k); box(c,1034,1010,34,486,(1,.94,.70),16,k)
    sh(c,[(540,1500),(540,960),(630,800),(800,750),(970,800),(1040,960),(1040,1500)],hx("8E4A3A")); [box(c,560+((i*92+(46 if j%2 else 0))%450),830+j*66,80,52,hx("A85B46"),6,.7) for i in range(5) for j in range(1,10)]; c.move_to(660,1240); c.line_to(660,1070); c.arc(800,1070,140,pi,0); c.line_to(940,1240); c.close_path(); src(c,hx("1C1220")); c.fill(); [el(c,720+i*32,1224,20,10,hx("FF6B1C"),.35+.3*sin(t*3+i)) for i in range(6)]; box(c,640,1238,320,26,hx("4A2F2A"),6); c.restore()
def s53():
    def chaise(c,x,y): box(c,x-90,y-430,24,440,hx("5E3A2A"),8); box(c,x+66,y-430,24,440,hx("5E3A2A"),8); [box(c,x-84,y-410+i*70,168,30,hx("7E5434"),10) for i in range(3)]; box(c,x-100,y-190,200,32,hx("8E6440"),10)
    def rend(c,u,d,t):
        k=ez((t-mt(1,"quelqu")+.55)/.8); cam(c,1.30+.14*ez(u/d),540,1200); gv(c,-300,1480,[(0,hx("1E1A3E")),(1,hx("4A3A5E"))]); gv(c,1480,2300,[(0,hx("4A3444")),(1,hx("241A2C"))]); fen(c,410,700,260,340,.0); el(c,600,800,40,40,hx("FFF3D0")); lanterne(c,540,620); chaise(c,760,1620); fig(c,300,1650,1.10,{**GUSV,'bonnet':None,'ech':None,'coupe':1,'manteau':0},(-50,-215),(60,-215),assis=1,eyes='L',brow=1.3,mouth='m' if k<.6 else 's',look=(.8,0),t=t)
        if k>0: glow(c,760,1300,620*k,(1,.8,.42),.75*k); c.push_group(); fig(c,760,1650,1.10,{**GP,'toque':0,'coupe':1},(-60,-215),(50,-215),assis=1,eyes='^',brow=.3,mouth='s',look=(-.6,0),t=t); m_=c.pop_group(); c.push_group(); c.set_source_rgb(1,.86,.55); c.mask(m_); c.pop_group_to_source(); c.paint_with_alpha(k*(1-.55*ez((u-d+1.0)/.9))); c.set_source(m_); c.paint_with_alpha(.9*ez((u-d+1.0)/.9))
        box(c,180,1390,720,34,hx("8E6440"),12); [box(c,x,1420,24,240,hx("5E3A2A"),6) for x in(230,826)]; [el(c,760+(rn(i,1)-.5)*340,1600-700*((rn(i,2)+t*.3)%1),5,5,(1,.9,.6),k*.8) for i in range(30)]; teinte(c,(.96,.90,.98)); glow(c,540,640,900,(1,.74,.40),.5)
    def nuitu(c,u,d,t): cam(c,1.0+.08*ez(u/d),540,960); ville(c,t,.15); horloge(c,540,560,250,8+cl(u/d)*9.5); teinte(c,(.74,.74,.96)); glow(c,540,560,520,(1,.82,.5),.35)
    def quoi(c,u,d,t): cam(c,1+.10*u/d); flou(c,t,hx("241C40"),hx("5A4270")); fig(c,540,2160,2.3,{**GUSV,'bonnet':None,'coupe':1},(-60,-150),(70,-330),eyes='o',brow=1.1,mouth='m',look=(0,-.2),t=t); [txt(c,"?",x,y+14*sin(t*2+x),s,hx("FFD27A"),a=ez((u-q)/.3)) for x,y,s,q in((190,760,200,.1),(890,680,260,.35),(800,1080,140,.6))]; glow(c,1000,800,800,(1,.7,.4),.3)
    def retr(c,u,d,t):
        cam(c,1.22-.16*ez(u/d),540,1180); interieur(c,t,1); fig(c,760,1660,1.12,GP,(-90,-190),(90,-190),eyes='^',brow=.3,mouth='s',look=(-.7,0),t=t); fig(c,250,1680,1.12,GUSV,(-90,-170),(90,-190),eyes='L',brow=1.3,mouth='o',look=(.8,0),t=t+1); teinte(c,(.90,.76,.76)); glow(c,800,1100,760,(1,.62,.26),.5); poudre(c,t,40,.8)
    def gG(eyes='^',brow=.3,m='p',look=(-.2,0),z=0,p=GP,**k): return gp(p,eyes,brow,m,look,1,FO,0,**k)
    def tr(c,u,d,t): cam(c,1.02+.10*ez(u/d),540,1200); quai(c,t); horl_quai(c,11.6); train(c,1100-60*(1-ez(u/d)),1470,1,1); neige(c,t,110,150); fig(c,330,1650,1.0,GPM,(-90,-190),(90,-170),eyes='^',brow=.3,mouth='s',look=(.7,0),t=t,pas=t*6); nuitq(c,800,1250)
    def aube(c,u,d,t): k=ez(u/d); cam(c,1.0,540,960); ville(c,t,.3); teinte(c,mix((.60,.62,.94),(1,.84,.82),k)); glow(c,250,1000-260*k,800,(1,.62,.32),.75*k); horloge(c,740,500,190,4.5+1.5*k)
    def merv(c,u,d,t): cam(c,1.05+.05*u/d,540,1250); mer(c,t,1); fig(c,390,1690,1.05,GUSV,(-90,-170),(120,-420),eyes='^',brow=.4,mouth='S',look=(.3,-.4),t=t); fig(c,690,1690,1.05,GPM,(-90,-170),(90,-170),eyes='o',brow=.4,mouth='s',look=(-.5,0),t=t); rever(c,u)
    def rever(c,u): c.save(); c.identity_matrix(); g=K.RadialGradient(540,900,430,540,900,900); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(1,1,.96,.92,.85); c.set_source(g); c.paint(); src(c,(1,1,1),.8*(1-ez(u/.3))); c.paint(); c.restore()
    def avion(c,u,d,t):
        cam(c,1.05); gv(c,-300,2300,[(0,hx("5F9AD8")),(1,hx("FFE6CC"))]); [[el(c,(X*1.0+i*330-t*(90+40*r))%1700-300+dx,900+r*260+dy,w,w*.55,(1,1,1),.85) for dx,dy,w in((0,0,130),(110,24,100),(-110,26,96))] for r in range(4) for i,X in enumerate(range(0,1500,330))]
        c.save(); c.translate(540+20*sin(t),800+18*sin(t*1.7)); c.rotate(-.12); c.scale(1.35,1.35); sh(c,[(-60,-10),(-190,-150),(-130,-150),(70,-10)],hx("C9D3E6")); sh(c,[(-330,-20),(-250,-62),(180,-62),(300,-20),(320,10),(240,46),(-240,40)],hx("F6F8FF")); sh(c,[(-330,-20),(-390,-150),(-330,-150),(-240,-40)],hx("E0602A")); [el(c,x,-14,17,19,hx("3A4C8A")) for x in range(-190,230,46)]; sh(c,[(-40,14),(-220,190),(-140,190),(110,20)],hx("DCE3F2")); c.restore(); rever(c,u)
    def resto(c,u,d,t):
        cam(c,1.05+.05*u/d,540,1150); gv(c,-300,1480,[(0,hx("4A1E34")),(1,hx("8A3A4A"))]); gv(c,1480,2300,[(0,hx("5A2A34")),(1,hx("2E1620"))]); [box(c,x,-300,60,1700,hx("6A2A3E"),20,.6) for x in range(-60,1200,170)]; ln(c,[(540,-300),(540,420)],10,hx("E3AE3E")); [(ln(c,[(540,420),(540+x,500)],9,hx("E3AE3E")),el(c,540+x,478,18,28,hx("FFF0C0"))) for x in(-190,-100,0,100,190)]
        fig(c,250,1640,1.05,{**GUSV,'bonnet':None,'coupe':1,'ech':None},(60,-260),(80,-260),assis=1,eyes='^',brow=.4,mouth='S',look=(.6,0),t=t); fig(c,830,1640,1.05,{**GP,'toque':0,'coupe':1,'tab':None,'haut':hx("3A3A52")},(-80,-260),(-60,-260),assis=1,eyes='o',brow=.7,mouth='m',look=(-.5,.3),t=t); c.move_to(170,1360); c.line_to(910,1360); c.line_to(950,1780); c.line_to(130,1780); c.close_path(); src(c,hx("E9E2EE")); c.fill(); [cu(c,[(x,1390),(x-12+(x-540)*.05,1560),(x+(x-540)*.09,1770)],8,hx("CFC6DA"),.8) for x in range(230,900,90)]; box(c,150,1346,780,30,(1,1,1),12); [(el(c,x,1346,92,14,hx("DCE3F2")),c.move_to(x-70,1340),c.arc(x,1340,70,pi,0),c.close_path(),src(c,hx("8E9AB8")),c.fill(),el(c,x,1264,11,11,hx("E3AE3E"))) for x in(360,720)]; ln(c,[(540,1350),(540,1230)],16,(.98,.95,.86)); el(c,540,1212,10,20,hx("FFC14A")); glow(c,540,1212,420,(1,.76,.4),.5); glow(c,540,470,600,(1,.8,.45),.4)
    def manch(c,u,d,t): k=ez((u-.2)/.8); gp(GP,'^',.4,'p' if u>1.0 else 's',(0,.2),1,FO,0,hl=(-30-30*k,-215),hr=(66,-250+10*sin(t*8)),sc=2.2,y=2140)(c,u,d,t)
    def pate(c,u,d,t):
        cam(c,1.04+.08*u/d,540,1000); gv(c,-300,2300,[(0,hx("8E6440")),(1,hx("C98F5E"))]); [ln(c,[(-200,y),(1300,y+20)],6,hx("7A5434"),.5) for y in range(-100,2200,260)]; el(c,540,960,470,330,(1,1,1),.55); [el(c,200+rn(i,1)*700,650+rn(i,2)*650,20*rn(i,3)+6,12*rn(i,3)+5,(1,1,1),.7) for i in range(30)]; a=sin(t*4.5); sh(c,[(250-20*a,1000),(300,800+20*a),(540,730-14*a),(790,800-20*a),(840+20*a,1000),(740,1150),(540,1180+12*a),(330,1150)],hx("F3DDB0")); sh(c,[(330,930),(440,820),(620,810),(700,880),(560,930),(420,980)],hx("FBEFD2"),.8)
        for s,co,ha in((-1,GUS['haut'],PEAU),(1,GP['haut'],hx("EDB792"))): x=540+s*(170-26*a*s); y=1010+34*a*s; ln(c,[(540+s*620,1980),(x+s*70,y+170)],150,co); ln(c,[(x+s*90,y+220),(x+s*20,y+60)],96,ha); el(c,x,y,92,78,ha); [ln(c,[(x-52+i*34,y-20),(x-58+i*38,y-92)],34,ha) for i in range(4)]
        teinte(c,(1,.92,.82)); glow(c,850,500,800,(1,.72,.36),.35); poudre(c,t,50,.8,(1,1,1))
    def petr(c,u,d,t):
        cam(c,1.05+.08*ez(u/d),540,1180); interieur(c,t,1,horl=1+u*1.5); a=sin(t*5); b=sin(t*5+1.6); fig(c,300,1560,1.08,{**GUS,'farine':1},(-46,-245+18*a),(60,-245-18*a),eyes='^',brow=.3,mouth='s',look=(.6,.2),t=t); fig(c,770,1560,1.08,{**GP,'farine':1},(-60,-245+18*b),(46,-245-18*b),eyes='^',brow=.3,mouth='S',look=(-.6,.1),t=t); comptoir(c,1330); petrin(c,t,305,0,1); petrin(c,t,765,0,1,1.6); poudre(c,t,60,.9,(1,1,1)); teinte(c,(1,.86,.78)); glow(c,800,1100,760,(1,.6,.25),.35)
    def sel(c,u,d,t):
        cam(c,1.12+.05*u/d,540,1130); interieur(c,t,1); sal=lambda c:(box(c,-32,-104,64,92,(.97,.97,1),12),box(c,-34,-124,68,30,hx("8A94A8"),10),txt(c,"SEL",0,-44,30,hx("3B3150"))); w=sin(t*9)
        fig(c,300,1560,1.12,{**GUS,'farine':1},(-90,-200),(188,-318+14*w),eyes='o',brow=-1.2,mouth='p',look=(.8,0),lean=.06,t=t,obj=(1,sal)); fig(c,790,1560,1.12,{**GP,'farine':1},(-190,-296-20*w),(90,-200),eyes='o',brow=-1.2,mouth='p',look=(-.8,0),lean=-.06,t=t+.7); comptoir(c,1330); q=ez(u/.25); [(c.save(),c.translate(x,560),c.scale(q+.001,q+.001),box(c,-165,-72,330,130,(1,1,1),50),txt(c,s,0,16,62,hx("A83E3A")),c.restore()) for x,s in((300,"PLUS !"),(790,"MOINS !"))]; teinte(c,(1,.86,.78)); glow(c,560,1000,700,(1,.65,.3),.25)
    def brule(c,u,d,t):
        cam(c,1.05+.05*u/d,560,1180); interieur(c,t,1); [el(c,800+90*sin(t*1.6+i)+(i%3-1)*70,1100-((t*230+i*95)%950),70+((t*230+i*95)%950)*.12,60+((t*230+i*95)%950)*.10,hx("4A4048"),.42*(1-((t*230+i*95)%950)/950)) for i in range(10)]; [el(c,730+i*70,1232,36,20,hx("1E1618")) for i in range(3)]
        b=lambda f:12*abs(sin(t*9+f)); fig(c,250,1640-b(0),1.10,{**GUS,'farine':1},(-60,-220),(70,-215),eyes='^',brow=.4,mouth='S',tilt=.10*sin(t*6),lean=.08,t=t); fig(c,520,1650-b(1),1.10,{**GP,'farine':1},(-70,-215),(60,-220),eyes='^',brow=.4,mouth='S',tilt=.10*sin(t*6+1),lean=-.08,t=t); teinte(c,(.96,.84,.80)); glow(c,800,1150,560,(1,.5,.18),.5)
    def dehors(c,u,d,t): cam(c,1.0+.22*ez(u/d),600,1200); rue(c,t,1,0,lambda c:(gv(c,1080,1390,[(0,hx("FFDC96")),(1,hx("F0A850"))]),[fig(c,x,1560,.72,p,(-70,-260),(70,-260),eyes='^',mouth='S',t=t+x,tilt=.08*sin(t*5+x)) for x,p in((708,GUS),(794,GP))])); lampad(c,985,1520); neige(c,t,120,140); teinte(c,(.68,.70,.96)); glow(c,740,1230,560,(1,.72,.32),.65); glow(c,430,1240,460,(1,.7,.3),.35)
    def sacs(c,u,d,t):
        cam(c,1.10+.12*ez(u/d),540,1230); interieur(c,t,.8); [sh(c,[(x-150,1650),(x-160,1480),(x-100,1390),(x+100,1390),(x+160,1480),(x+150,1650)],hx("E6D3B0")) for x in(330,730)]; fig(c,380,1600,1.12,{**GUS,'farine':1},(-60,-215),(60,-215),assis=1,eyes='^',brow=.5,mouth='s',look=(.6,0),tilt=.10,t=t); fig(c,690,1600,1.12,{**GP,'farine':1},(-60,-215),(60,-215),assis=1,eyes='^',brow=.4,mouth='s',look=(-.6,0),tilt=-.10,t=t+.6); teinte(c,(.94,.80,.76)); glow(c,540,1150,820,(1,.66,.3),.5); poudre(c,t,50,.9)
    def voy(c,u,d,t):
        k=ez((t-mt(8,"voyages")+.1)/.7); cam(c,1.02+.05*u/d); table_(c)
        def eif(c): mer(c,2.0,1)
        def mon(c): gv(c,-300,1500,[(0,hx("6FA8E0")),(1,hx("FFE6CC"))]); [sh(c,[(x-420,1500),(x,y),(x+420,1500)],hx(co)) for x,y,co in((200,560,"7E8FB8"),(820,420,"5E6FA0"))]; sh(c,[(720,620),(820,424),(930,640),(850,600),(800,650)],(1,1,1)); gv(c,1300,2300,[(0,hx("8FB070")),(1,hx("5E8A52"))])
        for i,(x,y,r,f) in enumerate(((330,560,-.10,eif),(760,760,.08,mon),(400,1130,.05,lambda c:avion(c,9,1,1.0)))): q=ez((u-.12*i)/.3); c.save(); c.translate(x+(1-q)*(-700 if i%2==0 else 700),y); c.rotate(r); photo_(c,lambda c:(c.scale(.68,.68),c.translate(-540,-1000),f(c)),.62); c.restore()
        teinte(c,mix((1,.95,.90),(.42,.40,.50),k))
    GOM={**GOSSE,'sock':1}
    def matin(c,u,d,t):
        cam(c,1.14-.10*ez(u/d),540,1180); gv(c,-300,1480,[(0,hx("E9B98A")),(1,hx("F8DDB0"))]); gv(c,1480,2300,[(0,hx("B07A54")),(1,hx("6E4636"))]); box(c,350,520,380,440,hx("7E5434"),12); box(c,372,542,336,396,hx("FFF3D0"),6); el(c,540,800,80,80,hx("FFD27A")); ln(c,[(540,542),(540,938)],12,hx("7E5434")); ln(c,[(372,740),(708,740)],10,hx("7E5434")); [sh(c,[(s*0+540+s*200,500),(540+s*270,500),(540+s*260,960),(540+s*215,900)],hx("D2553F"),.85) for s in(-1,1)]
        fig(c,290,1640,1.08,{**GP,'toque':0,'coupe':1},(60,-262),(95,-262),assis=1,eyes='^',brow=.3,mouth='s',look=(.7,.1),t=t); fig(c,770,1650,.90,GOM,(-60,-300),(40,-300),assis=1,eyes='^',brow=.3,mouth='S',look=(-.7,-.2),t=t); box(c,120,1352,840,36,hx("9A6A40"),12); [box(c,x,1386,26,290,hx("7E5434"),6) for x in(170,884)]
        for x,co in((430,"4F86B8"),(660,"D2553F")): c.move_to(x-58,1296); c.line_to(x+58,1296); c.arc(x,1296,58,0,pi); c.close_path(); src(c,hx(co)); c.fill(); [cu(c,[(x+j+8*sin(t*2+j),1280),(x+j-12,1230),(x+j+10,1180)],7,(1,1,1),.6) for j in(-18,18)]
        pain(c,545,1352,1.0,0); el(c,540,1350,1,1,(1,1,1)); teinte(c,(1,.94,.86)); glow(c,540,780,900,(1,.80,.45),.55); poudre(c,t,50,.8)
    def goute(c,u,d,t):
        k=ez((u-.4)/.6); cam(c,1.10+.10*ez(u/d),540,1200); interieur(c,t,.7); gv(c,582,1098,[(0,hx("F0A98F")),(1,hx("FFE0A8"))],92,346); ln(c,[(265,582),(265,1098)],14,hx("4A2F2A")); ln(c,[(92,800),(438,800)],12,hx("4A2F2A")); fig(c,300,1650,1.12,{**GUS,'farine':1},(-80,-190),(80,-190),eyes='L',brow=1.1,mouth='m',look=(.8,0),t=t); fig(c,770,1650,1.12,GP,(-60-10*k,-250-105*k),(90,-190),eyes='-' if k>.6 else 'o',brow=.4,mouth='s',look=(-.2,.3),t=t,obj=(0,lambda c:pain(c,0,16,.9,0))); teinte(c,(1,.90,.84)); glow(c,265,840,860,(1,.70,.40),.55)
    def adieu(c,u,d,t):
        s=mt(10,"retourné")-T(10); q=ez((u-s+.4)/.5); cam(c,1.06+.10*ez(u/d),640,1220); rue(c,t,1,.45); fig(c,760,1640,1.02,GPM,(-90,-190),(90,-190),eyes='o' if q>.5 else '-',brow=.4,mouth='s',look=(-.7*q+.6*(1-q),0),t=t); fig(c,420,1650,1.05,GUS,(-90,-190),(90,-190),eyes='L',brow=1.3,mouth='s',look=(.8,0),t=t); neige(c,t,80,120); teinte(c,(.90,.80,.92)); glow(c,740,1230,560,(1,.72,.32),.4)
    def hein(c,u,d,t): gp(GUS,'O',1.2,'p',(.3,0),1,("3A4270","8A6A90"),1)(c,u,d,t); txt(c,"?",860,760,230,hx("FFD27A"),a=ez((u-.2)/.3))
    def reg(c,u,d,t): gp(GPM,'o' if u<d*.45 else 's',.3,'s',(-.9*ez((u-d*.4)/.4),.05),-1,("3A4270","8A6A90"),1)(c,u,d,t)
    def fo(c,u,d,t): k=ez((u-.5)/1.0) if d<90 else 1; cam(c,1.0+.26*(ez(u/d)),620,1060); four_(c,t,k*(.8+.2*sin(t*7)*sin(t*4.1))); teinte(c,(.56,.48,.62)) if k<0 else teinte(c,(.70,.60,.72)); glow(c,920,1100,620,(1,.76,.34),.95*k)
    AMB[:]=[('tic',mt(1,"seule")-.4,T(2),1),('feu',T(2),mt(3,"train")-.3,.9),('train',mt(3,"train")-.3,mt(3,"repart"),.8),('mer',mt(4,"mer")-.3,mt(4,"avion")-.3,1.5),('feu',T(5),T(8),.8),('vent',T(10),DUR,.8)]; FX.extend([(mt(1,"quelqu")-.2,'myst'),(mt(4,"mer")-.4,'clo'),(mt(6,"sel")-.5,'clac'),(mt(8,"voyages"),'page'),(mt(8,"matin")-.3,'clo'),(mt(9,"meilleur"),'clo'),(T(12)-.1,'myst'),(mt(12,"four")+.2,'porte')]); MUS.update(style='tendre',creux=[(T(9),T(9)+1.6,.05)]); creux(mt(10,"fait")-.2)
    return [(0,rend),(mt(1,"seule")-.45,nuitu),(mt(1,"qu'est")-.1,quoi),(T(2)-.1,retr),(mt(2,"vieux")-.3,gG('^',.3,'s')),(T(3)-.1,gG()) if 0 else (T(3)-.1,tr),(mt(3,"repart")-.25,aube),(T(4)-.1,gp(GUSV,'^',.6,'p',(.2,-.2),1,FO,0,hl=(-120,-300),hr=(120,-300))),(mt(4,"mer")-.35,merv),(mt(4,"avion")-.55,avion),(mt(4,"dîner")-.15,resto),(T(5)-.1,manch),(mt(5,"faire")-.35,pate),(T(6)-.1,petr),(mt(6,"disputés")-.4,sel),(mt(6,"tellement")-.3,brule),(T(7)-.1,dehors),(mt(7,"belle")-.55,sacs),(T(8)-.1,gp(GUS,'s',1.0,'s',(0,.2),1,FO,0)),(mt(8,"grands")-.75,voy),(mt(8,"matin")-.6,matin),(T(9)-.1,goute),(mt(9,"meilleur")-.35,gp(GP,'L',1.0,'p',(-.3,0),-1,("8A5A5E","E9A98C"),0)),(T(10)-.1,adieu),(mt(10,"fait")-.25,gp(GPM,'o',.6,'p',(-.3,0),-1,("3A4270","8A6A90"),1)),(T(11)-.1,hein),(T(12)-.1,reg),(mt(12,"juste")-.05,sus(1,1.04,fo,.12)),(T(13)-.1,suite(fo))]
# ---------- 54 : les lampes
def lampe_(c,x,y,k=1,on=0,nom=None,t=0):
    """petite lampe à huile sur son étagère, étiquette dessous"""
    c.save(); c.translate(x,y); c.scale(k,k); g=hx("C99A3A"); f=on*(.88+.12*sin(t*7)*sin(t*4.3)); sh(c,[(-46,0),(-40,-30),(-18,-44),(18,-44),(40,-30),(46,0)],mix(g,(0,0,0),.55-.45*on)); rr(c,-34,-138,68,98,30); src(c,mix(hx("3A3F5E"),hx("FFE6A8"),f),.92); c.fill(); on and el(c,0,-80,13,26,(1,1,.92),on); box(c,-22,-152,44,18,mix(g,(0,0,0),.55-.45*on),6)
    if nom is not None: box(c,-64,14,128,46,mix(hx("8A7A6A"),hx("F6E8C8"),.25+.75*on),6); [ln(c,[(-46,30+i*14),(46-20*i,30+i*14)],4,hx("5E4A3A"),.6) for i in range(2)] if nom=='' else txt(c,nom,0,46,26,hx("3B3150"))
    c.restore()
def cave(c,t,on=(),v=0,mk=1):
    """la salle des lampes : étagères jusqu'au fond ; on = {(rang,colonne):intensité}"""
    on=dict(on); gv(c,-300,1560,[(0,hx("0E0C1E")),(1,hx("2A2440"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("3A3256"),8,.30) for i in range(11) for j in range(-1,15) if rn(i*31+j,8)<.35]
    for r in range(6):
        y=420+r*190; box(c,-300,y,1700,18,hx("4A3428"),4)
        for j in range(9): x=60+j*120; lampe_(c,x,y,.78,on.get((r,j),0),'',t+j)
    gv(c,1560,2300,[(0,hx("2E2844")),(1,hx("141022"))]); [glow(c,60+j*120,420+r*190-62,420,(1,.72,.32),.8*a) for (r,j),a in on.items()]
def coupe_(c,t,k=0):
    """vue en coupe : la boulangerie dans la rue, et la cave aux lampes dessous ; k : la lampe s'allume"""
    c.save(); c.translate(540,600); c.scale(.56,.56); c.translate(-540,-1150); rue(c,t,0,0); neige(c,t,90,120,x0=-500,x1=1600); c.restore()
    c.rectangle(-300,785,1700,1500); src(c,hx("241C2E")); c.fill(); [el(c,rn(i,1)*1300-100,830+rn(i,2)*1100,22+26*rn(i,3),15+16*rn(i,3),hx("3A2E44")) for i in range(60)]; rr(c,90,900,900,640,60); src(c,hx("1A1530")); c.fill(); c.set_line_width(14); rr(c,90,900,900,640,60); src(c,hx("4A3A54")); c.stroke()
    c.save(); rr(c,97,907,886,626,54); c.clip()
    for r in range(4):
        y=1050+r*145; box(c,90,y,900,12,hx("4A3428"))
        for j in range(11): lampe_(c,140+j*80,y,.58,k if (r,j)==(1,5) else 0,None,t)
    c.restore(); [box(c,820+i*0-j*0,785+j*0,1,1,(0,0,0)) for i in range(1) for j in range(1)]; glow(c,540,1150,620*k+1,(1,.74,.34),.95*k)
def tele(c,x,y,t): box(c,x-130,y-190,260,190,hx("2A2636"),16); box(c,x-112,y-174,224,150,mix(hx("5F8FC0"),hx("BFE3FF"),.5+.5*sin(t*6)*sin(t*3.1)),10); ln(c,[(x-20,y-190),(x-70,y-260)],6,hx("2A2636")); ln(c,[(x+20,y-190),(x+70,y-260)],6,hx("2A2636")); box(c,x-150,y,300,26,hx("7E5434"),8); [box(c,x+s*120-10,y+20,20,150,hx("5E3D28"),4) for s in(-1,1)]
def fromage(c,k=1): c.save(); c.scale(k,k); el(c,0,6,120,18,(1,1,1)); sh(c,[(-80,0),(-76,-56),(70,-30),(84,0)],hx("F6C94E")); [el(c,x,y,r,r*.8,hx("D9A22E")) for x,y,r in((-44,-26,11),(-6,-20,8),(34,-14,9))]; c.restore()
def chezm(c,t,mets=1):
    gv(c,-300,1480,[(0,hx("3A3A5E")),(1,hx("6A5A78"))]); gv(c,1480,2300,[(0,hx("5A4048")),(1,hx("2A1E2A"))]); fen(c,90,560,220,290,0); box(c,380,560,170,130,hx("5E3A2A"),8); box(c,396,576,138,98,hx("8FB070"),4); tele(c,880,1180,t); glow(c,880,1090,460,(.5,.7,1),.28+.1*sin(t*6))
    if mets: box(c,210,1352,560,34,hx("9A6A40"),12); [box(c,x,1384,24,280,hx("7E5434"),6) for x in(250,706)]
def s54():
    def a(c,u,d,t): k=ez((t-mt(1,"lampe")+.25)/.4); cam(c,1.12+.10*ez(u/d)+.75*ez((u-mt(1,"chaque")+.1)/1.6),540,960+185*ez((u-mt(1,"chaque")+.1)/1.6)); coupe_(c,t,k)
    def seul(c,u,d,t): cam(c,1.05+.14*ez(u/d),540,1100); ville(c,t,0); teinte(c,(.6,.62,.92)); c.save(); c.translate(0,0); box(c,250,560,580,760,hx("39335A"),18); box(c,280,590,520,700,hx("FFCF7A"),8); c.rectangle(280,590,520,700); c.clip(); gv(c,590,1290,[(0,hx("E9A860")),(1,hx("C97A54"))]); fig(c,540,1650,1.25,SOEUR,(-60,-300),(78,-318),eyes='s',brow=1.5,mouth='t',look=(.5,.5),tilt=-.12,t=t); c.restore(); box(c,533,590,14,700,hx("39335A")); neige(c,t,90,120); glow(c,540,940,700,(1,.7,.32),.35)
    def pousse(c,u,d,t):
        k=ez((u-.3)/(d-.5)); cam(c,1.05+.05*u/d,540,1180); gv(c,-900,1500,[(0,hx("6B4B45")),(1,hx("A8775A"))]); [box(c,-300+i*150+(75 if j%2 else 0),200+j*110,138,98,hx("B98468"),8,.35) for i in range(13) for j in range(-6,10) if rn(i*31+j,5)<.35]; gv(c,1470,2300,[(0,hx("7A4F3E")),(1,hx("4A2F2A"))])
        box(c,470,930,300,556,hx("3A2A2A"),12); box(c,490,950,260,536,hx("5E3A2A"),8); [ln(c,[(490+i*65,954),(490+i*65,1482)],5,hx("4A2C22")) for i in(1,2,3)]; el(c,722,1230,16,16,hx("E3AE3E")); glow(c,620,1450,300,(1,.75,.35),.5*k)
        X=300*k; sh(c,[(X+400,1510),(X+400,980),(X+480,830),(X+640,780),(X+800,830),(X+880,980),(X+880,1510)],hx("8E4A3A")); [box(c,X+415+((i*92+(46 if j%2 else 0))%440),860+j*66,80,52,hx("A85B46"),6,.7) for i in range(5) for j in range(1,9)]; c.move_to(X+500,1240); c.line_to(X+500,1090); c.arc(X+640,1090,140,pi,0); c.line_to(X+780,1240); c.close_path(); src(c,hx("1C1220")); c.fill(); box(c,X+480,1238,320,26,hx("4A2F2A"),6)
        fig(c,X+235,1650,1.12,GUS,(140,-330),(165,-240),eyes='-',brow=-1.0,mouth='t',look=(.7,0),lean=.20,t=t,pas=t*4); [el(c,X+400-rn(i,1)*90,1500-40*rn(i,2)*((t*2+i)%1),16,11,(.8,.7,.6),.5*(1-((t*2+i)%1))) for i in range(10)]; teinte(c,(.90,.78,.78)); glow(c,300,900,700,(1,.65,.3),.25)
    def porte_(c,u,d,t):
        cam(c,1.06+.16*ez(u/d),560,1190); gv(c,-900,1500,[(0,hx("6B4B45")),(1,hx("A8775A"))]); [box(c,-300+i*150+(75 if j%2 else 0),200+j*110,138,98,hx("B98468"),8,.35) for i in range(13) for j in range(-6,10) if rn(i*31+j,5)<.35]; gv(c,1470,2300,[(0,hx("7A4F3E")),(1,hx("4A2F2A"))]); o=ez((u-.35)/.7)
        box(c,440,860,300,626,hx("3A2A2A"),12); box(c,462,882,256,604,hx("120E1C"),6); glow(c,590,1400,330,(1,.74,.34),.75*o); w=256*(1-.62*o); c.move_to(462,882); c.line_to(462+w,882-16*o); c.line_to(462+w,1486+24*o); c.line_to(462,1486); c.close_path(); src(c,hx("6E4632")); c.fill(); [ln(c,[(462+w*q,890-10*o),(462+w*q,1480+14*o)],5,hx("4A2C22")) for q in(.33,.66)]; el(c,462+w-24,1200,13,13,hx("E3AE3E"))
        X=390; sh(c,[(X+400,1510),(X+400,980),(X+480,830),(X+640,780),(X+800,830),(X+880,980),(X+880,1510)],hx("8E4A3A")); [box(c,X+415+((i*92+(46 if j%2 else 0))%440),860+j*66,80,52,hx("A85B46"),6,.7) for i in range(5) for j in range(1,9)]
        fig(c,250,1660,1.12,GUS,(-90,-190),(120,-230),eyes='O',brow=1,mouth='o',look=(.8,.1),t=t); teinte(c,(.84,.72,.76)); glow(c,590,1300,560,(1,.70,.34),.35*o)
    def esc(c,u,d,t):
        k=u/d; cam(c,1.10,480+200*k,1010+110*k); gv(c,-300,2600,[(0,hx("3A3056")),(1,hx("141024"))]); [box(c,-300+i*170+(85 if j%2 else 0),-200+j*120,156,106,hx("5A4C78"),8,.32) for i in range(12) for j in range(-1,20) if rn(i*31+j,8)<.5]
        N_s=12; c.move_to(-400,2700); c.line_to(-400,1180); [c.line_to(-200+i*125,1180+i*78) or c.line_to(-200+(i+1)*125,1180+i*78) for i in range(N_s)]; c.line_to(1500,2700); c.close_path(); src(c,hx("241C38")); c.fill(); [box(c,-206+i*125,1174+i*78,137,16,hx("9A8AB0"),4) for i in range(N_s)]
        sh(c,[(-400,-400),(1500,-400),(1500,560),(900,300),(300,-40),(-100,-240)],hx("1A1430")); x=230+470*k; y=1180+(x+200)/125*78-70+10*abs(sin(t*6)); fig(c,x,y,1.0,GUS,(-90,-200),(140,-300),eyes='O',brow=.8,mouth='o',look=(.7,.5),lean=.05,t=t,pas=t*6,obj=(1,lambda c:(ln(c,[(0,0),(0,40)],6,hx("20181C")),el(c,0,80,30,38,hx("FFD98A")),box(c,-22,34,44,16,hx("2A2024"),6)))); teinte(c,(.84,.76,.88)); glow(c,x+140,y-220,680,(1,.72,.32),.8); glow(c,1250,1500,600,(1,.7,.3),.35)
    def salle_(c,u,d,t): cam(c,1.32-.30*ez(u/d),540,1000); cave(c,t); fig(c,540,1760,.98,GUS,(-90,-190),(125,-330),eyes='O',brow=.9,mouth='o',look=(.8*sin(u*1.8),-.7),t=t,obj=(1,lambda c:(ln(c,[(0,0),(0,40)],6,hx("20181C")),el(c,0,80,30,38,hx("FFD98A")),box(c,-22,34,44,16,hx("2A2024"),6)))); teinte(c,(.86,.80,.94)); glow(c,665,1510,760,(1,.72,.32),.65); poudre(c,t,50,.7)
    AD=(("Mme Petit","2, rue du Puits"),("Nora","9, quai Sud"),("Marcel","8, rue du Four"))
    def gl(c,t,L,hot=None,a=1,fd=1):
        gv(c,-300,2300,[(0,hx("141026")),(1,hx("2E2646"))]); box(c,-300,1050,1700,34,hx("6A4A36")); box(c,-300,1084,1700,16,hx("3A281E"))
        for i,(n,ad) in enumerate(L):
            x=540+(i-(len(L)-1)/2)*430; o=a if i==hot else 0; lampe_(c,x,1050,3.0,o,None,t); box(c,x-190,1120,380,170,mix(hx("A8957A"),hx("F6E8C8"),.35+.65*o),10); el(c,x,1138,8,8,hx("5E4A3A")); txt(c,n,x,1200,54,hx("3B3150")); txt(c,ad,x,1258,38,hx("5E4A6E"),bold=0); glow(c,x,810,760,(1,.72,.32),.75*o)
    def adr(c,u,d,t): cam(c,1.0+.05*u/d,540+110*(ez(u/d)-.5),1020); gl(c,t,AD); teinte(c,(.95,.88,.92)); glow(c,540+500*(ez(u/d)-.5),1000,720,(1,.74,.36),.45)
    def mur(c,u,d,t):
        cam(c,1.0+.08*ez(u/d),540,900); gv(c,-300,2300,[(0,hx("2A2440")),(1,hx("1A1530"))]); [box(c,-300+i*210+(105 if j%2 else 0),-200+j*150,194,134,hx("4A4068"),10,.5) for i in range(9) for j in range(16)]; s=mt(4,"quand")-T(4); c.save(); c.translate(560,0); ecrit(c,["Quand une lampe","s'allume,","apporte du pain."],700,112,hx("FFF0D0"),(u-s+.35)/1.5,150); c.restore(); teinte(c,(.92,.84,.90)); glow(c,540,860,820,(1,.72,.34),.5); fig(c,200,2230,1.5,GUS,(-60,-150),(60,-150),eyes='o',look=(.4,-.9),brow=.7,mouth='m',t=t)
    def une(c,u,d,t): k=ez(u/.5); cam(c,1.0+.5*ez(u/d),540+90*ez(u/d),960-60*ez(u/d)); cave(c,t,{(2,5):k})
    def marn(c,u,d,t): cam(c,1.0+.08*ez(u/d),540,1000); gl(c,t,[AD[2]],0)
    def drole(c,u,d,t):
        cam(c,1.04+.06*ez(u/d),540,1180); rue(c,t,1,1); b=lambda f:12*abs(sin(t*9+f)); [fig(c,x,1640-b(i),k,p,(-70,-215),(70,-215),eyes='^',brow=.3,mouth='S',look=(l,0),tilt=.08*sin(t*6+i),t=t+i) for i,(x,p,k,l) in enumerate(((110,DAME,.92,.6),(290,GP2,.98,.6),(820,FEMME,.98,-.6),(985,GARS,1.0,-.6)))]; nez(c,560,1670,1.12,t,(-192,-335+24*sin(t*7)),(192,-335-24*sin(t*7))); [txt(c,"HA !",x+8*sin(t*12+x),y-30*((t*1.5+x*.01)%1),s,hx("C9573F"),a=.9) for x,y,s in((200,880,84),(860,840,96),(620,760,64))]; neige(c,t,40,110)
    def nez(c,x,y,k,t,hl=(-90,-190),hr=(90,-190),e='^',m='S',br=.4,lk=(0,0),n=1,tl=0,**z): fig(c,x,y,k,MARC,hl,hr,eyes=e,brow=br,mouth=m,look=lk,t=t,tilt=tl,**z); n and (el(c,x+lk[0]*26*k,y+(-440+22+12*lk[1]+2.5*sin(t*2.2))*k,27*k,25*k,hx("E0302A")),el(c,x+lk[0]*26*k-8*k,y-(430)*k,7*k,6*k,(1,1,1),.7))
    def ouvre(c,u,d,t): cam(c,1.06+.05*u/d,540,1180); gv(c,-300,1480,[(0,hx("4A4470")),(1,hx("7A6A8A"))]); gv(c,1480,2300,[(0,hx("6A5A78")),(1,hx("3A2E4A"))]); box(c,520,760,440,740,hx("3A2A3A"),14); box(c,545,785,390,715,hx("F0B46A"),8); box(c,935,785,70,715,hx("8E3B3B"),6); txt(c,"8",455,960,90,hx("F6C667")); nez(c,740,1610,1.12,t,(-188,-310+16*sin(t*8)),(188,-310-16*sin(t*8)),m='p'); fig(c,250,1660,1.10,GUSV,(-90,-190),(80,-235),eyes='o',brow=.6,mouth='s',look=(.8,0),t=t,obj=(1,lambda c:pain(c,0,40,1.0,1))); teinte(c,(.84,.78,.94)); glow(c,740,1100,640,(1,.74,.36),.5)
    def table1(c,u,d,t):
        q=ez(u/d); cam(c,1.0+.24*q,540-20*q,1180+40*q); chezm(c,t); el(c,440,1350,100,15,(1,1,1)); el(c,440,1347,66,9,hx("D9DDEA")); ln(c,[(330,1352),(330,1300)],8,hx("C9CCD8")); box(c,560,1286,46,66,hx("BFD3E8"),8,.8); box(c,370,1190,140,480,hx("5E3D28"),10,.0); teinte(c,(.62,.64,.90)); glow(c,440,1250,360,(1,.80,.5),.35)
    def pai(c,u,d,t): gp(GUSV,'^' if t>mt(7,"tu")-.2 else 'o',.5,'p',(.3,0),1,sn=0,fd=("3A3A5E","8A6A78"),hr=(80,-235),obj=(1,lambda c:pain(c,0,36,1.0,1)))(c,u,d,t)
    def msur(c,u,d,t):
        k=ez((u-.7)/.5); cam(c,1+.09*u/d); flou(c,t,hx("5A3A44"),hx("C98A5A")); nez(c,540,2160,2.3,t,(-60,-150),(60-10*k,-150-60*k),e='O' if k<.5 else 'L',m='o' if k<.5 else 's',br=1.1,n=0); X,Y=540+150*k,1210+520*k; glow(c,80,800,800,(1,.7,.35),.4); el(c,540+190*k,1200+640*k*k,58,54,hx("E0302A")); el(c,524+190*k,1184+640*k*k,14,11,(1,1,1),.7)
    def diner(c,t,gus,mar,h=1.9):
        chezm(c,t,0); horloge(c,465,420,100,h); fig(c,230,1640,1.08,{**GUSV,'bonnet':None,'coupe':1,'ech':None,'manteau':0},*gus[0],assis=1,**gus[1]); nez(c,760,1640,1.08,t,*mar[0],n=0,assis=1,**mar[1]); box(c,130,1352,740,34,hx("9A6A40"),12); [box(c,x,1384,24,280,hx("7E5434"),6) for x in(180,800)]; c.save(); c.translate(500,1346); fromage(c,1.1); c.restore(); pain(c,350,1354,1.0,0); [box(c,x,1286,44,66,hx("B04A5E"),8,.85) for x in(270,660)]; teinte(c,(.96,.86,.88)); glow(c,500,1150,760,(1,.72,.34),.55)
    def mange(c,u,d,t): cam(c,1.10-.06*ez(u/d),520,1180); q=.5+.5*sin(t*4); diner(c,t,(((60,-262),(100,-300-60*q)),dict(eyes='^',brow=.3,mouth='s',look=(.6,0),t=t)),(((-100,-300-60*(1-q)),(-40,-262)),dict(e='^',m='S',lk=(-.6,0))),11+2.9*ez(u/d))
    def blag(c,u,d,t): cam(c,1.12+.06*u/d,480,1150); diner(c,t,(((-185,-330+30*sin(t*8)),(185,-330-30*sin(t*8))),dict(eyes='^',brow=.5,mouth='p',look=(.6,0),t=t)),(((-60,-262),(-20,-262)),dict(e='o',m='m',br=.2,lk=(-.7,0))),1.95)
    def mauv(c,u,d,t):
        k=u>.85; b=16*abs(sin(t*10)) if k else 0; cam(c,1+.08*u/d); flou(c,t,hx("5A3A44"),hx("C98A5A")); nez(c,540,2160-b,2.3,t,(-60,-150) if not k else (-90,-250),(60,-150) if not k else (90,-250),e='o' if not k else '^',m='m' if not k else 'S',br=.1 if not k else .5,n=0,tl=.08*sin(t*7) if k else 0); glow(c,80,800,800,(1,.7,.35),.4)
    def leca(c,u,d,t): 
        cam(c,1.0+.10*ez(u/d),540,1130); k=0; ciel(c,0); [maison(c,x,250,700+60*(i%3),i,1480) for i,x in enumerate((-160,100,360,620,880))]; [fen(c,x+w,860+r*190,60,86,.9 if (i+r)%3 else 0,None) for i,x in enumerate((-160,100,360,620,880)) for r in range(3) for w in(40,150)]; gv(c,1480,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); [fig(c,x,1660,.98,p,(-70,-190),(70,-190),eyes='^',brow=.3,mouth='s',look=(l,0),t=t+i) for i,(x,p,l) in enumerate(((150,FEMME,.4),(410,GP2,0),(670,SOEUR,0),(930,DAME,-.4)))]; neige(c,t,80,120); teinte(c,(.70,.72,.96)); glow(c,540,1200,800,(1,.72,.36),.35)
    def lecb(c,u,d,t):
        s=mt(9,"rire")-mt(9,"pense")+.1; k=ez((u-.7)/1.0); cam(c,1.0+.26*ez(u/d),540,1200); rue(c,t,1-k,0); [fig(c,x+(x-540)*1.5*k,1640,.96,p,(-70,-215),(70,-215),eyes='^',brow=.3,mouth='S',t=t+i,pas=t*8 if 0<k<1 else None) for i,(x,p) in enumerate(((130,DAME),(320,GP2),(770,FEMME),(960,GARS))) if k<.98]; nez(c,545,1670,1.12,t,(-192+110*k,-335+145*k),(192-110*k,-335+145*k),e='^' if k<.6 else 's',m='S' if k<.6 else 'm',br=.4+1.0*k,lk=(0,.5*k)); neige(c,t,90,130); teinte(c,mix((.90,.88,1),(.56,.58,.90),k)); glow(c,545,1150,620,(1,.74,.38),.5)
    def etei(c,u,d,t): k=1-ez((t-mt(10,"éteinte")+.55)/.7); cam(c,1.0+.05*u/d,540,1000); gl(c,t,[AD[2]],0,k); glow(c,140,700,700,(1,.74,.36),.28); teinte(c,(.95,.90,.95))
    def cont(c,u,d,t): gp(GUS,'^',.4,'s',(0,0),1,("1A1530","3A2E54"),0)(c,u,d,t)
    def fond(c,u,d,t): k=ez((u-.35)/.4) if d<90 else 1; cam(c,1.0+.16*ez(u/d),540,1000); cave(c,t,{(1,7):k}); fig(c,330,1800,1.0,GUS,(-90,-190),(90,-190),eyes='O',brow=1,mouth='o',look=(.8,-.7),t=t); teinte(c,(.92,.86,.96)); glow(c,900,540,760,(1,.70,.30),.55*k)
    def appr(c,u,d,t): cam(c,1.0+.25*ez(u/d),540,1060); flou(c,t,hx("0E0C1E"),hx("2A2440")); [lampe_(c,110+j*215,760+r*430,1.3,0,None,t) for r in range(3) for j in range(5)]; fig(c,540,2130,2.0,GUS,(-60,-150),(60,-150),eyes='O',brow=1.1,mouth='m',look=(.3,.2),t=t); glow(c,980,1050,900,(1,.70,.30),.85)
    def sien(c,u,d,t): c.save(); cam(c,1.0+.32*ez(u/d),540,1070); gl(c,t,[("Gus","la boulangerie")],0); c.restore()
    AMB[:]=[('vent',0,T(2),.5),('feu',T(2),mt(2,"escalier"),.5),('vent',T(5)+1.5,T(6),.4),('tic',mt(6,"assiette")-.8,T(7),.9),('vent',T(9),T(10),.7),('coeur',mt(11,"allumer")-.3,T(12),.0001)]; FX.extend([(mt(1,"lampe")-.25,'clo'),(T(2)+.3,'porte'),(mt(4,"quand"),'page'),(T(5)-.05,'clo'),(T(6)-.2,'toc'),(mt(7,"pain"),'clo'),(mt(10,"éteinte")-.3,'clac'),(mt(11,"allumer")-.4,'myst'),(T(12)-.1,'clac')]); MUS.update(style='tendre',creux=[(mt(6,"derrière")-.2,T(7),.04)]); creux(T(11)-.1)
    return [(0,a),(mt(1,"seul")-.55,seul),(T(2)-.1,pousse),(mt(2,"derrière")-.15,porte_),(mt(2,"escalier")-.4,esc),(T(3)-.1,salle_),(mt(3,"adresse")-.6,adr),(T(4)-.1,mur),(T(5)-.1,une),(mt(5,"marcel")-.35,marn),(mt(5,"drôle")-.55,drole),(T(6)-.1,ouvre),(mt(6,"derrière")-.3,table1),(T(7)-.1,gp(GUSV,'o',1.0,'m',(.4,.1),1,sn=0,fd=("3A3A5E","8A6A78"))),(mt(7,"pain")-.9,pai),(T(7,1)-.35,msur),(T(8)-.1+.75,mange),(mt(8,"gus")-.5,blag),(mt(8,"elles")-.1,mauv),(T(9)-.1,leca),(mt(9,"pense")-.15,lecb),(T(10)-.1,etei),(T(11)-.1,fond),(mt(11,"approché")-.35,appr),(T(12)-.1,sus(1,1.04,sien,.12)),(T(13)-.1,suite(lambda c,u,d,t:(c.translate(0,-260),sien(c,u,d,t))))]
