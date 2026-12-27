def sus(z0,z1,f,dk=.45):
    """plan de suspense : zoom lent et lumière qui baisse"""
    def g(c,u,d,t):
        c.save(); k=ez(u/d); c.translate(540,960); c.scale(z0+(z1-z0)*k,z0+(z1-z0)*k); c.translate(-540,-960); f(c,u,d,t); c.restore(); teinte(c,(1-dk*k,1-dk*k,1-dk*.7*k))
    return g
def suite(f):
    """dernier plan : image figée dans le noir, « La suite sur mon compte »"""
    def g(c,u,d,t):
        c.save(); z=1.06+.05*u; c.translate(540,960); c.scale(z,z); c.translate(-540,-960); f(c,99,100,t); c.restore(); q=ez(u/.35); teinte(c,(1-.72*q,1-.72*q,1-.66*q)); c.save(); e=1+.03*sin(t*6); c.translate(540,1190); c.scale(e,e); box(c,-450,-92,900,170,hx("E0602A"),85,q); txt(c,"La suite sur mon compte",0,20,62,(1,1,1),a=q); c.restore()
    return g
def creux(a): MUS['creux'].append((a,DUR+2,.012)); AMB.append(('drone',a,DUR+1,1)); AMB.append(('coeur',a+.6,DUR,1))
def page(L,tit=None,rat=''):
    def f(c,u,d,t):
        cam(c,1.02+.08*u/d); gv(c,-200,2200,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); [ln(c,[(-100,y),(1200,y+30)],7,hx("4A322A"),.6) for y in range(100,2000,230)]
        c.save(); c.translate(540,900); c.rotate(-.03); papier(c,860,1060); 
        c.save(); c.translate(-430,-530); [el(c,0,60+i*94,15,15,hx("4A322A")) for i in range(11)]; c.restore()
        ecrit(c,L,-230,74,k=u/min(d*.7,1.5),pas=104)
        if rat=='rire': 
            c.translate(0,230); pain(c,0,40,2.4,0,.1); [ln(c,[(q*cos(a),-60+q*sin(a)) for q in(170,215)],9,hx("C9573F")) for a in(-2.5,-1.9,-1.25,-.6)]
        elif rat=='brule':
            c.translate(0,250); el(c,0,-50,150,78,hx("2E2220")); [cu(c,[(X+12*sin(t*2+X),-150-j*2),(X-14,-210),(X+16,-280)],11,hx("7A6A66"),.6) for j,X in enumerate((-70,0,70))]
        elif rat=='coeur': c.translate(0,330); s_=1+.06*sin(t*6); c.scale(s_,s_); sh(c,[(0,70),(-90,-10),(-70,-70),(-22,-66),(0,-34),(22,-66),(70,-70),(90,-10)],hx("D2553F"))
        c.restore(); teinte(c,(1,.90,.78)); glow(c,820,420,900,(1,.7,.35),.28)
    return f
def s37():
    def a(c,u,d,t):
        k=ez(u/d); cam(c,1.1+.35*k,560,1130); interieur(c,t,1); box(c,250,930,300,560,hx("4A2F2A"),10); o=ez((u-1.0)/1.2); box(c,266,946,268,544,hx("150F18")); w=268*(1-.62*o); c.move_to(266,946); c.line_to(266+w,946-20*o); c.line_to(266+w,1490+26*o); c.line_to(266,1490); c.close_path(); src(c,hx("8A5A3E")); c.fill(); el(c,266+w-28,1230,11,11,hx("E3AE3E"))
        glow(c,440,1220,260,(1,.75,.4),.3*o); [sh(c,[(x-95,1560),(x-104,1330),(x-60,1240),(x+60,1240),(x+104,1330),(x+95,1560)],hx("E6D3B0")) or box(c,x-62,1262,124,18,hx("B5503C"),6) for x in(120+(-90*o),640+60*o)]
        fig(c,790,1650,1.12,GUS,(-120-40*o,-240),(80,-170),tilt=-.05,eyes='O' if o>.4 else 'o',brow=.4,mouth='o' if o>.4 else 'm',look=(-.9,0),t=t); teinte(c,(.86,.76,.78)); glow(c,800,1150,700,(1,.55,.2),.22)
    def b(c,u,d,t): cam(c,1+.07*u/d); flou(c,t,hx("4A3038"),hx("8A5A48")); fig(c,540,2170,2.35,GUS,(-60,-150),(60,-330 if u>.4 else -150),tilt=.06,eyes='O',brow=.5,mouth='t',look=(-.4,-.1),t=t); glow(c,100,800,800,(1,.6,.3),.35)
    def cc(c,u,d,t):
        cam(c,1.3-.22*ez(u/d),540,1080); atelier(c,t); lanterne(c,330,1010); c.save(); c.translate(620,1186); box(c,-150,-44,300,44,hx("7A2E2E"),8); box(c,-142,-38,284,28,hx("F3E4C0"),4); c.restore(); box(c,820,1090,40,100,hx("4E6A6A"),8); [ln(c,[(840,1096),(840+q,1010)],8,hx("C9A46A")) for q in(-22,4,28)]
        k=ez((u-1.0)/.8); fig(c,820-60*k,1690,1.2,GUS,(-118,-222),(100,-190),eyes='O',brow=.3,mouth='o',look=(-.7,.2),t=t); teinte(c,(.66,.56,.62)); glow(c,330,1010,760,(1,.68,.3),.75); poudre(c,t,40,.8)
    def e(c,u,d,t):
        cam(c,1.0+.05*u/d); gv(c,-200,2200,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); k=ez(u/(d*.8)); 
        for i in range(12): q=cl((u-i*.10)/.3); a_=(-1)**i*.05*i; c.save(); c.translate(540+(1-q)*900*(-1)**i,900-i*4); c.rotate(a_*q); papier(c,760,960); ecrit(c,[("trop salé","pas cuit","tombé par terre","oublié au four","immangeable","encore raté")[i%6]],-60,84,hx("A83E3A"),1); c.restore() if q>0 or 1 else 0
        c.save(); c.translate(540,430); box(c,-190,-90,380,150,hx("D2553F"),30); txt(c,str(int(312*k)),0,28,130,(1,1,1)); c.restore(); teinte(c,(1,.90,.78))
    def g(c,u,d,t):
        cam(c,1.05+.10*ez(u/d),540,1000); flou(c,t,hx("5A4650"),hx("A87A5A")); c.save(); c.translate(540,880); c.rotate(.02*sin(t)); box(c,-400,-440,800,880,hx("5E3A2A"),16); box(c,-360,-400,720,800,hx("EBD5A6"),6); c.rectangle(-360,-400,720,800); c.clip(); gv(c,-400,400,[(0,hx("F3E2BC")),(1,hx("D9B983"))]); fig(c,0,640,1.72,GP,(-52,-232),(52,-232),eyes='^',brow=.2,mouth='s',t=t,look=(0,0)); pain(c,0,250,1.9,0); c.restore(); teinte(c,(1,.88,.74)); glow(c,800,300,800,(1,.75,.4),.2)
    def h(c,u,d,t):
        cam(c,1.35-.3*ez(u/d),540,1050); atelier(c,t); lanterne(c,540,820); fig(c,300,1680,1.12,GP,(-90,-160),(120,-250),eyes='^',brow=.2,mouth='s',look=(.7,0),t=t) if u>d*.35 else None; fig(c,780,1680,1.16,GUS,(-100,-250),(80,-170),eyes='L',brow=.9,mouth='s',look=(-.8,0),t=t+1); teinte(c,(.66,.56,.62)); glow(c,540,820,900,(1,.68,.3),.8); poudre(c,t,40,.8)
    def i(c,u,d,t):
        k=mt(11,"billet")-T(10)-.3; d=T(12)-T(10); u=t-T(10); cam(c,1.02+.08*u/d); gv(c,-200,2200,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); c.save(); c.translate(540,880); papier(c,860,1060); P=[(-20,-530)]+[(-20+34*(-1)**j*rn(j,3),-530+j*88) for j in range(1,12)]+[(-20,530),(430,530),(430,-530)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); src(c,hx("4A322A")); c.fill()
        q=ez((u-k)/.5); c.translate(120,60-900*(1-q)); c.rotate(-.14); rr(c,-340,-150,680,300,18); src(c,hx("F2B93B")); c.fill(); ln(c,[(180,-140),(180,140)],5,hx("A8741E")); txt(c,"BILLET DE TRAIN",-78,-70,52,hx("5E3A0C")); txt(c,"CE SOIR  23 h 47",-78,20,58,hx("A83E3A")); txt(c,"Voyageur : GUS",-78,96,42,hx("5E3A0C")); c.restore(); teinte(c,(1,.90,.78)); glow(c,640,900,800,(1,.7,.35),.3*q)
    AMB[:]=[('feu',0,T(3),1)]; FX.extend([(T(1)+1.0,'porte'),(T(4)-.1,'page'),(T(5)-.1,'page'),(T(6)-.05,'page'),(T(7)-.1,'page'),(T(9),'clo'),(mt(11,"billet")-.3,'myst')]); creux(T(10)-.1)
    def mort(c,u,d,t):
        cam(c,1.0+.5*ez(u/d),540,880); gv(c,-200,2200,[(0,hx('4A3430')),(1,hx('2A1C1E'))]); [ln(c,[(x,-300),(x,2200)],6,hx('3A2824'),.6) for x in range(-100,1300,150)]; c.save(); c.translate(540,880); box(c,-330,-400,660,800,hx('5E3A2A'),16); box(c,-296,-366,592,732,hx('EBD5A6'),6); c.rectangle(-296,-366,592,732); c.clip(); gv(c,-400,400,[(0,hx('F3E2BC')),(1,hx('D9B983'))]); fig(c,0,600,1.5,GP,(-52,-232),(52,-232),eyes='o',brow=.2,mouth='s',t=1.0,look=(0,0)); c.restore(); c.save(); c.translate(540,880); c.move_to(-296,-200); c.line_to(-130,-366); c.line_to(-60,-366); c.line_to(-296,-130); c.close_path(); src(c,hx('1C1418')); c.fill(); c.restore(); f_=.75+.25*sin(t*9)*sin(t*5.3); teinte(c,(.62,.54,.62)); glow(c,540,620,760,(1,.66,.3),.4*f_)
    return [(0,a),(T(2)-.1,b),(T(3)-.1,cc),(T(4)-.1,page(["Pain trop dur,","la cliente a ri."],rat='rire')),(T(5)-.1,page(["Pain brûlé,","j'ai pleuré."],rat='brule')),(T(6)-.1,e),(T(7)-.1,page(["Ce matin,","quelqu'un est revenu","en acheter","un deuxième."],rat='coeur')),(T(8)-.1,g),(T(9)-.1,h),(T(10)-.1,sus(1,1.12,i,.25)),(T(12)-.1,sus(1,1.06,mort,.3)),(T(13)-.1,suite(mort))]
def s38():
    def a(c,u,d,t):
        cam(c,1.05+.1*ez(u/d),520,1050); quai(c,t,"DÉPART"); train(c,1330-90*0,1470,1,1.0); fig(c,360,1640,1.05,GUSV,(-90,-160),(60,-300),eyes='o',brow=.4,mouth='m',look=(.5,.6),t=t,obj=(1,lambda c:(box(c,-60,-70,130,64,hx("F2B93B"),6),ln(c,[(36,-66),(36,-10)],3,hx("A8741E"))))); neige(c,t,80,140); teinte(c,(.62,.66,.94)); glow(c,900,1200,800,(1,.7,.35),.5)
    def b(c,u,d,t):
        s=mt(2,"arrêté")-T(2); v=1-ez((u-s+.6)/1.2); x=560+900*0; cam(c,1.0+.12*ez(u/d),540,1100); champs(c,1e2+min(t-T(2),s)*1.0,420); train(c,1180-260*(1-ez(u/(s+.4))),1470,1,.72); gv(c,1445,2300,[(0,hx("C3CDEC")),(1,hx("8792C2"))]); neige(c,t,130,220+420*v,(3,10)); teinte(c,(.58,.62,.92)); glow(c,540,1330,620,(1,.7,.3),.45)
    def gens(c,t,m,q=0,obj=None):
        for i,(p,x) in enumerate(((FEMME,215),(GARS,850))): banc(c,x,1560,400); fig(c,x,1580,1.02,p,(-80,-190) if m!='r' else (-40,-230),(80,-190) if m!='r' else (40,-230),assis=1,eyes={'r':'s','c':'^','n':'o'}[m],brow={'r':-1.3,'c':.3,'n':.3}[m],mouth={'r':'t','c':'S','n':'s'}[m],look=((.4,.1),(-.4,.1))[i],tilt=(.05*sin(t*5+i) if m=='c' else 0),t=t+i,obj=obj[i] if obj else None)
    def cc(c,u,d,t):
        e=mt(3,"lumière")-T(3); n=ez((u-e-.5)/.25); cam(c,1.05+.04*u,540,1100); wagon(c,t,1,0); gens(c,t,'r'); fig(c,540,1760,1.15,GUSV,(-90,-160),(90,-160),eyes='o',brow=.8,mouth='t',look=(.7*sin(u*1.6),0),t=t); horloge(c,540,120,80,1+cl(u/e)*1.0); teinte(c,mix((1,.92,.84),(.26,.30,.56),n)); glow(c,540,420,900,(1,.75,.4),.35*(1-n)); glow(c,540,700,700,(.45,.55,1),.35*n)
    def cro(c): pain(c,10,6,.95,2)
    def dd(c,u,d,t):
        cam(c,1.12+.06*u/d,540,1150); wagon(c,t,0,0); q=ez((u-1.2)/.6); gens(c,t,'n',obj=[(1,cro),(0,cro)] if u>2.2 else None); fig(c,540,1760,1.2,GUSV,(-120-40*q,-240),(120+40*q,-240),eyes='^',brow=.4,mouth='s',t=t,obj=(0 if int(u*1.2)%2 else 1,cro) if u<2.2 else None); teinte(c,(.62,.60,.80)); glow(c,540,1330,760,(1,.68,.32),.55)
    def ther(c): box(c,-24,-120,48,130,hx("D2553F"),12); box(c,-26,-150,52,40,hx("E8ECF4"),8); [cu(c,[(X+8*sin(cT[0]*3+X),-170),(X-12,-215),(X+10,-260)],8,(1,1,1),.55) for X in(-8,14)]
    cT=[0]
    def e(c,u,d,t):
        cT[0]=t; g_=u>mt(5,"garçon")-T(5)-.15
        cam(c,1+.05*u); flou(c,t,hx("4A2A38"),hx("8A5044"))
        if not g_: fig(c,540,1980,1.95,FEMME,(-60,-200),(70,-250),eyes='^',mouth='S',brow=.3,t=t,obj=(1,ther))
        else: fig(c,540,1980,1.95,GARS,(-150,-190),(40+14*sin(t*9),-205),eyes='^',mouth='s',brow=.3,t=t,tilt=.05*sin(t*5),av=''); c.save(); c.translate(560,1590); c.scale(2.1,2.1); guitare(c); c.restore(); el(c,600+26*sin(t*9),1590+18*sin(t*9),44,40,PEAU); el(c,850,1340,42,40,PEAU)
        glow(c,540,700,900,(1,.65,.3),.4)
    def f(c,u,d,t):
        cam(c,1.0+.10*ez(u/d),540,1120); wagon(c,t,0,0); gens(c,t,'c'); b_=10*abs(sin(t*5)); fig(c,540,1760-b_,1.18,GUSV,(-150,-420+30*sin(t*5)),(150,-420-30*sin(t*5)),eyes='^',mouth='S',brow=.3,tilt=.06*sin(t*5),t=t); teinte(c,(.78,.68,.78)); glow(c,540,1200,950,(1,.66,.3),.62)
        for i in range(6): q=(t*.35+i/6)%1; txt(c,"♪♫"[i%2],140+i*160+30*sin(t*2+i),1000-520*q,90,hx("FFE3A0"),font="DejaVu Sans",a=.9*sin(pi*q))
    def g(c,u,d,t): cam(c,1.05+.05*u/d,540,1120); wagon(c,t,1,520*ez(u/1.4)); gens(c,t,'n'); fig(c,540,1760,1.15,GUSV,(-90,-170),(90,-170),eyes='s',brow=.8,mouth='s',look=(0,.2),t=t); teinte(c,(1,.92,.84)); glow(c,540,420,900,(1,.75,.4),.35)
    def h(c,u,d,t): cam(c,1.25-.2*ez(u/d),540,1050); champs(c,t,160,.35*ez(u/d)); train(c,700+30*t%1+60*u,1330,1,.5); neige(c,t,90,130); teinte(c,mix((.6,.64,.94),(.9,.86,1),ez(u/d))); glow(c,500,1240,520,(1,.7,.3),.5)
    def i(c,u,d,t):
        cam(c,1.0+.45*ez((u-.6)/(d-.6)),700,1130); quai(c,t); fig(c,790,1590,.98,VIEUX,(-46,-215),(46,-215),eyes='s',mouth='m',look=(-.4,0),t=t); c.save(); c.translate(790,1395); box(c,-120,-62,240,130,hx("E9D9A6"),6); txt(c,"GUS",0,34,86,hx("5E3A0C")); c.restore(); fig(c,250,1700,1.12,GUSV,(-90,-160),(90,-160),eyes='O',brow=.6,mouth='o',look=(.9,0),t=t); neige(c,t,90,130); teinte(c,(.62,.66,.94)); glow(c,790,900,620,(1,.72,.34),.6)
    s=mt(2,"arrêté"); AMB[:]=[('vent',0,T(3),1),('train',T(2)-.1,s,1),('vent',T(3),T(7),.5),('train',T(7),T(8)+2,.9),('vent',T(9),DUR,1)]; FX.extend([(s-.5,'frein'),(mt(3,"lumière")+.4,'clac'),(mt(5,"garçon"),'guit'),(T(10)+.5,'myst')]); MUS.update(creux=[(T(3),T(4),.05)]); creux(T(9)-.1)
    def vide(c,u,d,t): cam(c,1.3-.22*ez(u/d),420,1180); quai(c,t); fig(c,330-60*(1-ez(u/1.6)),1660,1.05,GUSV,(-90,-170),(90,-170),eyes='o',brow=.9,mouth='m',look=(.8*sin(u*1.5),0),t=t,pas=t*6 if u<1.6 else None); neige(c,t,100,150); teinte(c,(.50,.54,.86)); glow(c,540,860,620,(1,.72,.34),.35)
    return [(0,a),(T(2)-.1,b),(T(3)-.1,cc),(T(4)-.1,dd),(T(5)-.1,e),(T(6)-.1,f),(T(7)-.1,g),(T(8)-.1,h),(T(9)-.1,vide),(T(10)-.1,sus(1,1.1,i,.2)),(T(11)-.1,suite(i))]
def s39():
    def panc(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); box(c,-120,-62,240,130,hx("E9D9A6"),6); [el(c,-90+60*i,-40+80*rn(i,2),16,10,hx("C9AE6A"),.6) for i in range(4)]; txt(c,"GUS",0,34,86,hx("5E3A0C")); c.restore()
    def a(c,u,d,t): cam(c,1.05+.3*ez(u/d),620,1120); quai(c,t); fig(c,620,1600,1.1,VIEUX,(-54,-215),(54,-215),eyes='o',mouth='m',brow=.6,look=(-.4,0),t=t); panc(c,620,1385,1.1); neige(c,t,90,130); teinte(c,(.62,.66,.94)); glow(c,620,860,700,(1,.72,.34),.62)
    def gros(p,eyes,brow,m,look,cote=1,tilt=0,obj=None,hr=(60,-150)):
        def f(c,u,d,t): cam(c,1+.07*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); fig(c,540,2160,2.3,p,(-60,-150),hr,tilt=tilt+.03*sin(t*1.6),eyes=eyes,brow=brow,mouth=m,look=look,t=t,obj=obj); neige(c,t,12,190,(9,17),.8,3); teinte(c,(.88,.86,1)); glow(c,540+460*cote,700,800,(1,.7,.4),.42)
        return f
    def d2(c,u,d,t):
        cam(c,1.05+.06*u/d,540,1100); quai(c,t); fig(c,300,1640,1.1,GUSV,(-90,-160),(90,-210),eyes='o',brow=1,mouth='p',look=(.8,0),t=t); fig(c,780,1640,1.1,VIEUX,(-54,-190),(54,-190),eyes='s',mouth='m',brow=.8,look=(-.8,0),t=t+1); neige(c,t,90,130); teinte(c,(.62,.66,.94)); glow(c,540,860,760,(1,.72,.34),.6)
    def saisons(c,u,d,t):
        n=int(u/d*7.99); cam(c,1.12,540,1130); quai(c,t); fig(c,620,1600,1.05,VIEUX,(-54,-215),(54,-215),eyes='o' if n<4 else 's',mouth='m',look=(-.5+.3*(n%2),0),t=t); panc(c,620,1390,1.05); m=n%4
        if m==0: neige(c,t,110,160)
        elif m==1: [el(c,(rn(i,1)*1180+t*60)%1180-50,(rn(i,2)*1500+t*150)%1500,9,6,hx("F3A6C0"),.9,t*2+i) for i in range(50)]
        elif m==3: [el(c,(rn(i,1)*1180+t*90)%1180-50,(rn(i,2)*1500+t*220)%1500,14,8,hx("D9762E"),.9,t*3+i) for i in range(50)]
        teinte(c,((.62,.66,.94),(.80,.74,.94),(.92,.80,.80),(.90,.70,.66))[m]); glow(c,620,860,760,(1,.72,.34),.55); c.save(); c.identity_matrix(); q=1+4*n if n<7 else 30; box(c,380,300,320,120,hx("20233C"),26,.85); txt(c,f"{q} an{'s' if q>1 else ''}",540,386,78,hx("FFE3A0")); c.restore()
    def souv(c,u,d,t):
        cam(c,1.05+.1*ez(u/d),540,1130); rue(c,t,.9,.15); q=ez((u-1.0)/.7); fig(c,330,1600,.98,{**VIEUX,'ech':None},(-40,-220),(40+70*q,-220),eyes='L' if q<.6 else '^',brow=1.5 if q<.6 else .5,mouth='t' if q<.6 else 's',look=(.8,-.1),t=t); fig(c,740,1600,1.05,GP,(-60-100*q,-210-30*q),(90,-170),eyes='^',brow=.2,mouth='s',look=(-.8,.1),t=t,obj=(0,lambda c:pain(c,0,8,1.2,0))); neige(c,t,70,130); teinte(c,(1,.80,.60)); glow(c,560,1230,800,(1,.62,.26),.45)
    def lien(c,u,d,t):
        cam(c,1+.06*u/d); k=ez((u-d*.45)/.5); flou(c,t,mix(hx("8A5A3E"),hx("151C44"),k),mix(hx("D9A46A"),hx("4B5596"),k)); 
        c.save(); c.translate(540,1000); s_=2.6+.1*sin(t*2); el(c,0,-20,330,330,(1,.8,.4),.12); c.scale(s_,s_); pain(c,0,30,1.7,0); c.restore(); [cu(c,[(X+20*sin(t*2+X),700),(X-26,600),(X+26,500)],16,(1,1,1),.4) for X in(440,540,640)]; neige(c,t,60,120,a=.8*k); glow(c,540,960,700,(1,.65,.25),.5)
    def lum(c,u,d,t): cam(c,1.5-.42*ez(u/d),540,1150); quai(c,t); fig(c,620,1600,1.05,VIEUX,(-54,-200),(54,-200),eyes='^',mouth='s',look=(-.6,0),t=t); fig(c,330,1620,1.05,GUSV,(-80,-170),(80,-170),eyes='L',brow=1,mouth='s',look=(.7,0),t=t); neige(c,t,90,110); teinte(c,(.80,.76,.96)); glow(c,470,1060,900,(1,.68,.32),.7)
    def bt(c,u,d,t): k=mt(9,"boîte")-T(9)-.4; q=ez((u-k)/.6); cam(c,1.05+.35*q,540,1250); quai(c,t); fig(c,800,1640,1.12,VIEUX,(-90-70*q,-230),(60,-180),eyes='s',brow=-.4,mouth='p',look=(-.8,.1),t=t,obj=(0,lambda c:(c.translate(-30,20),boite(c,1.0))) if u>k else None); fig(c,300,1640,1.1,GUSV,(-90,-160),(90+10*q,-200),eyes='o' if q<.5 else 'O',brow=.5,mouth='m',look=(.8,.1),t=t); neige(c,t,90,130); teinte(c,(.66,.68,.94)); glow(c,560,1330,560,(1,.72,.34),.55)
    def bg(c,u,d,t): cam(c,1+.09*u/d); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8); c.save(); c.translate(540,1230+10*sin(t*2)); boite(c,3.2); c.restore(); [el(c,x,1120,70,60,PEAU) for x in(236,846)]; teinte(c,(.92,.88,1)); glow(c,540,960,620,(1,.75,.35),.55)
    AMB[:]=[('vent',0,T(6),1),('vent',T(6),T(7),.4),('vent',T(8),DUR,1),('tic',mt(4,"viens")-.2,T(5),1)]; FX.extend([(T(6),'clo'),(mt(9,"boîte")-.4,'myst'),(mt(10,'quai')-.35,'clac')]); MUS.update(creux=[(T(3),T(4,.5),.04)]); creux(T(10)-.1)
    def baisse(c,u,d,t): cam(c,1.02+.12*ez(u/d)); flou(c,t,hx('151C44'),hx('4B5596')); neige(c,t,50,120,(4,9),.8); k=ez((mt(10,'relevé')-.2-t)/-.4); fig(c,540,2160,2.3,GUSV,(-52,-205),(52,-205),eyes='s' if k<.5 else 'O',brow=.7,mouth='m' if k<.5 else 'o',look=(0,.9*(1-k)),t=t); c.save(); c.translate(540,1790); boite(c,1.8); c.restore(); teinte(c,(.80,.78,.98)); glow(c,1000,700,800,(1,.7,.4),.35)
    def disp(c,u,d,t): cam(c,1.05,540,1100); quai(c,t); fig(c,300,1640,1.1,GUSV,(-70,-190),(90,-190),eyes='O',brow=1,mouth='o',look=(.9*cos(u*1.3),0),t=t); c.save(); c.translate(230,1640); c.restore(); neige(c,t,110,150); teinte(c,(.48,.52,.84)); f_=1 if sin(t*13)*sin(t*7)>-.55 else .3; glow(c,700,860,620,(1,.72,.34),.5*f_)
    def neig(c,u,d,t):
        gv(c,-200,2200,[(0,hx('5B67A6')),(.25,hx('9BA8DA')),(1,hx('C9D3F0'))]); [el(c,140+200*i,560+rn(i,3)*900,170,26,hx('B4C0E6'),.6) for i in range(5)]; [(el(c,250+s*46,1690-j*0+s*30,34,54,hx('7C89BE')),el(c,250+s*46,1770+s*30,26,24,hx('7C89BE'))) for j in(0,) for s in(-1,1)]; c.save(); c.translate(700,825); c.scale(1,.42); c.rotate(.1); c.set_dash([26,22]); c.arc(0,0,330,0,2*pi); c.set_line_width(9); src(c,(1,1,1),.55*ez((u-.5)/.6)); c.stroke(); c.set_dash([]); c.restore(); c.save(); c.translate(700,820); c.rotate(-.16); panc(c,0,0,1.5); c.restore(); neige(c,t,110,170,(3,10)); teinte(c,(.62,.66,.96)); glow(c,900,300,800,(1,.72,.34),.35)
    return [(0,a),(T(2)-.1,gros(VIEUX,'o',.4,'p',(-.4,0))),(T(3)-.1,d2),(T(4)-.1,gros(VIEUX,'L',1.1,'p',(-.3,.1),tilt=.05)),(mt(4,"viens")-.15,saisons),(T(5)-.1,gros(GUSV,'L',1.2,'p',(.4,0),-1)),(T(6)-.1,souv),(T(7)-.1,lien),(mt(7,"lui")-.15,gros(VIEUX,'^',.6,'s',(-.3,0))),(T(8)-.1,lum),(T(9)-.1,bt),(mt(9,"surtout")-.1,bg),(T(10)-.1,baisse),(mt(10,"quai")-.35,sus(1,1.12,disp,.15)),(T(11)-.1,sus(1.0,1.18,neig,.25)),(T(12)-.1,suite(neig))]
def s40():
    V={**GUSV}
    def a(c,u,d,t): cam(c,1.0+.14*ez(u/d),540,1200); mer(c,t,.85); fig(c,540,1720,1.1,V,(-50,-205),(50,-205),eyes='o',brow=.4,mouth='m',look=(0,.6),t=t,av=''); c.save(); c.translate(540,1520); boite(c,1.1,ez((u-1)/.5)); c.restore(); [el(c,x,1494,28,26,PEAU) for x in(446,634)]; teinte(c,(1,.90,.88)); glow(c,540,1080,700,(1,.7,.4),.35)
    def b(c,u,d,t):
        cam(c,1.02+.08*u/d); flou(c,t,hx("7A5A78"),hx("E9A98C")); q=ez((u-.3)/.7); c.save(); c.translate(540,1330); boite(c,3.0,1); c.restore(); c.save(); c.translate(540,1080-160*q); c.rotate(-.06+.02*sin(t*2)); lettre(c,2.1); c.restore(); box(c,290,1150,500,190,hx("7F98A8"),20); box(c,505,1130,70,70,hx("E3AE3E"),12); glow(c,540,900,560,(1,.8,.45),.3*q)
    def freres(c,u,d,t):
        k=mt(3,"vélo")-T(3)-.3; m=ez((u-k)/.4); cam(c,1.05+.06*u/d,540,1130)
        gv(c,-200,1480,[(0,hx("8FB8D8")),(1,hx("F6E3B8"))]); [maison(c,x,240,420+60*(i%2),i,1480,toit=1) for i,x in enumerate((-120,140,720,970))]; gv(c,1480,2300,[(0,hx("B9C98A")),(1,hx("7E9A66"))])
        J=dict(bas=hx("4A4660"),chau=hx("2A2226"),peau=PEAU,coupe=1); fig(c,290-60*m,1640,1.0,{**J,'haut':hx("6E8A6A"),'chev':hx("6B4A38"),'moust':1},(-90,-170) if m<.5 else (-60,-250),(100+20*m,-250) if m<.5 else (60,-250),eyes='s',brow=-1.4,mouth='p' if m<.5 else 't',look=(.8-1.6*m,0),t=t); fig(c,790+60*m,1640,1.0,{**J,'haut':hx("A8743E"),'chev':hx("3A2A26")},(-100-20*m,-250) if m<.5 else (-60,-250),(90,-170) if m<.5 else (60,-250),eyes='s',brow=-1.4,mouth='p' if m<.5 else 't',look=(-.8+1.6*m,0),t=t+1.3)
        c.save(); c.translate(540,1640); [((c.arc(x,-90,84,0,2*pi),c.set_line_width(13),src(c,hx("2A2A3A")),c.stroke()),[ln(c,[(x,-90),(x+80*cos(a_),-90+80*sin(a_))],3,hx("6A6A7A")) for a_ in(0,1.05,2.1,3.14,4.2,5.2)]) for x in(-130,130)]; ln(c,[(-130,-90),(-60,-230),(76,-230),(0,-90),(-130,-90)],15,hx("D2553F")); ln(c,[(130,-90),(70,-270),(120,-290)],15,hx("D2553F")); ln(c,[(0,-90),(-74,-262)],15,hx("D2553F")); box(c,-112,-282,78,22,hx("2A2A3A"),10); c.restore(); teinte(c,(1,.88,.70))
    def bd(c,u,d,t):
        cam(c,1.02+.09*u/d); flou(c,t,hx("7A5A78"),hx("E9A98C")); c.save(); c.translate(540,870); c.rotate(.03); papier(c,860,980); ecrit(c,["J'attends que tu fasses","le premier pas."],-250,68,k=(u-mt(4,"attends")+T(4))/1.3,pas=96); ecrit(c,["Et je crois que toi aussi,","tu attends."],60,68,k=(u-mt(4,"crois")+T(4)+.2)/1.3,pas=96); c.restore(); [el(c,x,1330,70,56,PEAU) for x in(150,930)]; teinte(c,(1,.94,.90))
    def deux(c,u,d,t):
        k=u/d; 
        for i in(0,1):
            c.save(); c.rectangle(548*i,-300,532,2600); c.clip(); X=266+548*i; gv(c,-200,1500,[(0,hx(("3E3A66","5A3A4E")[i])),(1,hx(("5E5A8A","8A5A66")[i]))]); box(c,X-120,560,240,300,hx("2C2A48"),12); box(c,X-104,576,208,268,mix(hx("1A2350"),hx("8FB8D8"),.5+.5*sin(k*20)),6); ln(c,[(X,576),(X,844)],8,hx("2C2A48")); gv(c,1480,2300,[(0,hx("4A3444")),(1,hx("2C2030"))])
            ch=mix(hx(("6B4A38","3A2A26")[i]),hx("EDEBE8"),ez(k*1.2)); fig(c,X,1640,1.0,dict(haut=hx(("6E8A6A","A8743E")[i]),bas=hx("4A4660"),chau=hx("2A2226"),peau=PEAU,chev=ch,moust=1-i,barbe=0),(-60,-190),(60,-190),eyes='s',brow=1.3,mouth='t',look=((.8,-.8)[i],.2),t=t+i); c.save(); c.translate(X,1140); box(c,-52,-26,104,52,hx("20233C"),20); [ln(c,[(-60,-22),(60,-22)],22,hx("20233C"))]; [el(c,s*58,-14,24,22,hx("20233C")) for s in(-1,1)]; c.restore(); c.restore()
        box(c,532,-300,16,2600,hx("F6E8C8")); teinte(c,(.86,.80,.94)); box(c,370,300,340,130,hx("D2553F"),28); txt(c,f"{int(1+39*ez(k*1.15))} ans",540,392,84,(1,1,1))
    def te(c,u,d,t):
        s=mt(6,"sœur")-T(6)-.8; cam(c,1+.07*u/d); flou(c,t,hx("7A5A78"),hx("E9A98C")); fig(c,540,2170,2.3,V,(-60,-150),(70,-205),eyes='L',brow=1.2,mouth='t',look=(.2,.7),t=t); 
        if u>s: q=ez((u-s)/.4); c.save(); c.translate(540,1810-880*q); box(c,-250,-420,500,900,hx("20233C"),60); box(c,-224,-392,448,844,hx("F6F2FA"),40); el(c,0,-150,120,120,hx("D9CDEB")); c.save(); el(c,0,-150,118,118,hx("D9CDEB")); c.arc(0,-150,118,0,2*pi); c.clip(); fig(c,0,235,.86,SOEUR,eyes='^',mouth='s',t=t); c.restore(); txt(c,"Ma sœur",0,50,62,hx("3B3150")); txt(c,"dernier appel : il y a 6 ans",0,110,29,hx("8A7F9E"),bold=0); el(c,0,270,78,78,hx("3FAE6A")); txt(c,"Appeler",0,286,34,(1,1,1)); c.restore()
    def split(c,u,d,t,rep=0,inq=0):
        for i in(0,1):
            y0,h=(-300,1180) if i==0 else (888,1400); c.save(); c.rectangle(-300,y0,1700,h); c.clip()
            if i==0: c.save(); c.translate(0,-420); mer(c,t,.9); c.restore(); fig(c,540,1240,1.55,V,(-70,-160),(92,-405),eyes='^' if rep else 'L',brow=1,mouth='S' if rep else 'm',look=(.2,0),t=t,obj=(1,tel))
            else: gv(c,888,2200,[(0,hx("8A6AA0")),(1,hx("5A4478"))]); box(c,120,980,250,300,hx("F6E8C8"),10); box(c,140,1000,210,260,hx("BFA0C8"),6); lanterne(c,900,1130); fig(c,540,1950,1.5,SOEUR,(-92,-405),(70,-160),eyes=('O' if inq>1 else 'o') if inq else ('L' if u<1.4 and not rep else '^'),brow=1,mouth='p' if inq<2 else 'm',look=(-.2,0),t=t+1,obj=(0,tel)); box(c,-300,1690,1700,700,hx('4A3458')); box(c,-300,1690,1700,26,hx('6E4F80'))
            c.restore()
        box(c,-300,876,1700,16,(1,.96,.88)); glow(c,900,1130,420,(1,.7,.35),.3)
    def app(c,u,d,t): cam(c,1+.03*u); split(c,u,d,t)
    def pas(c,u,d,t): cam(c,1.05+.08*ez(u/d),540,1250); mer(c,t,1); fig(c,300+360*ez(u/d),1720,1.0,V,(-90,-170),(90,-170),eyes='^',brow=.2,mouth='s',look=(.5,0),t=t,pas=t*5); [el(c,300+j*62,1716+16*(j%2),20,10,hx("B99A72")) for j in range(int(5.8*ez(u/d)))]; teinte(c,(1,.94,.90)); glow(c,540,1080,800,(1,.72,.4),.35)
    def lum0(c,u,d,t): cam(c,1.1+.03*u,540,1300); split(c,u,d,t,0,1)
    def lum1(c,u,d,t): cam(c,1.0+.25*ez(u/d),540,560); split(c,u,d,t,0,2)
    def lum(c,u,d,t):
        k=0
        if 1: v=u; cam(c,1.1+.35*ez(v/(d-k)),480,1200); rue(c,t,1); [0]; e=.5+.5*sin(v*2.2); c.save(); c.rectangle(240,1100,360,270); c.clip(); sh(c,[(330+120*e,1380),(320+120*e,1250),(350+120*e,1196),(400+120*e,1196),(430+120*e,1250),(420+120*e,1380)],hx("3A2030"),.85); c.restore(); neige(c,t,70,130); teinte(c,(.60,.64,.92)); glow(c,430,1240,560,(1,.66,.26),.6)
    AMB[:]=[('mer',0,T(3),1),('mer',T(4),T(5),.6),('mer',T(6),T(9),.7),('tic',T(5),T(6),1),('vent',T(11),DUR,1)]; FX.extend([(1.0,'clac'),(T(4)-.1,'page'),(mt(7,"nom")+.1,'tuut'),(T(11)-.1,'myst')]); MUS.update(creux=[(T(5),T(6),.06)]); creux(mt(9,'baissé')-.2)
    return [(0,a),(T(2)-.1,b),(T(3)-.1,freres),(T(4)-.1,bd),(T(5)-.1,deux),(T(6)-.1,te),(mt(7,"décroché")-.4,app),(T(8)-.1,pas),(T(9)-.1,lum0),(T(10)-.1,lum1),(T(11)-.1,sus(1,1.12,lum,.2)),(T(12)-.1,suite(lum))]
def s41():
    L_=.80
    def a(c,u,d,t):
        cam(c,1.05+.25*ez(u/d),520,1180); rue(c,t,1); e=.5+.5*sin(t*2.2); c.save(); c.rectangle(240,1100,360,270); c.clip(); sh(c,[(330+120*e,1380),(320+120*e,1250),(350+120*e,1196),(400+120*e,1196),(430+120*e,1250),(420+120*e,1380)],hx("3A2030"),.85); c.restore(); fig(c,760-200*0+120*(1-ez(u/1.6)),1660,.98,GUSV,(-90,-170),(90,-170),eyes='O',brow=.6,mouth='o',look=(-.8,-.2),t=t,pas=t*7 if u<1.5 else None,flip=1); neige(c,t,80,130); teinte(c,(.62,.66,.92)); glow(c,430,1240,600,(1,.66,.26),.6)
        for j,X in enumerate((300,420,540)): q=(t*.4+j/3)%1; cu(c,[(X,980-260*q),(X+24*sin(t*2+j),920-260*q),(X-10,860-260*q)],10,(1,.95,.85),.4*sin(pi*q))
    def desordre(c,t): comptoir(c,1290); [el(c,x,1290,w,16,(1,1,1),.9) for x,w in((300,150),(620,210),(900,90))]; box(c,820,1180,150,112,hx("E6D3B0"),16); [el(c,x,1268,34,24,hx("F7F0E2")) for x in(170,250)]; pain(c,540,1292,1.1,0)
    def b(c,u,d,t):
        cam(c,1.35-.25*ez(u/d),500,1080); interieur(c,t,1); fig(c,470,1500,.98,LINA,(-70-10*sin(t*7),-230),(70-10*sin(t*7),-230),eyes='o' if u<d*.6 else 'O',brow=.4,mouth='s' if u<d*.6 else 'o',look=(0,.6) if u<d*.6 else (.8,0),t=t); desordre(c,t); poudre(c,t,60,.9,(1,1,1)); teinte(c,(.94,.82,.80)); glow(c,800,1150,700,(1,.55,.2),.4)
    def g(p,eyes,brow,m,look,sc=2.3,y=2160,obj=None,hl=(-60,-150),hr=(60,-150),fd=("4A3038","A8684A")):
        def f(c,u,d,t): cam(c,1+.07*u/d); flou(c,t,hx(fd[0]),hx(fd[1])); fig(c,540,y,sc,p,hl,hr,tilt=.03*sin(t*1.6),eyes=eyes,brow=brow,mouth=m,look=look,t=t,obj=obj); poudre(c,t); glow(c,1000,800,800,(1,.6,.28),.35)
        return f
    def fen_v(c,u,d,t):
        cam(c,1.5-.35*ez(u/d),560,860); ciel(c); maison(c,170,740,1000,2); [fen(c,x,y,104,140,0) for x in(260,498,736) for y in(1180,)]; box(c,380,640,320,380,hx("39335A"),12); box(c,400,660,280,340,hx("FFCF7A"),6); c.save(); c.rectangle(400,660,280,340); c.clip(); fig(c,540,1260,.98,DAME,(-40,-220),(40,-220),eyes='^',mouth='s',brow=.3,t=t,tilt=.04*sin(t*1.5)); c.restore(); ln(c,[(540,660),(540,1000)],0.1,hx("39335A")); box(c,366,1010,348,24,hx("E8ECFA"),8); neige(c,t,80,130); teinte(c,(.72,.72,.96)); glow(c,540,820,620,(1,.66,.28),.55)
    def pn(c,u,d,t):
        cam(c,1.04+.06*u/d); gv(c,-200,2200,[(0,hx("7E4D3A")),(1,hx("4A2F2A"))]); [ln(c,[(x,-200),(x,2200)],6,hx("5E3A2E"),.6) for x in range(60,1200,240)]; el(c,540,1010,390,150,hx("E9E2D6")); el(c,540,996,350,126,hx("FBF7EE")); c.save(); c.translate(540,1010); c.scale(4.4,2.3); c.translate(0,18); el(c,0,-26,62,18,hx("6E3E1E")); el(c,-4,-31,50,11,hx("A8642C")); [cu(c,[(X-8,-37),(X+8,-26)],5,hx("3A2016")) for X in(-26,4,30)]; c.restore()
        for i,(m,w) in enumerate((("tout plat","plat"),("trop cuit","cuit"),("TROP salé","salé"))):
            q=ez((t-mt(5,w)+.25)/.25)
            if q>0: c.save(); c.translate(540+(-190,200,0)[i],(440,560,700)[i]); c.rotate((-.08,.07,-.03)[i]); c.scale(q,q); box(c,-190,-58,380,104,hx("D2553F"),24); txt(c,m,0,18,62,(1,1,1)); c.restore()
        teinte(c,(1,.90,.80)); glow(c,540,900,700,(1,.7,.4),.2)
    def mach(c,u,d,t):
        cam(c,1+.10*u/d); flou(c,t,hx("4A3038"),hx("A8684A")); m=(t*2.4)%1; fig(c,540,2160,2.3,GUSV,(-60,-150),(90,-330 if u<.6 else -170),eyes='O' if int(u*1.1)%2 else '-',brow=.9*sin(u*2),mouth='o' if u<.5 else ('m' if m<.5 else 't'),look=(.3*sin(t*2),-.3),tilt=.04*sin(t*3),t=t,obj=(1,lambda c:pain(c,0,8,.8,0)) if u<.9 else None); glow(c,1000,800,800,(1,.6,.28),.35)
    def duo(c,u,d,t):
        cam(c,1.06+.1*ez(u/d),540,1180); interieur(c,t,1); k=ez((u-d*.45)/.4); fig(c,720,1660,1.18,{**GUSV,'manteau':0,'bonnet':None,'ech':None,'toque':1,'tab':GUS['tab'],'haut':GUS['haut']},(-110,-190),(90,-170),eyes='^' if k>.5 else 'o',brow=.3,mouth='p',look=(-.8,.4),t=t); fig(c,340,1660,L_,LINA,(-70,-190),(70,-190),eyes='L' if k<.5 else '^',brow=1-.6*k,mouth='m' if k<.5 else 'S',look=(.8,-.6),t=t); teinte(c,(.96,.84,.80)); glow(c,800,1150,760,(1,.55,.2),.4)
    def por(c,u,d,t):
        cam(c,1.02+.16*ez(u/d),540,1100); gv(c,-300,2300,[(0,hx("141A3C")),(1,hx("2C3468"))]); o=ez((u-d*.42)/.9); box(c,300,500,480,1000,hx("4A2F2A"),12); box(c,330,530,420,970,mix(hx("241A24"),hx("FFCF7A"),o)); w=420*(1-.8*o); c.move_to(330,530); c.line_to(330+w,530-30*o); c.line_to(330+w,1500+40*o); c.line_to(330,1500); c.close_path(); src(c,hx("8A5A3E")); c.fill(); el(c,330+w-34,1020,14,14,hx("E3AE3E")); gv(c,1500,2300,[(0,hx("39406E")),(1,hx("20264C"))]); sh(c,[(330,1500),(750,1500),(980,1960),(100,1960)],hx("FFCF7A"),.55*o); fig(c,540,1800,.95,{**LINA,'farine':0,'tab':None,'haut':hx("5A6A9A")},(-80,-190),(80,-190),eyes='s' if o<.4 else '^',brow=1.4-1.2*o,mouth='t' if o<.4 else 'S',look=(0,.7*(1-o)),t=t); neige(c,t,60,130,a=.8); glow(c,540,1100,860,(1,.66,.28),.6*o)
    def dec(c,u,d,t):
        k=mt(9,"page")-T(9)-.2; q=ez((u-k)/.4); cam(c,1.08+.2*ez(u/d),500,1150); interieur(c,t,1); fig(c,460,1560,1.05,LINA,(-60,-230 if q>.3 else -160),(60,-230 if q>.3 else -160),eyes='o' if u<d*.6 else 'O',brow=.3+.8*(u>d*.6),mouth='m' if u<d*.6 else 'o',look=(0,.8) if u<d*.6 else (0,.3),t=t); 
        if q>0: c.save(); c.translate(460,1330+200*(1-q)); c.rotate(-.05); c.scale(.30*q+.001,.30*q+.001); papier(c,760,700); c.restore(); [el(c,460+s*82,1350,24,24,LINA['peau']) for s in(-1,1)]
        teinte(c,(.90,.80,.82)); glow(c,800,1150,700,(1,.55,.2),.35)
    def pg(c,u,d,t): cam(c,1.0+.16*ez(u/d)); gv(c,-200,2200,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); c.save(); c.translate(540,880); c.rotate(-.05); P=[(-380,-440),(380,-440),(380,440)]+[(-380+30*(-1)**j*rn(j,3),440-j*80) for j in range(0,11)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); src(c,hx("F8EBCB")); c.fill(); [ln(c,[(-300,-150+i*84),(330,-150+i*84)],3,hx("C7B58E"),.6) for i in range(7)]; txt(c,"Le pain de Lina",10,-240,92,hx("A83E3A"),font="Comic Relief"); [ln(c,[(-280,-130+i*84),(-280+w,-130+i*84)],9,hx("8A7F8E"),.35) for i,w in enumerate((420,520,360,480,300,440))]; c.restore(); teinte(c,(1,.88,.74)); glow(c,560,640,620,(1,.75,.35),.35)
    G2={**GUSV}
    AMB[:]=[('vent',0,T(2),1),('feu',T(2),T(4),.8),('feu',T(7),T(8),.8),('vent',T(8),T(9),.7)]; FX.extend([(T(2),'porte'),(mt(5,"plat")-.2,'clac'),(mt(5,"cuit")-.2,'clac'),(mt(5,"salé")-.2,'clac'),(T(8)+(T(9)-T(8))*.42,'porte'),(mt(9,"page")-.2,'page'),(T(11)-.1,'myst')]); MUS.update(style='tendre',creux=[(T(6),T(7),.05)]); creux(mt(9,'blanche')-1.2)
    return [(0,a),(T(2)-.1,b),(T(3)-.1,g(LINA,'O',1,'t',(.3,-.3),2.5,2230)),(T(4)-.1,g(LINA,'L',1.1,'p',(.3,-.2),2.5,2230)),(mt(4,"dame")-.25,fen_v),(T(5)-.1,pn),(T(6)-.1,mach),(T(7)-.1,duo),(T(8)-.1,por),(T(9)-.1,dec),(T(10)-.1,g(LINA,'O',1.2,'p',(.4,-.3),2.5,2230)),(mt(10,'pourquoi')-1.6,g(GUSV,'o',.6,'p',(-.4,.2))),(T(11)-.1,sus(1,1.15,pg,.2)),(T(12)-.1,suite(pg))]
def s42():
    def pg(c,u,d,t):
        cam(c,1.0+.10*ez(u/d)); gv(c,-200,2200,[(0,hx("6E4C3E")),(1,hx("3E2A24"))]); c.save(); c.translate(540,860); c.rotate(-.04); P=[(-400,-460),(400,-460),(400,480)]+[(-400+30*(-1)**j*rn(j,3),480-j*85) for j in range(0,11)]; c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); src(c,hx("F8EBCB")); c.fill(); txt(c,"Le pain de Lina",0,-300,92,hx("A83E3A"),font="Comic Relief"); [ln(c,[(-300,-210+i*62),(-300+w,-210+i*62)],8,hx("8A7F8E"),.35) for i,w in enumerate((420,520,360,480))]; ecrit(c,["Je le lui offrirai","quand il sera parfait."],150,68,k=(t-mt(1,"offrirai")+.4)/1.7,pas=96); c.restore(); teinte(c,(1,.90,.78)); glow(c,760,460,800,(1,.7,.35),.3)
    GB={**GUS}
    def b(c,u,d,t):
        cam(c,1.05+.1*ez(u/d),540,1180); interieur(c,t,1); fig(c,740,1660,1.18,GB,(-80,-190),(70,-335),eyes='o',brow=.7,mouth='m',look=(-.7,.4),t=t); fig(c,340,1660,.82,LINA,(-120,-240),(120,-240),eyes='O',brow=.8,mouth='o',look=(.7,-.6),t=t); teinte(c,(.94,.82,.80)); glow(c,800,1150,760,(1,.55,.2),.38)
        for i in range(3): q=ez((u-.4-i*.35)/.25); txt(c,"?",620+i*110,1020-60*i,90+40*i,hx("FFE3A0"),a=.95*q)
    def cc(c,u,d,t):
        k=mt(3,"frappé")-T(3)-.15; cam(c,1.05+.15*ez(u/d),560,1180); ciel(c); maison(c,120,880,980,2); [fen(c,x,y,104,140,0) for x in(230,740) for y in(660,)]; box(c,430,1010,300,480,hx("39335A"),10); box(c,452,1034,256,456,hx("8E3B45"),8); [box(c,x,y,96,170,hx("A14B55"),6) for x in(474,590) for y in(1060,1270)]; el(c,690,1250,10,10,hx("E3AE3E")); fen(c,820,1120,110,150,.9); gv(c,1480,2300,[(0,hx("C9D3F0")),(1,hx("8E9BC8"))]); lampad(c,1000,1510)
        x=-120+500*cl(u/k); v=u>k; fig(c,x,1640,1.0,{**GUSV,'manteau':0,'tab':GUS['tab'],'haut':GUS['haut']},(-90,-170),(120+12*sin(u*26) if v else 90,-330 if v else -170),eyes='o',brow=.6,mouth='m',look=(.8,0),t=t,pas=t*9 if not v else None); neige(c,t,90,150); teinte(c,(.62,.66,.94)); glow(c,1000,870,620,(1,.72,.34),.55)
    def g(p,eyes,brow,m,look,cote=1,fd=("151C44","4B5596"),sn=1,obj=None,hr=(60,-150),hl=(-60,-150)):
        def f(c,u,d,t): cam(c,1+.08*u/d); flou(c,t,hx(fd[0]),hx(fd[1])); sn and neige(c,t,50,120,(4,9),.8); fig(c,540,2160,2.3,p,hl,hr,tilt=.03*sin(t*1.6),eyes=eyes,brow=brow,mouth=m,look=look,t=t,obj=obj); glow(c,540+460*cote,800,850,(1,.66,.32),.45)
        return f
    def four(c,u,d,t):
        k=mt(5,"sorti")-T(5)-.3; s_=u>k; cam(c,1.02+.08*u/d,540,1150); interieur(c,t,1); a_=sin(t*6.5)
        if not s_:
            fig(c,250,1560,1.0,DAME,(-50+10*a_,-226),(50+10*a_,-226),eyes='^',mouth='s',brow=.3,look=(.4,.5),t=t); fig(c,830,1560,1.08,GB,(-50-10*a_,-226),(50-10*a_,-226),eyes='^',mouth='s',brow=.3,look=(-.4,.5),t=t); fig(c,540,1500,.86,LINA,(-60+16*a_,-215),(60+16*a_,-215),eyes='^',mouth='S',brow=.3,look=(0,.5),t=t); comptoir(c,1330); [sh(c,[(X-90,1334),(X-70,1290),(X,1272-8*a_),(X+70,1290),(X+90,1334)],hx("F6E3C2")) for X in(250,540,830)]; poudre(c,t,50,.9,(1,1,1))
        else:
            fig(c,540,1600,1.15,GB,(-120,-215),(120,-215),eyes='o',brow=.7,mouth='s',look=(0,.8),t=t); box(c,300,1350,480,28,hx("8A5F42"),10); c.save(); c.translate(540,1352); c.rotate(.10); pain(c,0,0,2.3,0); el(c,70,-80,46,20,hx("5E341A"),.8); el(c,-90,-40,36,18,hx("5E341A"),.7); c.restore(); [cu(c,[(X+10*sin(t*3+X),1190),(X-14,1120),(X+14,1050)],10,(1,1,1),.5) for X in(460,540,620)]; [el(c,x,1372,30,26,PEAU) for x in(320,760)]
        teinte(c,(.98,.86,.82)); glow(c,800,1150,760,(1,.55,.2),.4)
    def trois(c,u,d,t):
        cam(c,1.2-.14*ez(u/d),540,1150); interieur(c,t,1); [fig(c,x,y,k,p,(-60,-220),(60,-220),eyes='^',mouth='S',brow=.3,look=l,t=t+i,obj=(i%2,lambda c:pain(c,0,8,.8,0))) for i,(p,x,y,k,l) in enumerate(((DAME,270,1650,1.06,(.5,.1)),(GB,810,1650,1.12,(-.5,.2)),(LINA,540,1700,.84,(0,-.3))))]; teinte(c,(1,.88,.84)); glow(c,540,1000,950,(1,.6,.26),.38); poudre(c,t,30,.7)
    def photo(c,z,t,u,cl_=0):
        cam(c,z,620 if cl_ else 540,760 if cl_ else 960); gv(c,-200,2200,[(0,hx("4A3430")),(1,hx("2A1C1E"))]); c.save(); c.translate(540,880); c.rotate(.03); box(c,-400,-460,800,920,hx("F4ECDC"),8); box(c,-350,-410,700,740,hx("C9A878")); c.rectangle(-350,-410,700,740); c.clip(); c.translate(-540,-800); c.save(); c.scale(1,1); rue(c,3.0,.3,1); fig(c,390,1590,1.45,{**GP,'chev':hx("5A4030")},(-90,-170),(90,-170),eyes='^',mouth='s',t=1.0); fig(c,730,1590,1.42,VIEUX,(-54,-190),(54,-190),eyes='o' if not cl_ else 'O',mouth='s',look=(0,0),t=1.0); c.restore(); c.set_operator(K.OPERATOR_HSL_COLOR); c.set_source_rgb(.62,.46,.30); c.paint(); c.set_operator(K.OPERATOR_OVER); c.restore()
    def h(c,u,d,t):
        k=ez((u-mt(8,"côté")+T(8))/2.2); photo(c,1.0+.9*k,t,u,0 if k<=0 else 0) if 0 else None
        c.save(); z=1+.95*k; c.translate(540,960); c.scale(z,z); c.translate(-(540+190*k),-(960-130*k)); photo(c,1,t,u); c.restore(); c.save(); c.translate(540,880); c.restore(); teinte(c,(1,.92,.82)); glow(c,800,400,800,(1,.7,.35),.2)
    def j(c,u,d,t):
        for i in(0,1):
            c.save(); c.rectangle(0 if i==0 else 548,-10,532,1940); c.clip(); c.translate(-274 if i==0 else 274,0)
            if i==0: flou(c,2.0,hx("8A6A44"),hx("C9A878"))
            else: flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,50,120,(4,9),.8)
            fig(c,540,2160+60*0,2.25,VIEUX,(-60,-150),(60,-150),eyes='o',brow=.2,mouth='s' if i==0 else 'm',look=(0,0),t=1.0 if i==0 else t)
            if i==0: c.set_operator(K.OPERATOR_HSL_COLOR); c.set_source_rgb(.62,.46,.30); c.paint(); c.set_operator(K.OPERATOR_OVER)
            c.restore()
        box(c,532,-10,16,1940,hx("F4ECDC")); [(box(c,x-150,360,300,104,hx("20233C"),24,.9),txt(c,s_,x,434,56,hx("FFE3A0"))) for x,s_ in((266,"il y a 30 ans"[:0] or "avant"),(814,"hier"))]
    AMB[:]=[('vent',T(3),T(5),1),('feu',T(5),T(6),.8)]; FX.extend([(mt(3,"frappé")-.12,'toc'),(mt(4,"lina")-.1,'clo'),(T(8)-.1,'page'),(T(9)-.1,'myst'),(T(10)-.1,'page')]); creux(mt(8,'reconnu')-.2)
    def mot(c,u,d,t):
        cam(c,1); gv(c,-200,2200,[(0,hx('4A3430')),(1,hx('2A1C1E'))]); c.save(); c.translate(540,860); c.rotate(.02); box(c,-410,-470,820,940,hx('F4ECDC'),8); ecrit(c,['S\'il revient te chercher,'],-190,62,hx('A83E3A'),(u-(mt(10,'revient')-T(10)))/1.0); ecrit(c,['ne lui pose','qu\'une seule question.'],0,70,hx('3B3150'),(u-(mt(10,'pose')-T(10)))/1.3,100); c.restore(); f_=.8+.2*sin(t*9)*sin(t*5.3); teinte(c,(.80,.70,.68)); glow(c,540,700,760,(1,.66,.3),.3*f_)
    return [(0,pg),(T(2)-.1,b),(T(3)-.1,cc),(T(4)-.1,g(GUSV,'o',.8,'p',(.3,0),-1)),(mt(4,"elle")-.15,g(DAME,'^',.6,'p',(-.3,0),1)),(T(5)-.1,four),(T(6)-.1,g(DAME,'L',1.4,'t',(.1,.3),1,("4A3038","A8684A"),0,(1,lambda c:pain(c,0,8,.7,0)),(60,-250))),(T(7)-.1,trois),(T(8)-.1,h),(T(9)-.1,sus(1,1.08,j,.15)),(T(10)-.1,sus(1,1.12,mot,.25)),(T(11)-.1,suite(mot))]
def gp(p,eyes,brow,m,look,cote=1,fd=("151C44","4B5596"),sn=1,obj=None,hl=(-60,-150),hr=(60,-150),sc=2.3,y=2160):
    def f(c,u,d,t):
        cam(c,1+.08*u/d); flou(c,t,hx(fd[0]),hx(fd[1])); sn and neige(c,t,50,120,(4,9),.8); fig(c,540,y,sc,p,hl,hr,tilt=.03*sin(t*1.6),eyes=eyes,brow=brow,mouth=m,look=look,t=t,obj=obj); glow(c,540+460*cote,800,850,(1,.66,.32),.4)
    return f
FO=("4A3038","A8684A")
def s43():
    def nuit(c,g=.5): teinte(c,(.60,.64,.92)); glow(c,820,900,640,(1,.72,.34),g)
    def a(c,u,d,t): cam(c,1.02+.12*ez(u/d),540,1100); quai(c,t); ferme(c); x=-100+470*ez(u/(d*.7)); fig(c,x,1660,1.08,GUSV,(-90,-170),(90,-170),eyes='o' if u<d*.6 else 'O',brow=.5,mouth='m',look=(.7,-.2),t=t,pas=t*7 if u<d*.65 else None); neige(c,t,90,140); nuit(c,.3)
    def b(c,u,d,t): cam(c,1.05+.08*u/d,540,1130); quai(c,t); ferme(c); fig(c,300,1660,1.08,GUSV,(-90,-170),(90,-170),eyes='O' if t>mt(2,"aucun") else 'o',brow=.8,mouth='m',look=(.8,0),t=t); fig(c,800,1660,1.05,{**GARS,'chev':hx("4A3A30"),'haut':hx("6A5A86"),'ech':hx("D9A24A"),'manteau':1},(-120,-260-14*sin(t*5)),(90,-170),eyes='o',brow=.4,mouth='p',look=(-.7,0),t=t); neige(c,t,90,140); nuit(c,.35)
    def cc(c,u,d,t): cam(c,1.35-.25*ez(u/d),560,1230); quai(c,t); ferme(c); banq(c,560,1590); fig(c,560,1610,1.02,VIEUX,(-40,-190),(40,-190),assis=1,eyes='s',brow=.5,mouth='m',look=(0,.2),t=t); neige(c,t,100,140); nuit(c,.6)
    def q(c,u,d,t):
        gp(GUSV,'O',.7,'o' if u%1<.5 else 'm',(.3*sin(u*2),-.2),-1)(c,u,d,t)
        for i in range(9): z=ez((u-.15*i)/.3); txt(c,"?",150+rn(i,1)*780,330+rn(i,2)*560-20*sin(t+i),(70+70*rn(i,3))*max(.05,z),hx("FFE3A0"),a=.85*z)
    def mains(c,u,d,t):
        z=5*sin(t*40); cam(c,1.25+.12*u/d,540,1330); flou(c,t,hx("151C44"),hx("4B5596")); neige(c,t,60,130,(4,9)); fig(c,540+z*.5,2160,2.3,VIEUX,(-26+z,-236),(26+z,-232),eyes='s',brow=1,mouth='m',look=(0,.7),t=t); b_=(t*.5)%1; [el(c,600+90*b_+40*j,1330-60*b_-30*j,30+50*b_,24+36*b_,(1,1,1),.28*(1-b_)) for j in range(3)]; neige(c,t,16,190,(9,16),.8,3); teinte(c,(.82,.84,1)); glow(c,1000,800,800,(1,.7,.4),.25)
    def dem(c,u,d,t): cam(c,1.08+.12*ez(u/d),540,1200); quai(c,t); ferme(c); banq(c,680,1590); fig(c,680,1610,1.02,VIEUX,(-40,-190),(40,-190),assis=1,eyes='O',brow=.8,mouth='m',look=(-.7,-.1),t=t); fig(c,300,1660,1.05,GUSV,(-90,-170),(120,-240),eyes='L',brow=1,mouth='p',look=(.8,.1),lean=.05,t=t); neige(c,t,90,130); nuit(c,.55)
    def part(c,u,d,t): cam(c,1.4-.3*ez(u/d),520,1230); quai(c,t); ferme(c); banq(c,520,1590); fig(c,370,1610,1.0,GUSV,(-70,-190),(75,-225),assis=1,eyes='^',brow=.4,mouth='s',look=(.6,0),t=t,obj=(1,lambda c:pain(c,0,6,.9,2))); fig(c,680,1610,1.0,VIEUX,(-75,-225),(50,-190),assis=1,eyes='^',brow=.6,mouth='s',look=(-.6,0),t=t+1,obj=(0,lambda c:pain(c,0,6,.9,2))); neige(c,t,80,110); teinte(c,(.80,.76,.96)); glow(c,520,1200,860,(1,.68,.32),.65)
    def mon(c,u,d,t):
        cam(c,1.0+.12*ez(u/d)); flou(c,t,hx("151C44"),hx("4B5596")); q_=ez((t-mt(9,"montre")+.5)/.6); c.save(); c.translate(540,900+700*(1-q_)); c.rotate(.12*sin(t*2)); montre(c,2.4,t); c.restore(); neige(c,t,60,-90 if t>mt(9,"tournait") else 120,(4,10)); teinte(c,(.90,.86,1)); glow(c,540,880,640,(1,.75,.35),.45)
    def arr(c,u,d,t): cam(c,1.0+.2*ez(u/d),600,1200); quai(c,t); ferme(c); z=ez(u/d); fig(c,330,1660,1.08,GUSV,(-90,-170),(90,-170),eyes='O',brow=.9,mouth='o',look=(.9,0),t=t); fig(c,640,1660,1.08,VIEUX,(-50,-190),(50,-190),eyes='^',brow=.2,mouth='s',look=(.5,0),t=t); neige(c,t,110,150); teinte(c,(.50,.54,.86)); glow(c,1000,1250,250+800*z,(1,.88,.6),.4+.45*z)
    AMB[:]=[('vent',0,T(8),1),('train',T(10),DUR,1),('tic',mt(9,"montre")-.2,T(10),1.4)]; FX.extend([(mt(5,"mangé")-.6,'clo'),(mt(9,"montre")-.4,'myst'),(T(10)-.1,'frein')]); MUS.update(creux=[(T(3)-.1,T(4),.05)]); creux(mt(9,"tournait")-.3)
    return [(0,a),(T(2)-.1,b),(T(3)-.1,cc),(T(4)-.1,q),(T(5)-.1,mains),(mt(5,"demandé")-.3,dem),(T(6)-.1,gp(VIEUX,'L',1.1,'m',(-.2,.2))),(mt(7,"personne")-.15,gp(VIEUX,'L',1.5,'p',(-.3,0),sc=2.55,y=2260)),(T(8)-.1,part),(T(9)-.1,gp(VIEUX,'^',.3,'s',(-.3,0))),(mt(9,"sorti")-.2,mon),(T(10)-.1,sus(1,1.06,arr,.05)),(T(11)-.1,suite(arr))]
def s44():
    def mon(c,u,d,t): cam(c,1.0+.18*ez(u/d)); flou(c,t,hx("151C44"),hx("4B5596")); c.save(); c.translate(540,880); c.rotate(.1*sin(t*2)); montre(c,2.7,t*2.2); c.restore(); neige(c,-t*1.4,80,150,(4,10)); teinte(c,(.92,.88,1)); glow(c,540,880,700,(1,.75,.35),.5)
    def b(c,u,d,t):
        k=ez((t-mt(2,"disparu")+.5)/.8); l=ez((t-mt(2,"rallumées")+.4)/.4); tr=ez((t-mt(2,"train")+.6)/1.2); cam(c,1.04+.06*u/d,540,1130); quai(c,t); train(c,-700+2150*tr,1470,1,1.0) if tr>0 else None; ferme(c,1-k); [lanterne(c,x,880) for x in(180,900)] if l>.3 else None; fig(c,430,1680,1.08,GUSV,(-90,-170),(90,-170),eyes='O',brow=.7,mouth='o',look=(.8*sin(u*2),-.2),t=t); fig(c,720,1680,1.08,VIEUX,(-50,-190),(50,-190),eyes='^',mouth='s',look=(-.4,0),t=t); neige(c,-t*1.2,90,140); teinte(c,mix((.50,.54,.86),(.90,.82,.92),l)); [glow(c,x,880,560,(1,.72,.34),.5*l) for x in(180,900)]
    def dev(c,u,d,t):
        cam(c,1.0+.22*ez(u/d),540,1150); rue(c,t,1,.75); fig(c,330,1680,1.06,GUSV,(-90,-170),(90,-170),eyes='O',brow=.8,mouth='o',look=(.4,-.4),t=t); teinte(c,(1,.86,.66)); glow(c,430,1230,700,(1,.7,.35),.35); c.save(); c.identity_matrix(); q=ez((t-mt(3,"trente")+.2)/.3); box(c,300,300,480,130,hx("20233C"),28,.85*q); txt(c,"30 ans plus tôt",540,386,58,hx("FFE3A0"),a=q); c.restore(); src(c,(1,1,1),max(0,1-u/.5)); c.paint()
    def int_(c,t,g=1,b=1,hor=0):
        interieur(c,t,1,horl=7+t*.05); a_=sin(t*6.5); fig(c,420,1530,1.2,GP,(-52+14*a_,-226),(52+14*a_,-226),eyes='^',brow=.2,mouth='s',look=(0,.6),t=t) if g else None; fig(c,800,1500,.86,GOSSE,(-40,-230),(50,-250) if hor<.5 else (92,-402),eyes='s',brow=.4,mouth='t',look=(-.4,-.8) if hor<.5 else (-.6,-.9),tilt=.12,t=t) if b else None; comptoir(c,1290); sh(c,[(290-14*a_,1296),(320,1246+10*a_),(430,1222-8*a_),(550,1246-8*a_),(580+14*a_,1296)],hx("F6E3C2")); teinte(c,(1,.86,.70)); glow(c,800,1150,620,(1,.6,.25),.25); poudre(c,t,40,.8)
    def vit(c,u,d,t):
        cam(c,1.02+.1*ez(u/d),540,1100); int_(c,t,1,0); [box(c,x,-300,w,2600,hx("143F3D")) for x,w in((-300,380),(1000,400))]; box(c,-300,-300,1700,560,hx("143F3D")); box(c,70,1640,940,900,hx("143F3D")); ln(c,[(180,1500),(560,320)],46,(1,1,1),.08); ln(c,[(300,1560),(660,420)],16,(1,1,1),.08)
        fig(c,900,2330,2.0,GUSV,(-60,-150),(60,-150),t=t,look=(-1,0)) if 0 else None
    def en(c,u,d,t): cam(c,1.15+.25*ez(u/d),700,1080); int_(c,t,1,1,1 if int(u*.8)%2 else 0)
    def ho(c,u,d,t): cam(c,1.4,540,960); gv(c,-200,2200,[(0,hx("8E5F4B")),(1,hx("A8775A"))]); horloge(c,540,900,250,7+u*.06); teinte(c,(1,.86,.70))
    def moi(c,u,d,t):
        for i in(0,1):
            c.save(); c.rectangle(0,(-10,965)[i],1080,965); c.clip(); c.translate(0,(-330,370)[i])
            if i==0: flou(c,t,hx(FO[0]),hx("C98A5A")); fig(c,540,1690,1.9,GOSSE,(-60,-150),(60,-150),eyes='s',brow=.6,mouth='t',look=(.4,-.2),t=t)
            else: flou(c,t,hx("151C44"),hx("4B5596")); fig(c,540,1690,1.9,GUSV,(-60,-150),(60,-150),eyes='L',brow=1.4,mouth='t',look=(-.4,-.2),t=t)
            c.restore()
        box(c,0,957,1080,16,(1,.96,.88))
    def parti(c,u,d,t):
        k=mt(7,"parti")-T(7); cam(c,1.08+.06*u/d,560,1150); interieur(c,t,1); q=cl((u-k)/2.0); fig(c,430,1650,1.12,GP,(-70,-190),(110,-250 if q>.1 else -180),eyes='o',brow=.9 if q>.2 else .2,mouth='s' if q<.4 else 'm',look=(.8,0),t=t); q<1 and fig(c,640+620*q,1670,.84,GOSSE,(-80,-190),(80,-190),eyes='^' if q>0 else 'o',mouth='S' if q>0 else 'm',look=(.6,0),t=t,pas=t*12 if q>0 else None); teinte(c,mix((1,.86,.70),(.62,.62,.80),ez((u-k-1.6)/1.4))); glow(c,800,1150,620,(1,.6,.25),.25)
    def seul(c,u,d,t): cam(c,1.25-.2*ez(u/d),540,1120); interieur(c,t,.25); fig(c,480,1650,1.12,GP,(-60,-190),(60,-190),eyes='^',brow=.9,mouth='s',look=(.6,0),t=t); teinte(c,(.66,.64,.84)); glow(c,480,1150,720,(1,.7,.4),.35)
    def ens(c,u,d,t): cam(c,1.35-.27*ez(u/d),540,1200); interieur(c,t,1); fig(c,420,1650,1.14,GP,(-70,-190),(100,-230),eyes='^',brow=.2,mouth='S',look=(.7,.2),t=t); fig(c,700,1660,.86,GOSSE,(-100,-250),(70,-190),eyes='^',brow=.2,mouth='S',look=(-.7,-.4),t=t); teinte(c,(1,.90,.78)); glow(c,560,1120,900,(1,.66,.3),.4); poudre(c,t,50,.9)
    def mai(c,u,d,t):
        k=ez((t-mt(9,"retenu")+.5)/.35); cam(c,1.1+.12*ez(u/d),640,1200); rue(c,t,1,.6); fig(c,560,1650,1.06,GUSV,(-90,-170),(150,-235),eyes='o' if k<.5 else 'O',brow=.8,mouth='m',look=(.8,0) if k<.5 else (-.8,0),t=t); fig(c,240+60*k,1660,1.06,VIEUX,(-60,-190),(60+110*k,-190-90*k),eyes='o',brow=-.5,mouth='m',look=(.9,0),t=t); teinte(c,(.90,.76,.70)); glow(c,740,1230,600,(1,.7,.35),.3)
    def fi(c,u,d,t): gp(VIEUX,'o',-.8,'p',(.1,0),fd=("1A1530","4A3A50"),sn=0,sc=2.6,y=2270)(c,u,d,t)
    AMB[:]=[('tic',0,T(2),1.4),('train',mt(2,"train")-.6,T(3),1),('tic',T(5),T(6),1),('feu',T(4),T(5),.6)]; FX.extend([(mt(2,"disparu")-.4,'clac'),(mt(2,"rallumées")-.3,'clo'),(T(3)-.1,'myst'),(T(6)-.1,'clo'),(mt(9,"retenu")-.4,'clac')]); MUS.update(creux=[(mt(7,"revu")-1.4,T(8),.05)]); creux(T(9)-.1)
    return [(0,mon),(T(2)-.1,b),(T(3)-.1,dev),(T(4)-.1,vit),(T(5)-.1,en),(mt(5,"l'heure")-.2,ho),(T(6)-.1,moi),(T(7)-.1,gp(GUSV,'L',1.2,'m',(.3,0),1,("5A4638","B98A5A"),0)),(mt(7,"parti")-.4,parti),(mt(7,"revu")-1.0,seul),(T(8)-.1,ens),(T(9)-.1,mai),(T(10)-.1,sus(1,1.08,fi,.25)),(T(11)-.1,suite(fi))]
def s45():
    GC={**GUSV}
    def bout(c,t): interieur(c,t,1)
    def chaud(c): teinte(c,(1,.88,.74)); glow(c,800,1150,620,(1,.6,.25),.22)
    def a(c,u,d,t): cam(c,1.03+.1*ez(u/d),540,1150); bout(c,t); fig(c,740,1560,1.1,GP,(-90,-210),(80,-210),eyes='o' if u>.5 else 's',brow=.3,mouth='p' if t>mt(1,"bonjour")-.1 else 's',look=(-.8,0),t=t); box(c,520,1340,700,500,hx("7E4D3A"),10); box(c,500,1310,760,46,hx("C98F5E"),10); [pain(c,620+i*120,1312,.95,2*(i%2)) for i in range(4)]; fig(c,280,1690,1.1,GC,(-90,-170),(90,-170),eyes='L',brow=1,mouth='m',look=(.8,0),t=t); chaud(c)
    def c3(c,u,d,t): cam(c,1.05+.08*u/d,600,1150); bout(c,t); fig(c,640,1560,1.25,GP,(-110,-250),(70,-200),eyes='s',brow=1.2,mouth='p',look=(-.6,.3),t=t,obj=(0,lambda c:pain(c,-4,8,1.2,0,.08))); box(c,-300,1340,1700,900,hx("7E4D3A")); box(c,-300,1310,1700,46,hx("C98F5E")); [pain(c,150+i*170,1312,.95,2*(i%2)) for i in range(6)]; chaud(c)
    def dehors(c,u,d,t): 
        pl=t>mt(4,"pleurer")-.6; cam(c,1+.09*u/d); flou(c,t,hx("5A4638"),hx("C9966A")); fig(c,540,2160,2.3,GC,(-60,-150),(100,-215),eyes='L' if not pl else '-',brow=1.4 if pl else .8,mouth='m' if not pl else 't',look=(.1,.2),t=t,obj=(1,lambda c:pain(c,0,8,.8,0)))
        if pl: [el(c,540+s*88,1262+((t*150+s*60)%190),13,20,hx("BFE3FF"),.9) for s in(-1,1)]
        glow(c,1000,800,850,(1,.66,.32),.35)
    def rev(c,u,d,t): cam(c,1.1+.1*ez(u/d),500,1170); bout(c,t); fig(c,740,1560,1.1,GP,(-90,-210),(80,-210),eyes='O' if t>mt(5,"deuxième")-1.2 else 'o',brow=.6,mouth='o' if t>mt(5,"deuxième")-1.2 else 's',look=(-.8,0),t=t); box(c,520,1340,700,500,hx("7E4D3A"),10); box(c,500,1310,760,46,hx("C98F5E"),10); [pain(c,620+i*120,1312,.95,2*(i%2)) for i in range(4)]; fig(c,280,1690,1.1,GC,(-90,-170),(110,-250),eyes='L',brow=.8,mouth='p',look=(.8,0),t=t); chaud(c)
    def mer_(c,u,d,t): cam(c,1.05+.12*ez(u/d),500,1170); bout(c,t); fig(c,740,1620,1.12,GP,(-90,-215),(80,-170),eyes='^',brow=.4,mouth='S',look=(-.8,0),t=t); fig(c,340,1660,1.1,GC,(-90,-170),(95,-230),eyes='^',brow=.7,mouth='s',look=(.8,0),t=t); teinte(c,(1,.92,.82)); glow(c,540,1100,950,(1,.66,.3),.42); poudre(c,t,50,.9)
    def mch(c,u,d,t): cam(c,1.05+.14*ez(u/d),560,1230); bout(c,t); fig(c,440,1670,1.12,GC,(-90,-170),(118,-196),eyes='O',brow=.6,mouth='m',look=(.7,.5),t=t); fig(c,700,1690,.86,GOSSE,(-128,-230),(70,-180),eyes='o',brow=.5,mouth='m',look=(-.7,-.6),t=t); teinte(c,(.92,.80,.76)); glow(c,540,1100,800,(1,.62,.3),.22)
    def pieds(c,u,d,t):
        k=ez((t-mt(9,"sienne")+1.1)/.6); cam(c,1.0,540+0*k,960); gv(c,-200,1300,[(0,hx("7E4D3A")),(1,hx("5E3D34"))]); gv(c,1300,2300,[(0,hx("9A6448")),(1,hx("5A3A2E"))]); [ln(c,[(x*1.6-300,2300),(x+100,1300)],5,hx("7A4C38"),.7) for x in range(-200,1100,150)]
        for x,w,p,cs in((290,1.25,GUS,1),(790,.85,GOSSE,0)):
            for s in(-1,1): X=x+s*105*w; ln(c,[(X,-100),(X,1010 if s>0 else 1230)],130*w,p['bas']); s>0 and (ln(c,[(X,1060),(X,1240)],100*w,OR),box(c,X-60*w,1030,120*w,44,mix(OR,(0,0,0),.18),18)); el(c,X+16*w,1310,115*w,62*w,p['chau'])
        teinte(c,(.92,.80,.76)); X=(290+131,790+89)[k>.5]; glow(c,(1-k)*(421)+k*879,1150,340,(1,.6,.25),.6)
    def gam(c,u,d,t): gp(GOSSE,'O',.7,'p',(-.1,-.5),fd=("2A1C24","6A4438"),sn=0,sc=2.6,y=2270)(c,u,d,t)
    AMB[:]=[('feu',0,T(4),.6),('vent',T(4),T(5),.5),('feu',T(5),T(6),.6)]; FX.extend([(.1,'porte'),(T(5)-.1,'porte'),(mt(6,"carnet")-.3,'page'),(T(7),'clo'),(mt(8,"attrapé")-.2,'clac'),(T(9)-.1,'myst')]); MUS.update(creux=[(T(2),T(3),.07)]); creux(T(8)-.1)
    return [(0,a),(T(2)-.1,gp(GC,'L',1.3,'m',(.3,0),1,FO,0)),(T(3)-.1,c3),(T(4)-.1,dehors),(T(5)-.1,rev),(T(6)-.1,gp(GP,'^',.4,'s',(-.2,.1),1,FO,0)),(mt(6,"écrit")-.3,page(["Ce matin,","quelqu'un est revenu","en acheter","un deuxième."],rat='coeur')),(T(7)-.1,mer_),(T(8)-.1,mch),(T(9)-.1,pieds),(T(10)-.1,sus(1,1.08,gam,.2)),(T(11)-.1,suite(gam))]
