from moteur import *
def cadran(d,x,y,r,val,noms):
    d.O(x,y,r,(.13,.14,.18),(.75,.78,.85),10); c=d.c
    for i in range(9): a=math.radians(140+32.5*i); d.L([(x+(r-34)*cos(a),y+(r-34)*sin(a)),(x+(r-14)*cos(a),y+(r-14)*sin(a))],7,WH)
    a=math.radians(140+260*val); d.L([(x,y),(x+(r-46)*cos(a),y+(r-46)*sin(a))],11,(1,.3,.25)); d.O(x,y,17,(.8,.82,.88),0)
def pompe(d,k=1,col=WH,fl=0,fc=(1,.84,.2)):
    """pictogramme de pompe ; fl : 0 à 1, flèche qui apparaît"""
    c=d.c; c.save(); c.scale(k,k); d.R(-34,-80,62,110,col,0); d.R(-24,-66,42,32,(.13,.14,.18),0); d.L([(-44,34),(38,34)],12,col); d.S([(28,-56),(52,-40),(52,8),(40,14),(30,0)],8,col); c.restore()
    if fl>0: c.save(); c.translate(-92*k-18*k*(1-fl),-22*k); c.scale(k*fl,k*fl); d.L([(26,-32),(-26,0),(26,32)],0,0,True,fc); c.restore()
def dessus(d,x,y,rot,col,k=1):
    """voiture vue de dessus, trappe à essence à gauche"""
    c=d.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); [d.R(a,b,26,60,(.15,.15,.18),0) for a in(-92,66) for b in(-120,70)]
    d.S([(-80,-160),(0,-182),(80,-160),(86,0),(80,165),(0,178),(-80,165),(-86,0)],8,None,True,col); d.S([(-62,-70),(0,-88),(62,-70),(54,-30),(-54,-30)],6,None,True,(.75,.88,.95)); d.S([(-52,96),(52,96),(60,128),(-60,128)],6,None,True,(.75,.88,.95)); d.R(-88,62,18,34,(1,.84,.2),None,5); c.restore()
def borne(d,x,y): d.R(x-42,y-80,84,160,(.92,.32,.28)); d.R(x-26,y-60,52,44,WH); d.O(x,y+38,18,WH)
def h1(E):
    T,F=E.T,E.fin; E.tint=hexc("BFE3F5"); E.bas=["coverr-woman-making-a-clay-pot-190.mp4"]; E.fx=[(T(2),'pop'),(T(3,.8),'boum'),(T(4),'ding'),(T(6,.5),'ding'),(T(7),'pop'),(T(9),'pop')]
    def route(d): c=d.c; c.set_source_rgb(.80,.83,.86); c.paint(); [d.L([(120*i-40,790),(120*i+30,790)],10,WH) for i in range(10)]
    def back(d):
        t=d.t; c=d.c
        if t<T(4)-.1:            # la station vue de dessus
            route(d); borne(d,540,410)
            if t<T(3): a=ez(t/1.3); x,y,r=540,980-230*a,0; dessus(d,540,y,0,(.45,.68,.92))
            else:
                k=ez((t-T(3))/(T(3,.8)-T(3))); w=sin(k*pi*3)*.10*(k<1); dessus(d,540-205*k,750-330*k,w,(.45,.68,.92))
                if t>T(3,.8): z=ez((t-T(3,.8))/.15); d.S([(540-300,466),(400,560),(660,560),(580,440)],10,(1,.3,.25)); d.at(540-205,215,lambda d:(d.O(0,0,62,(1,.3,.25)),d.L([(-24,-24),(24,24)],15,WH),d.L([(24,-24),(-24,24)],15,WH)),max(.05,z))
            if T(2)-.1<t<T(3): 
                b=1 if int((t-T(2))*2.6)%2 else 0; 
                for s,x in((0,250),(1,830)): d.at(x,560,lambda d:(d.O(0,0,92,(1,.84,.2) if b==s else WH),d.T("?",0,44,130)),1.12 if b==s else .95)
        elif t<T(8)-.05:         # le tableau de bord
            z=1+.25*ez((t-T(4))/2)+1.5*ez((t-T(5))/1.0)+.55*ez((t-T(6))/.8); q=ez((t-T(5))/1.0); c.save(); c.translate(540,470); c.scale(z,z); c.translate(-540,-(470+75*q))
            c.set_source_rgb(.23,.25,.31); c.paint(); d.S([(20,720),(60,300),(300,190),(780,190),(1020,300),(1060,720)],12,(.1,.1,.13),True,(.07,.08,.1)); cadran(d,280,470,190,.25+.02*sin(t*3),0); cadran(d,800,470,190,.1+.01*sin(t*5),0)
            d.R(452,330,176,270,(.10,.11,.14),(.4,.43,.5),6); d.at(548,560,pompe,.62,1,0,1,(1,1,1),ez((t-T(6,.3))/.35)*(1+.14*sin(t*9)*(t>T(6,.6)))); [d.R(476+24*i,372,17,60,(1,.35,.25) if i==0 else ((.8,.83,.9) if i<3 else (.25,.27,.33)),0) for i in range(6)]; c.restore()
            if t<T(5)-.05: k=ez((t-T(4))/.25); d.at(540,150,lambda d:d.T("Juste là !",0,0,92,(1,.84,.2),FT,True),max(.05,k))
            if t>T(7): k=ez((t-T(7))/.25); d.at(540,150,lambda d:(d.R(-420,-86,840,122,(1,.84,.2)),d.T("= côté du réservoir",0,2,74,INK,FT,True)),max(.05,k))
        elif t<T(9)-.05:         # bien garé
            route(d); k=ez((t-T(8))/(T(8,.8)-T(8))); borne(d,300,430); dessus(d,560,980-520*k,0,(.45,.68,.92)); d.at(880,300,lambda d:(d.R(-120,-130,240,230,(.13,.14,.18)),pompe(d,1.0,WH,1)))
            if k>.98: d.S([(345,470),(400,560),(430,545),(470,540)],10,(.2,.7,.35)); d.at(880,560,lambda d:(d.O(0,0,66,(.25,.75,.4)),d.L([(-28,2),(-6,26),(32,-22)],16,WH)),1)
        elif t<T(10)-.05:        # voiture de location
            c.set_source_rgb(.98,.90,.72); c.paint(); d.L([(0,720),(1080,720)],10); d.L([(0,720),(1080,720),(1080,960),(0,960)],0,0,True,(.88,.78,.58)); d.at(540-900*(1-ez((t-T(9))/.8)),720,voiture,1.75,1,0,0,(.95,.45,.4)); d.at(850,720,panneau,1.5,1,0,"Location",56,None,260)
            d.at(250,300,lambda d:(d.R(-120,-130,240,230,(.13,.14,.18)),pompe(d,1.0,WH,1)))
        else:
            c.set_source_rgb(1,.84,.2); c.paint(); k=ez((t-T(10))/.3); d.at(540,430,lambda d:(d.T("Ah ouais,",0,0,130,INK,FT,True),d.T("pas bête.",0,150,130,INK,FT,True)),max(.05,k*(1+.03*sin(t*6)))); 
    E.back=back
# ================= outils communs =================
import unicodedata as _u
SK=(1,.86,.74); JA=(1,.84,.2); RO=(1,.3,.25); VE=(.2,.7,.35); BL=(.36,.62,.95); NU=(.13,.14,.18); GR=(.8,.83,.86)
_n=lambda s:''.join(ch for ch in _u.normalize('NFD',s.lower()) if ch.isalnum())
def mt(E,i,mot,nb=1,fin=False):
    """instant où le mot est dit dans la phrase i (nb-ième fois)"""
    for x,a,b in E.mots[i-1]:
        if _n(x).startswith(_n(mot)):
            nb-=1
            if nb==0: return b if fin else a
    return E.T(i,.5)
def app(t,t0,d=.3):          # apparition avec petit rebond
    k=(t-t0)/d
    return 0 if k<=0 else (1 if k>=1.4 else min(1.12,ez(k)*1.12) if k<1 else 1.12-.12*ez((k-1)/.4))
def rr(d,x,y,w,h,r,fill,lw=9):
    c=d.c; c.new_path(); [c.arc(X,Y,r,a*pi/2,(a+1)*pi/2) for X,Y,a in((x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2),(x+w-r,y+r,3))]; c.close_path(); d._p(fill,None,lw)
def peint(d,h): d.c.set_source_rgb(*(hexc(h) if isinstance(h,str) else h)); d.c.paint()
def table(d,h=690,col="D9B382"): d.L([(-20,h),(1100,h),(1100,960),(-20,960)],8,None,True,hexc(col))
def coche(d): d.O(0,0,62,(.25,.75,.4)); d.L([(-28,2),(-6,26),(32,-22)],16,WH)
def croix(d): d.O(0,0,62,RO); d.L([(-24,-24),(24,24)],15,WH); d.L([(24,-24),(-24,24)],15,WH)
def bandeau(d,txt,s=70,col=JA,ink=INK):
    c=d.c; c.select_font_face(FT,0,1); c.set_font_size(s); w=c.text_extents(txt)[4]/2+34; d.R(-w,-s*1.0,2*w,s*1.42,col); d.T(txt,0,0,s,ink,FT,True)
def fl(d,x0,y0,x1,y1,w=16,col=RO):
    a=math.atan2(y1-y0,x1-x0); d.L([(x0,y0),(x1,y1)],w,col); d.L([(x1+26*cos(a),y1+26*sin(a)),(x1+34*cos(a+2.3),y1+34*sin(a+2.3)),(x1+34*cos(a-2.3),y1+34*sin(a-2.3))],0,0,True,col)
def doigt(d,L=330):
    """index, bout du doigt en 0,0, la main vers le bas"""
    c=d.c
    for w,co in((104,INK),(88,SK)): c.set_line_cap(1); c.set_line_width(w); c.set_source_rgb(*co); c.move_to(0,48); c.line_to(0,L); c.stroke()
    d.S([(-24,20),(-22,2),(0,-4),(22,2),(24,20),(0,34)],5,None,True,(1,.93,.88))
def gars(d,x,y,po,t,k=1,**q): perso(d,x,y,pose(po,t*RATE.get(po,2)),q.pop('age',27),k=k,pied=2,haut=q.pop('haut',(.95,.55,.45)),**q)
def suite(d,t0,fn,y=560):
    t=d.t; peint(d,JA); k=app(t,t0); d.at(540,170,lambda d:d.T("La prochaine fois…",0,0,84,INK,FT,True),max(.05,k)); d.at(540,y+6*sin(t*5),fn,max(.001,app(t,t0+.35)),1,.03*sin(t*4))
def bulle2(d,txt,s=60): bulle(d,txt,s)
# ================= 2 : les bosses de la main =================
MOIS=[("Janv.",31),("Fév.",28),("Mars",31),("Avril",30),("Mai",31),("Juin",30),("Juil.",31),("Août",31),("Sept.",30),("Oct.",31),("Nov.",30),("Déc.",31)]
def poing(d):
    p=[(130,900),(120,620),(150,470),(205,405),(270,400),(330,470),(360,492),(390,462),(430,375),(500,372),(545,465),(572,490),(602,462),(645,380),(712,384),(752,470),(778,498),(806,476),(850,412),(905,425),(945,500),(955,650),(945,900)]
    d.S(p,11,None,True,SK); [d.S([(x,560),(x+3,680),(x-4,790)],7,mix(SK,INK,.45)) for x in(352,572,785)]
    d.S([(945,640),(1010,690),(1000,790),(940,840)],10,None,False,SK)
XB=[238,466,680,880]; XC=[360,572,778]
def pos_mois(i):
    j=i if i<7 else i-7; return (XB[j//2],392 if j//2!=0 and j//2!=3 else 408) if j%2==0 else (XC[j//2],486)
def h2(E):
    T=E.T; E.tint=hexc("BFE3F5"); E.bas=["coverr-kitten-yawning-488.mp4","coverr-a-kitten-yawning-6535.mp4","coverr-a-red-cat-in-a-fabric-pet-house-6867.mp4","coverr-kitten-yawning-488.mp4"]
    a5=mt(E,5,"ainsi"); q=[T(3),T(4),T(5),mt(E,5,"avril"),a5,a5+.35,T(6),mt(E,7,"aout"),0,0,0,0]
    q[8]=T(7,1)-.1; q[9]=q[8]+.25; q[10]=q[9]+.25; q[11]=q[10]+.25; E.fx=[(x,'pop') for x in q]+[(T(8),'ding')]
    def back(d):
        t=d.t; peint(d,"BFE3F5")
        if t<T(2)-.05:
            d.at(300,420,lambda d:(d.R(-170,-190,340,370,WH),d.R(-170,-190,340,90,RO),d.T("30",0,120,190,INK,FT,True)),1.05 if int(t*2.5)%2 else .92,1,-.06)
            d.at(780,420,lambda d:(d.R(-170,-190,340,370,WH),d.R(-170,-190,340,90,RO),d.T("31",0,120,190,INK,FT,True)),.92 if int(t*2.5)%2 else 1.05,1,.06); d.T("ou",540,440,70,INK,FT,True); return
        if t>T(9)-.05: return suite(d,T(9),lambda d:(mains(d,0,0,.62)))
        k=ez((t-T(2))/.5); d.c.save(); d.c.translate(0,520*(1-k)); poing(d); d.c.restore()
        if t<T(3)-.05:
            z=mt(E,2,"bosses"); [d.at(x,300-20*abs(sin(t*6)),lambda d:fl(d,0,-70,0,10),app(t,z+.1*i)) for i,x in enumerate(XB) if t>z+.1*i]; return
        deb=7 if t>q[7]-.03 else 0
        for i in range(deb,12 if deb else 7):
            if t>=q[i]-.03 and q[i]:
                x,y=pos_mois(i); nom,j=MOIS[i]; b=j==31; hy=y-(150 if b else 30); neuf=not any(t>=q[z] and q[z]>q[i] for z in range(deb,12)); 
                d.O(x,y+(6 if b else 4),15,JA if b else BL)
                d.at(x,(238 if b else 640),lambda d:(d.O(0,-14,80,JA if b else BL,None,8 if neuf else 5),d.T(nom,0,-6,44,INK,FT,True),d.T(str(j) if i!=1 else "28/29",0,38,40 if i!=1 else 34,INK,FT,True)),app(t,q[i])*(1.12 if neuf else .94)); d.L([(x,322) if b else (x,540),(x,y-12) if b else (x,y+24)],5)
        if T(7)<=t<q[7]: d.S([(880,250),(560,90),(260,230)],14,RO); fl(d,300,195,262,236)
        if t>T(8): d.at(540,96,lambda d:bandeau(d,"Bosse = 31 jours",62),app(t,T(8)))
    E.back=back
# ================= 3 : la table de neuf =================
def mains(d,plie=0,kp=1,k=1,nums=True,lum=()):
    """dix doigts vus de dos ; plie = n° du doigt baissé, kp de 0 à 1"""
    c=d.c; c.save(); c.scale(k,k); H=[(-428,-60,250,-.16),(-352,-105,315,-.06),(-268,-118,340,0),(-184,-100,305,.07),(-62,60,215,.72)]
    for cote in(0,1):
        for w,co in((0,INK),(-14,SK)):
            c.set_line_cap(1); c.set_source_rgb(*co); 
            for i,(x,y,h,r) in enumerate(H):
                n=i+1 if cote==0 else 10-i; s=1 if cote==0 else -1; hh=h*(1-.78*kp) if n==plie else h; c.set_line_width((74 if i<4 else 78)+w); x0,y0=(s*x,y+70) if i<4 else (s*-150,150); c.move_to(x0,y0); c.line_to(x0+s*(hh+(-70 if n!=plie else 0))*sin(r),y0-(hh-70+70*(n==plie))*cos(r)*(1 if n!=plie else .9)); c.stroke()
        s=1 if cote==0 else -1; d.S([(s*-466,20),(s*-440,240),(s*-400,330),(s*-220,330),(s*-150,220),(s*-140,60),(s*-200,-10),(s*-330,-20)],0,0,True,SK); d.S([(s*-466,0),(s*-452,190),(s*-400,330),(s*-396,420)],8); d.S([(s*-140,196),(s*-210,320),(s*-212,420)],8); d.L([(s*-396,330),(s*-212,330),(s*-212,430),(s*-396,430)],0,0,True,SK)
    if nums:
        for i,(x,y,h,r) in enumerate(H):
            for cote in(0,1):
                n=i+1 if cote==0 else 10-i; s=1 if cote==0 else -1
                if n==plie and kp>.5: continue
                x0,y0=(s*x,y+70) if i<4 else (s*-150,150); X,Y=x0+s*(h-70)*sin(r),y0-(h-70)*cos(r); 
                if n in lum: d.O(X,Y,32,JA if n<plie else BL)
                d.T(str(n),X,Y+15,42,INK,FT,True)
    c.restore()
def h3(E):
    T=E.T; E.tint=hexc("D8F0D2"); E.bas=["coverr-chocolate-candies-falling-9959.mp4","coverr-mixing-dough-6315.mp4","coverr-making-cotton-candy-626.mp4"]
    b1,b2=mt(E,3,"baisse"),mt(E,6,"baisse"); dr1,dr2=mt(E,4,"droite"),mt(E,7,"droite"); r1,r2=T(5,.45),mt(E,7,"soixante"); E.fx=[(b1+.2,'pop'),(b2+.2,'pop'),(r1,'ding'),(r2,'ding'),(T(8),'pop')]
    def back(d):
        t=d.t; peint(d,"D8F0D2")
        if t<T(2)-.05:
            gars(d,300,820,'think',t,1.15,eyes='O' if t<1.6 else 'o'); [d.O(360+14*i,430+((t*160+70*i)%170),9,(.5,.78,.98)) for i in range(3)]; d.R(560,170,440,400,hexc("2F5D50"),None,14); d.T("9 × 7 = ?",780,330,84,WH,FT,True); d.T("9 × 8 = ?",780,470,84,WH,FT,True); return
        if t>T(9)-.05: return suite(d,T(9),lambda d:d.at(0,60,boite,1.1))
        mo=520*(1-ez((t-T(2))/.5)); lum=()
        if t<T(3): c=int((t-T(2))/max(.2,(T(2,1)-T(2)))*10)+1; lum=(min(10,c),); pl,kp=0,0
        elif t<T(6): pl,kp=3,ez((t-b1)/.35); lum=tuple(range(1,3) if t>T(4) else ())+tuple(range(4,11) if t>dr1 else ())
        elif t<T(8): pl,kp=7,ez((t-b2)/.35); lum=tuple(range(1,7) if t>T(7) else ())+tuple(range(8,11) if t>dr2 else ())
        else: f=(t-T(8))/.42; pl,kp=int(f)%10+1,ez((f%1)*3); lum=tuple(range(1,11))
        d.at(540,470+mo,lambda d:mains(d,pl,kp,1.02,True,lum if pl else ()))
        if not pl and lum: 
            x=lum[0]; d.at(540,800,lambda d:bandeau(d,str(x),90),1)
        if T(3)<=t<r1-.3: d.at(540,790,lambda d:bandeau(d,"9 × 3",78),app(t,T(3)))
        if T(4)<=t<T(6): d.at(170,850,lambda d:bandeau(d,"2",92),app(t,T(4))); t>dr1 and d.at(910,850,lambda d:bandeau(d,"7",92,BL),app(t,dr1))
        if T(5)<=t<T(6): d.at(540,790,lambda d:bandeau(d,"9 × 3 = 27",66),app(t,r1-.3))
        if T(6)<=t<T(8): d.at(540,790,lambda d:bandeau(d,"9 × 7" if t<r2 else "9 × 7 = 63",66),app(t,T(6)) if t<r2 else app(t,r2))
        if T(7)<=t<T(8): d.at(170,850,lambda d:bandeau(d,"6",92),app(t,T(7))); t>dr2 and d.at(910,850,lambda d:bandeau(d,"3",92,BL),app(t,dr2))
        if t>=T(8): d.at(540,790,lambda d:bandeau(d,f"9 × {pl} = {9*pl}",66),1)
    E.back=back
# ================= 4 : la boîte d'alu =================
AL=(.82,.85,.90)
def boite(d,ouv=0,txt="ALU",col=BL,feuille=0,lang=0,rouleau=True):
    """boîte 640x170 vue de trois quarts ; feuille = longueur tirée ; lang = languette enfoncée"""
    d.L([(-320,-85),(-250,-165),(390,-165),(320,-85)],8,None,True,mix(col,INK,.35))
    if rouleau: d.L([(-262,-128),(330,-128)],44,INK); d.L([(-262,-128),(330,-128)],34,AL)
    if feuille>0: d.L([(-255,-130),(325,-130),(325+20*sin(d.t*7),-130-feuille),(-255+20*sin(d.t*7+1),-130-feuille)],7,None,True,AL); [d.L([(-200+130*i,-140),(-170+130*i,-120-feuille)],4,WH) for i in range(4)]
    d.R(-320,-85,640,170,col); d.L([(320,-85),(390,-165),(390,5),(320,85)],8,None,True,mix(col,INK,.18)); d.T(txt,0,32,96,WH,FT,True); d.L([(-300,58),(300,58)],5,WH)
    if lang>0: d.O(355,-42,17,NU,None,5,26)
def bout(d,k=0):
    """petit côté de la boîte, vu de face, languette enfoncée de k"""
    d.R(-230,-230,460,460,BL); d.R(-200,-200,400,400,mix(BL,WH,.25),None,4)
    if k<=0: 
        for i in range(12): a=pi*i/11; d.O(-85*cos(a),20-0+95*sin(a)*1.0,5,INK,0)
        d.L([(-85,20),(-85,-50)],6); d.L([(85,20),(85,-50)],6); d.L([(-85,-50),(85,-50)],6)
    else: d.S([(-85,-50),(-85,20),(-60,88),(0,115),(60,88),(85,20),(85,-50)],7,None,True,NU); d.S([(-85,-50),(-80,-50+60*(1-k)),(0,-50+150*(1-k)),(80,-50+60*(1-k)),(85,-50)],7,None,True,mix(BL,WH,.45))
def h4(E):
    T=E.T; E.tint=hexc("FBE3C8"); E.bas=["coverr-woman-making-pottery-3410.mp4","coverr-woman-making-a-clay-pot-190.mp4"]; s1=mt(E,1,"saute"); p1=mt(E,5,"cote"); p2=mt(E,5,"autre"); E.fx=[(s1,'boing'),(s1+1.0,'boum'),(T(2),'pop'),(p1,'pop'),(p2,'pop'),(T(6),'ding')]
    def back(d):
        t=d.t; peint(d,"FBE3C8")
        if t<T(2)-.05:
            table(d); k=ez((t-.4)/(s1-.4)); 
            if t<s1: d.at(500,600,boite,1,1,.02*sin(t*30)*k,0,"ALU",BL,60+330*k)
            else:
                u=t-s1; d.at(500,600,lambda d:boite(d,rouleau=False)); y=470-900*u+1050*u*u; y=min(y,650); r=2.2*min(u,1.0); d.at(500+260*min(u,1.05),y,lambda d:(d.L([(-296,0),(296,0)],52,INK),d.L([(-296,0),(296,0)],40,AL),d.S([(290,0),(360,60),(340,150),(420,210)],26,AL)),1,1,r)
                u>.9 and d.at(860,250,croix,app(t,s1+1.0))
        elif t<T(3)-.05: table(d); d.at(500,600,boite,1.05); d.at(540,250,lambda d:d.T("?",0,60,230,RO,FT,True),app(t,T(2))*(1+.06*sin(t*7)))
        elif t<T(4)-.05:
            table(d); d.at(500,600,boite,1.05); b=.5+.5*sin(t*9); fl(d,1010,300,935,480,18); fl(d,60,300,135,480,18); d.at(540,240,lambda d:bandeau(d,"les 2 petits côtés",70),app(t,T(3)))
        elif t<T(6)-.05:
            z=.75+.35*ez((t-T(4))/.6); k=0 if t<p1 else ez((t-p1)/.3); two=t>p2-.25
            if two: k=0 if t<p2 else ez((t-p2)/.3)
            gl=ez((t-p2+.25)/.25) if two else 0; X=540+(1100*(1-gl) if two else 0); d.at(X,430,bout,z*1.12,-1 if two else 1,0,k)
            if t>T(5): a=max(p1,T(5)+.3) if not two else p2; o=150*(1-ez((t-T(5))/(max(.2,a-T(5))))) if not two else 150*(1-ez((t-p2+.25)/.25)); d.at(X+20,470+o,doigt,1.15)
            elif t>mt(E,4,"languette"): fl(d,860,230,690,400,18); d.at(790,170,lambda d:bandeau(d,"languette",64),app(t,mt(E,4,"languette")))
            t>T(5) and d.at(160,130,lambda d:bandeau(d,"2 / 2" if two else "1 / 2",64),app(t,T(5)))
        elif t<T(7)-.05:
            table(d); f=120+260*(.5-.5*cos((t-T(6))*2.4)); d.at(500,600,boite,1.05,1,0,0,"ALU",BL,f,1); d.at(120,560,lambda d:fl(d,-70,0,20,0),1); d.at(910,200,coche,app(t,T(6)+.2)*1.2); d.at(930,556,lambda d:fl(d,90,0,0,0),1)
        elif t<T(8)-.05:
            table(d,800); [d.at(480,y,boite,.86*max(.001,app(t,t0)),1,0,0,x,co,0,1) for y,x,co,t0 in((230,"ALU",BL,T(7)-.4),(480,"FILM",hexc("E88BA8"),mt(E,7,"film")),(730,"CUISSON",hexc("D9A15B"),mt(E,7,"papier")))]
        else: suite(d,T(8),lambda d:(note(d,1,.8),))
    E.back=back
# ================= 5 : la note collante =================
JN=(1,.93,.45)
def note(d,k=1,cour=0,txt="Acheter|du pain",col=JN):
    """note 300x300 collée en haut ; cour : bas qui rebique"""
    b=150-95*cour; 
    if cour>0: d.L([(-150,-150),(150,-150),(165,170),(-135,170)],0,0,True,(0,0,0)) if False else None; d.S([(-140,b+10),(0,b+34),(170,b+10)],14,(.72,.72,.74))
    d.L([(-150,-150),(150,-150),(150,b),(-150,b)],8,None,True,col); 
    for i,x in enumerate(txt.split("|")): d.T(x,0,-40+62*i-10*cour,56) if -40+62*i<b-150*cour-8 else None
    if cour>0: h=120*cour; d.S([(-150,b),(-158,b-h*.6),(-140,b-h),(0,b-h-8),(142,b-h),(160,b-h*.6),(150,b)],8,None,True,mix(col,(.75,.55,.1),.3))
def bloc(d): [d.R(-150+6*i,-150+8*i,300,300,mix(JN,(.6,.45,.1),.12*(i%2+.5))) for i in range(5,-1,-1)]
def h5(E):
    T=E.T; E.tint=hexc("CFE0F7"); E.bas=["coverr-black-kitten-cleaning-its-paws-6810.mp4","coverr-a-beautiful-cat-licks-itself-381.mp4","coverr-cat-eating-grass-1749.mp4"]; ft=mt(E,1,"finit"); E.fx=[(ft+.1,'vent'),(mt(E,2,"mauvais"),'boum'),(T(4),'pop'),(T(6),'ding'),(T(7),'pop')]
    def back(d):
        t=d.t; peint(d,"CFE0F7"); 
        if t<T(2)-.05:
            table(d,790,"C9A27A"); k=ez((t-.4)/1.3); 
            if t<ft: d.at(540,400,note,1.25,1,0,1,.75*k)
            else: u=t-ft; y=min(400+520*u*u+60*u,770); d.at(540+120*sin(u*3.2),y,note,1.25,1,.5*sin(u*3.4),1,.75)
        elif t<T(4)-.05:
            d.at(540,450,bloc,1.55); k=ez((t-T(3))/(T(3,.75)-T(3))) if t>T(3) else 0; d.at(540,450,lambda d:note(d,1,max(0,k)*1.15,""),1.55)
            if t<T(3): d.at(870,220,croix,app(t,mt(E,2,"mauvais"))*1.3)
            fl(d,940,680,940,680-300*(.4+.6*((t*.9)%1)),20); d.at(540,130,lambda d:bandeau(d,"de bas en haut",66,RO,WH),app(t,T(2)))
            if t>T(3): d.at(540,650-210*k,doigt,1)
        elif t<T(5)-.05:
            d.at(540,430,bloc,1.55); k=ez((t-T(4)-.5)/(T(4,.95)-T(4)-.5)); x0=540-232; w=465; xp=x0+w*.8*k
            d.L([(xp,198),(x0+w,198),(x0+w,662),(xp,662)],8,None,True,JN); 
            if k>.02: d.L([(xp,198),(xp+min(170,w*.5*k),170),(xp+min(170,w*.5*k),634),(xp,662)],8,None,True,mix(JN,WH,.45))
            fl(d,250,760,250+520*(.3+.7*((t*.9)%1)),760,20,VE); d.at(540,125,lambda d:bandeau(d,"sur le côté",70,(.6,.9,.6)),app(t,T(4))); d.at(xp+min(150,w*.5*k),560,doigt,.9)
        elif t<T(6)-.05:
            d.L([(540,90),(540,800)],6,WH); [d.L([(x,170),(x,720)],16,(.55,.6,.7)) for x in(170,700)]; d.S([(186,220),(200,330),(240,430),(330,500),(420,510)],16,mix(JN,(.7,.5,.1),.35)); d.L([(716,220),(722,560)],16,mix(JN,(.7,.5,.1),.35)); d.at(400,250,croix,app(t,T(5))); d.at(890,250,coche,app(t,mt(E,5,"plate"))); d.T("de profil",290,790,56); d.T("de profil",810,790,56)
        elif t<T(7)-.05:
            d.at(540,430,note,1.5,1,.012*sin(t*9)); d.at(850,190,coche,app(t,T(6)+.2)*1.2); [d.S([(60,260+130*i),(150,240+130*i),(230,262+130*i)],7,WH) for i in range(3)]
        elif t<T(8)-.05:
            [d.at(x,y,note,.98*max(.001,app(t,T(7)-.3+.2*i)),1,r,1,0,tx,co) for i,(x,y,r,tx,co) in enumerate(((230,300,-.05,"Appeler|Mamie",JN),(560,330,.03,"Rendez-|vous 14 h",(.75,.93,.65)),(880,300,-.02,"Arroser|les plantes",(1,.75,.78))))]; table(d,740,"C9A27A"); d.at(540,650,lambda d:bandeau(d,"rien par terre !",62),app(t,mt(E,7,"plus")))
        else: suite(d,T(8),lambda d:d.at(0,40,phone,.78,1,0,"",0,0,True))
    E.back=back
# ================= 6 : la barre d'espace =================
def phone(d,msg="",cur=0,gris=0,q=False):
    rr(d,-300,-356,600,710,46,NU,10); d.R(-272,-325,544,650,WH,None,5)
    if msg:
        d.R(-250,-300,500,120,(.86,.93,1),None,5); c=d.c; c.select_font_face(FT,0,0); c.set_font_size(46); w=c.text_extents(msg)[4]; c.move_to(-w/2,-222); c.set_source_rgb(*INK); c.show_text(msg); cx=-w/2+c.text_extents(msg[:cur])[4]+c.text_extents(msg[:cur] or " ")[0]*0
        c.new_path()
        if int(d.t*3)%2 or gris: d.L([(cx,-270),(cx,-205)],8,RO)
        d.cur=cx
    for r,L in enumerate(("azertyuiop","qsdfghjklm","wxcvbn")):
        for i,ch in enumerate(L):
            x=-245+49*i+(98 if r==2 else 0); d.R(x+2,-150+100*r,45,84,mix((.93,.94,.96),(.80,.82,.86),gris),None,4)
            if not gris: d.T(ch,x+25,-95+100*r,40,INK,FT)
    d.R(-150,155,300,86,JA if gris or q else (.93,.94,.96),None,6); d.T("espace" if not q else "?",0,212,44,INK,FT,q); d.R(-245,155,85,86,(.85,.87,.9),None,4); d.R(160,155,85,86,(.85,.87,.9),None,4); 
def h6(E):
    T=E.T; E.tint=hexc("E4D8F7"); E.bas=["coverr-painting-cardboard-orange-8794.mp4","coverr-painting-cardboard-yellow-2251.mp4","coverr-electric-mixer-6962.mp4"]; r2=mt(E,2,"encore"); E.fx=[(T(2),'boum'),(r2,'boum'),(T(3,.6),'pop'),(T(5),'ding'),(T(6,.8),'ding')]
    A,B="On mange à midu ?","On mange à midi ?"; n=len("On mange à midu")
    def back(d):
        t=d.t; peint(d,"E4D8F7"); z=1.16; Y=440
        if t>T(8)-.05: return suite(d,T(8),lambda d:d.at(0,0,fenetre,.62,1,0,3,0,0,1))
        if t>T(7)-.05:
            for i,(nm,x) in enumerate((("iPhone",300),("Android",780))): d.at(x,400,phone,.72*max(.001,app(t,T(7) if i==0 else mt(E,7,"beaucoup"))),1,0,B,n,1); d.at(x,770,lambda d:bandeau(d,nm,58),app(t,T(7) if i==0 else mt(E,7,"beaucoup")))
            return
        if t<T(3)-.05:
            cur=len(A) if t<T(2) else (6 if t<r2 else 12); d.at(540,Y,phone,z,1,0,A,cur,0); u=t-(T(2) if t<r2 else r2); 
            x,y=(560+90*sin(t*2),300+60*sin(t*3)) if t<T(2) else ((480,215+max(0,60-400*u)) if t<r2 else (640,215+max(0,60-400*u))); d.at(x,y,doigt,1.05); 
            if t>T(2): d.at(860,150,croix,app(t,T(2) if t<r2 else r2)*1.2)
            return
        g=1 if t>T(4) else 0; k0=mt(E,4,"glisse"); 
        if t<T(6): kk=.5+.5*sin((t-k0)*2.2-pi/2) if t>k0 else 0; cur=len(B)-int(round(kk*13)) if t>k0 else 17; m=A
        else: k=ez((t-T(6))/(.55*(T(6,1)-T(6)))); cur=17-int(round(k*2)); m=A if t<T(6,.8) else B; kk=.15*k
        cur=max(1,min(cur,len(m))); d.at(540,Y,phone,z,1,0,m,cur,g); fx=540-170*kk+(60 if t>T(3) else 0); dy=200*(1-ez((t-T(3,.4))/.4)) if t<T(4) else 0
        d.at(fx,Y+200*z+20+dy,doigt,1.0)
        if g and t<T(5): fl(d,540,Y+130*z,400,Y+130*z,14); fl(d,560,Y+130*z,700,Y+130*z,14)
        if t>T(6,.8): d.at(900,150,coche,app(t,T(6,.8))*1.2)
    E.back=back
# ================= 7 : l'onglet fermé =================
ONG=[("Recettes",hexc("F6B26B")),("Vacances",hexc("6FA8DC")),("LE BON !",hexc("93C47D"))]
def page(d,i):
    n,c=ONG[i]; d.R(-430,-150,860,430,mix(c,WH,.65),0); 
    if i==0: d.O(-230,50,120,WH); d.O(-230,50,70,RO); [d.L([(0,-40+60*j),(330,-40+60*j)],12,c) for j in range(4)]
    if i==1: d.L([(-430,280),(-180,-40),(0,130),(160,-90),(430,280)],7,None,True,c); d.O(300,-60,48,JA)
    if i==2: d.S([(0,170),(-150,20),(-90,-80),(0,-10),(90,-80),(150,20)],10,None,True,RO); d.T("super important",0,255,56,INK,FT,True)
def fenetre(d,n=3,act=2,ferme=0,q=0):
    """fenêtre 880x640 ; n onglets ; ferme : fermeture du dernier (0 à 1)"""
    d.R(-440,-320,880,610,WH,None,9); d.R(-440,-320,880,96,(.82,.84,.88)); 
    for i in range(n):
        w=250; k=1-(ferme if i==n-1 else 0); 
        if k<.05: continue
        x=-420+i*265; d.R(x,-306+82*(1-k),w*k,82*k,ONG[i][1] if i==act else mix(ONG[i][1],WH,.5),None,6)
        if k>.9: d.T(ONG[i][0] if not q else "?",x+105,-252,40,INK,FT,True); d.T("×",x+226,-250,48,RO if i==n-1 else INK,FT,True)
    d.R(-420,-212,840,46,(.93,.94,.96),None,5); page(d,act) if not q else d.T("???",0,130,220,INK,FT,True)
def touche(d,txt,k=0,w=250): d.R(-w/2,-80+16,w,170,(.55,.58,.65)); d.R(-w/2,-90+22*k,w,160,mix(WH,JA,k)); d.T(txt,0,10+22*k,58 if len(txt)>2 else 96,INK,FT,True)
def h7(E):
    T=E.T; E.tint=hexc("CFEDEA"); E.bas=["coverr-a-dog-snifiing-and-scratching-its-back-on-the-grass-1326.mp4","coverr-close-up-of-bichon-frise-dog-553.mp4"]; cl_=mt(E,1,"moment"); k1,k2,k3=mt(E,3,"controle"),mt(E,3,"majuscule"),mt(E,3,"lettre"); E.fx=[(cl_,'pop'),(cl_+.35,'boum'),(k1,'pop'),(k2,'pop'),(k3,'pop'),(T(4),'ding'),(T(5),'ding')]
    def back(d):
        t=d.t; peint(d,"CFEDEA")
        if t<T(3)-.05:
            f=ez((t-cl_)/.3); d.at(540,470,fenetre,1.05,1,0,3 if f<1 else 2,2 if f<.5 else 1,f if f<1 else 0); 
            if t<cl_: x=540+1.05*(-420+530+226); k=ez((t-.6)/(cl_-.7)); d.at(760+(x-760)*k,560+(215-560)*k,lambda d:d.L([(0,0),(0,62),(16,48),(28,74),(40,68),(28,42),(48,42)],6,None,True,WH),1.3)
            elif t<T(2): d.at(540,300,lambda d:bandeau(d,"NOOON !",110,RO,WH),app(t,cl_+.3)*(1+.03*sin(t*30)))
            else: d.at(540,470,lambda d:bandeau(d,"pas de panique",84),app(t,T(2)))
        elif t<T(4)-.05:
            for x,tx,t0,w in((215,"Ctrl",k1,280),(560,"Maj ⇧" if False else "Maj",k2,280),(880,"T",k3,210)): d.at(x,430,touche,1.1*max(.001,app(t,T(3)-.2)),1,0,tx,ez((t-t0)/.15),w)
            d.T("+",390,455,90,INK,FT,True); d.T("+",735,455,90,INK,FT,True)
            t>k3+.6 and d.at(540,740,lambda d:bandeau(d,"en même temps",66),app(t,k3+.6))
        elif t<T(6)-.05:
            two=t>T(5); f=1-ez((t-(T(5)+.3 if two else T(4)+.1))/.35)
            if not two: d.at(540,470,fenetre,1.05,1,0,3 if f<1 else 2,2 if f<.5 else 1,f)
            else: d.at(540,470,fenetre,1.05,1,0,3,2 if f>.5 else 0,0); d.at(540-440+330,190,lambda d:None); f<.5 and d.at(540,520,lambda d:bandeau(d,"et encore un !",76),app(t,T(5)+.5))
            not two and f<.3 and d.at(890,640,coche,app(t,T(4)+.4)*1.3)
        elif t<T(7)-.05:
            z=mt(E,6,"commande"); s=ez((t-z)/.35)
            d.at(230,430,touche,1.05,1,0,"Ctrl" if s<.5 else "Cmd ⌘" if False else "Cmd",s,290); d.at(570,430,touche,1.05,1,0,"Maj",0,280); d.at(885,430,touche,1.05,1,0,"T",0,210); d.T("+",400,455,90,INK,FT,True); d.T("+",745,455,90,INK,FT,True); d.at(540,190,lambda d:bandeau(d,"sur Mac",74),app(t,T(6)))
        elif t<T(8)-.05: [d.at(x,y,fenetre,.5*max(.001,app(t,T(7)-.25+.2*i)),1,0,3,a,0) for i,(x,y,a) in enumerate(((290,260,0),(790,260,1),(540,630,2)))]; d.at(910,660,coche,app(t,T(7)+.6)*1.3)
        else: suite(d,T(8),lambda d:gateau(d,1,part=1))
    E.back=back
# ================= 8 : couper un gâteau =================
GL,MI,FR=(.98,.74,.80),(.99,.90,.66),(.90,.25,.32)
def gateau(d,k=1,part=0,sec=0,ecart=0,croisee=0,tr=0,R=230,masque=False):
    """gâteau rond vu de dessus. part : triangle enlevé. ecart : demi-écart entre les 2 moitiés. tr : tranche du milieu qui s'en va (0 à 1)"""
    c=d.c; c.save(); c.scale(k,k)
    def deco():
        [d.O(R*.72*cos(a),R*.72*sin(a),24,WH,None,5) for a in [i*pi/5+.31 for i in range(10)]]; [d.O(R*.72*cos(a),R*.72*sin(a)-6,13,FR,None,4) for a in [i*pi/5+.31 for i in range(10)]]
    if part:
        a0,a1=-.35,.45; pts=[(0,0)]+[(R*cos(a),R*sin(a)) for a in np.linspace(a1,2*pi+a0,40)]; d.L(pts,10,None,True,GL); c.save(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.clip(); deco(); c.restore()
        co=mix(MI,(.62,.45,.25),sec); [d.L([(0,0),(R*cos(a),R*sin(a))],26,INK) for a in(a0,a1)]; [d.L([(0,0),(R*cos(a),R*sin(a))],15,co) for a in(a0,a1)]
        if sec>.4: [d.L([(R*f*cos(a)-10,R*f*sin(a)-10),(R*f*cos(a)+9,R*f*sin(a)+9)],4,(.4,.26,.12)) for a in(a0,a1) for f in(.3,.5,.7,.88)]
    else:
        def moitie(s,e):          # demi-gâteau, la tranche du milieu (2*T) étant déjà partie
            Tm=34; c.save(); c.translate(s*e,0); X=np.linspace(-1,1,30); pts=[(s*(Tm+(R*cos(pi/2*z)-Tm if R*cos(pi/2*z)>Tm else 0)),R*sin(pi/2*z)) for z in X]; c.translate(-s*Tm,0); d.L(pts,10,None,True,GL); c.save(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.clip(); deco(); c.restore()
            if e>3: d.L([(s*Tm,-R+12),(s*Tm,R-12)],24,INK); d.L([(s*Tm,-R+12),(s*Tm,R-12)],14,MI)
            c.restore()
        if ecart or tr or croisee:
            moitie(1,ecart); moitie(-1,ecart)
            if tr<1 and tr>=0 and ecart>3 and not masque: d.at(0,-560*tr,lambda d:(d.R(-28,-R+6,56,2*R-12,MI),d.L([(-28,-R+6),(28,-R+6)],14,GL),d.L([(-28,R-6),(28,R-6)],14,GL)))
        else: d.O(0,0,R,GL,None,10); deco()
    c.restore()
def couteau(d): d.L([(-12,0),(-12,-250),(10,-290),(16,0)],7,None,True,(.85,.88,.92)); d.R(-20,0,42,130,(.45,.3,.22))
def assiette(d,r=310): d.O(0,0,r,WH,None,9); d.O(0,0,r-36,None,(.75,.8,.86),5)
def h8(E):
    T=E.T; E.tint=hexc("FFE9D6"); E.bas=["coverr-woman-sprinkling-flour-on-dough-2830.mp4","coverr-pouring-milk-into-the-dough-8496.mp4","coverr-mixing-dough-6315.mp4"]; c1=mt(E,1,"triangle"); l1=mt(E,1,"lendemain"); m1=mt(E,5,"mange"); r1=mt(E,5,"recolles"); E.fx=[(c1,'pop'),(l1+.6,'boum'),(T(4,.7),'pop'),(r1+.4,'pop'),(T(6),'ding'),(T(7,.4),'pop')]
    def back(d):
        t=d.t; peint(d,"FFE9D6"); X,Y=540,450
        if t<T(3)-.05:
            d.at(X,Y,assiette); s=ez((t-l1)/.8); d.at(X,Y,gateau,1,1,0,1,1 if t>c1 else 0,s)
            if t<c1: k=ez((t-.4)/max(.2,c1-.4)); d.at(X+260*k,Y+30*k,couteau,1,1,-1.2)
            elif t<l1: d.at(X+230+260*ez((t-c1)/.8),Y+20,lambda d:d.L([(-150,0),(60,-70),(76,0),(60,86)],9,None,True,GL))
            if t>T(2): [d.S([(X+400+30*sin(t*4+i),Y-60+70*i),(X+300,Y-50+66*i),(X+215,Y-34+52*i)],8,(.45,.7,.95)) for i in range(3)]; d.at(890,Y-150,lambda d:d.T("air",0,0,70,(.25,.5,.85),FT,True),app(t,T(2)))
            elif t>l1: d.at(540,110,lambda d:bandeau(d,"tout sec…",70,RO,WH),app(t,l1+.6))
        elif t<T(4)-.05:
            table(d,800,"C9A27A"); P(d,380,800,'think',k=1.12) if False else perso(d,380,800,pose('point',0),68,k=1.35,pied=2,haut=(.30,.32,.42),acc=()); d.at(760,430,gateau,.9); d.at(400,140,lambda d:bandeau(d,"Angleterre, 1906",66),app(t,T(3)))
            [d.L([(700+x,150),(700+x,700)],7,RO) for x in(26,94) if t>mt(E,3,"mieux")]
        elif t<T(5)-.05:
            k=ez((t-T(4)-.3)/(T(4,.95)-T(4)-.3)); d.at(X,Y,assiette); d.at(X,Y,gateau); 
            for x,u in((-34,min(1,k*2)),(34,max(0,k*2-1))): u>0 and d.L([(X+x,Y-226),(X+x,Y-226+452*u)],9,INK)
            x,u=(-34,k*2) if k<.5 else (34,k*2-1); d.at(X+x,Y-226+452*min(1,u)+0,couteau,1.0)
        elif t<T(7)-.05:
            tr=ez((t-m1)/.8); rc=ez((t-r1)/.5); d.at(X,Y,assiette); d.at(X,Y,gateau,1,1,0,1,0,0,34*(1-rc) if rc<1 else 0,1,tr)
            if t<r1 and tr>.5: gars(d,900,800,'cheer',t,.8,eyes='^')
            if m1+.2<t<r1+.6: fl(d,170,Y,250,Y,18); fl(d,910,Y,830,Y,18) if tr<=.5 else None
            if t>T(6): d.at(880,190,coche,app(t,T(6))*1.3); d.at(540,120,lambda d:bandeau(d,"moelleux !",74),app(t,mt(E,6,"moelleux")))
        elif t<T(8)-.05:
            d.at(X,Y,assiette); a=ez((t-T(7,.1))/.6)*pi/2; k=ez((t-T(7,.35))/.8); rc=ez((t-mt(E,7,"recolles"))/.5)
            d.at(X,Y,lambda d:gateau(d,1,0,0,0,1),1,1,a) if k<=0 else d.at(X,Y,lambda d:(gateau(d,1,0,0,34*k*(1-rc),1,1),rc>=0 and d.L([(-195 if k else 0,0),(195,0)],6,mix(GL,INK,.4)) if rc>.95 else None))
            d.at(540,120,lambda d:bandeau(d,"dans l'autre sens",68),app(t,T(7,.3))); 0<k<1 and d.at(X,Y-226+452*k,couteau)
            if rc>=1: d.at(880,730,coche,app(t,mt(E,7,"recolles")+.5)*1.1)
        else: suite(d,T(8),lambda d:d.at(0,30,bouteille,1.0,1,0,1))
    E.back=back
# ================= 9 : la lampe bouteille =================
def bouteille(d,lum=0,lait=0,bou=1):
    """bouteille d'eau, pied en 0,190"""
    eau=mix((.62,.86,.98),(.97,.98,1),lait) if lum else (.62,.84,.95); eau=mix(eau,(1,.98,.75),.35*lum)
    d.S([(-85,185),(-88,-20),(-70,-90),(-30,-140),(-30,-185),(30,-185),(30,-140),(70,-90),(88,-20),(85,185)],9,None,True,(.90,.96,1)); d.S([(-74,176),(-77,-14),(-58,-80),(58,-80),(77,-14),(74,176)],0,0,True,eau); d.S([(-85,185),(-88,-20),(-70,-90),(-30,-140),(-30,-185),(30,-185),(30,-140),(70,-90),(88,-20),(85,185)],9,None,True)
    bou and d.R(-36,-222,72,40,BL); [d.L([(-84,y),(84,y)],4,mix(eau,INK,.3)) for y in(20,70,120)]
def tel_plat(d,on=1): rr(d,-150,-26,300,42,18,(.55,.58,.68),8); on and d.O(0,-28,16,(1,.97,.7),None,5,8)
def halo(c,x,y,r,col,a):
    g=K.RadialGradient(x,y,10,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.rectangle(0,0,W,HH_); c.fill()
HH_=930
def h9(E):
    T=E.T; E.tint=(.10,.11,.20); E.bas=["coverr-a-family-of-ducks-walks-in-the-park-6029.mp4","coverr-cat-eating-grass-1749.mp4"]; po=mt(E,4,"bouteille"); lu=mt(E,5,"partout"); la=mt(E,6,"lait"); E.fx=[(.5,'boum'),(T(2),'pop'),(T(3,.6),'pop'),(po+.3,'pop'),(lu,'ding'),(la,'plouf'),(T(7),'pop')]
    def piece(d,l):
        nuit,jour=(.10,.11,.20),(.98,.88,.62); m=mix(nuit,jour,l); peint(d,m); table(d,740,"D9B382"); d.c.set_source_rgba(*nuit,.72*(1-l)); d.c.rectangle(0,736,W,300); d.c.fill()
        d.R(90,170,190,190,mix((.16,.18,.32),(.55,.78,.95),l*.4),None,10); d.L([(185,170),(185,360)],7); d.O(230,215,18,(1,.97,.8),0); d.R(830,430,170,306,mix((.2,.16,.2),(.62,.42,.30),l)); [d.L([(830,y),(1000,y)],7) for y in(530,630)]; [d.R(845+28*i,446,20,82,mix((.2,.2,.3),co,l),None,4) for i,co in enumerate((RO,BL,JA,VE,WH))]
    def back(d):
        t=d.t; c=d.c
        if t<T(2)-.05:
            l=1 if t<.5 else 0; piece(d,.9*l+.04); 
            if l==0:
                tt=mt(E,1,"lampe"); 
                if t>tt-.2: c.set_source_rgba(1,.97,.7,.5); c.move_to(540,700); c.line_to(490,40); c.line_to(590,40); c.fill(); d.O(540,40,70,(1,.97,.75),None,4,26); d.at(540,724,tel_plat); d.at(790,130,lambda d:bandeau(d,"petit rond…",50),app(t,mt(E,1,"petit")))
                gars(d,250,740,'stand',t,.95,eyes='O',look=1)
            else: gars(d,250,740,'stand',t,.95)
        elif t<T(3)-.05:
            piece(d,.15); halo(c,540,430,420,(1,.95,.7),.35); d.at(540,470,bouteille,1.35*max(.001,app(t,T(2))),1,.03*sin(t*4)); 
        elif t<T(5)+.0 or t<T(8)-.05:
            l=.12+.80*ez((t-lu)/.7) if t<T(6) else .92; q=ez((t-la)/.9); 
            if t>T(7)-.05:       # tente
                peint(d,(.10,.13,.26)); [d.O(60+rnd(i,1)*960,40+rnd(i,2)*330,4+3*(sin(t*3+i)>0),WH,0) for i in range(26)]; d.at(900,160,lune,.8); d.L([(-20,760),(1100,760),(1100,960),(-20,960)],8,None,True,(.18,.32,.26)); d.L([(110,760),(500,210),(890,760)],10,None,True,(1,.80,.42)); halo(c,500,600,430,(1,.98,.75),.75); d.at(500,680,bouteille,.42,1,0,1,1); perso(d,350,756,pose('sit',0),27,k=.72,pied=2,haut=(.95,.55,.45),eyes='^'); return
            en=mt(E,6,"encore")
            if T(6)-.05<=t<en-.05:      # la goutte de lait : gros plan, sans le téléphone
                piece(d,.8); d.at(540,503,bouteille,1.25,1,0,.2,q,0); d.at(735,135,lambda d:(d.R(-60,-90,110,150,WH),d.L([(-60,-90),(-5,-140),(50,-90)],8,None,True,(.75,.88,1)),d.T("LAIT",-5,10,42,INK,FT,True)),1.3,1,-1.95); [d.O(545,185+((t*260+45*i)%120),10,WH,None,4) for i in range(3)]; d.at(265,120,lambda d:bandeau(d,"quelques gouttes",48),app(t,T(6)+.2)); return
            piece(d,l if t<T(6) else .92); py=724
            if t<T(4): k=ez((t-T(3))/(T(3,.6)-T(3))); d.at(540,300+424*k,tel_plat,1.1,1,.5*(1-k),k>=1); 
            else: d.at(540,py,tel_plat,1.1)
            if t>T(3,.6) and t<po+.3: c.set_source_rgba(1,.97,.7,.5); c.move_to(525,690); c.line_to(480,0); c.line_to(600,0); c.line_to(555,690); c.fill()
            if t<po+.3 and t>T(3,.6) and t<T(4): fl(d,540,250,540,120,18,JA)
            if t>T(4)-.05:
                k=ez((t-T(4)-.1)/max(.2,po+.3-T(4)-.1)); on=ez((t-po-.3)/.2)*.45+.55*ez((t-lu)/.6)
                if on>0: halo(c,540,470,250+450*on,(1,.97,.75),.75*on); 
                if t>lu: [d.L([(540+(190+20*sin(t*5+i))*cos(a),490+(230+20*sin(t*5+i))*sin(a)),(540+260*cos(a),490+300*sin(a))],10,JA) for i,a in enumerate([pi*(1.08+.105*j) for j in range(9)])]
                d.at(540,250+242*k,bouteille,1.12,1,0,on,1 if t>T(6)-.1 else 0)
        else: suite(d,T(8),lambda d:canette(d,.9,1,0,0,1))
    E.back=back
# ================= 10 : la paille et la canette =================
def canette(d,k=1,ouv=0,rot=0,paille=0,q=0):
    """canette vue de dessus ; ouv : ouverte ; rot : languette tournée (0 = position de départ, 1 = au-dessus du trou)"""
    c=d.c; c.save(); c.scale(k,k); d.O(0,0,250,(.72,.75,.80),None,10); d.O(0,0,215,(.88,.90,.93),None,6)
    if ouv: d.O(0,112,72,(.93,.58,.16),None,8,62); [d.O(-30+30*i,105+14*(i%2)+4*sin(d.t*5+i),7,(1,.85,.55),0) for i in range(3)]
    else: d.O(0,112,72,None,(.6,.63,.68),6,62)
    c.save(); c.rotate(pi*rot); d.S([(-52,30),(-58,-60),(-44,-150),(0,-172),(44,-150),(58,-60),(52,30),(0,52)],9,None,True,(.70,.74,.80)); d.O(0,-108,34,mix((.88,.90,.93),(.93,.58,.16),1 if rot>.9 and ouv else 0),RO if q else None,12 if q else 7); c.restore(); d.O(0,0,20,(.60,.64,.70),None,6)
    if paille: c.save(); c.translate(0,108); d.O(0,0,30,WH,None,6); L=230*paille; d.L([(0,0),(70,-L)],50,INK); d.L([(0,0),(70,-L)],36,WH); [d.L([(70*u-18,-L*u+8),(70*u+18,-L*u-8)],12,RO) for u in(.15,.4,.65,.9)]; c.restore()
    c.restore()
def can_cote(d,h=0,rot=0,trou=0):
    """canette de profil, ouverture en haut ; h : hauteur de la paille"""
    c=d.c; d.L([(30,-250-0),(30+0,-250)],1); 
    def pai(y): c.save(); c.translate(20,-190+y); c.rotate(rot); d.L([(0,300),(0,-260)],42,INK); d.L([(0,300),(0,-260)],30,WH); [d.L([(-13,-240+60*i),(13,-255+60*i)],11,RO) for i in range(9)]; c.restore()
    pai(h); d.S([(-150,-150),(-120,-190),(120,-190),(150,-150),(150,250),(120,290),(-120,290),(-150,250)],10,None,True,hexc('2FA39A')); d.O(0,60,84,(1,.72,.2),None,7); d.O(0,60,64,(1,.86,.45),0); [d.L([(0,60),(64*cos(i*pi/4),60+64*sin(i*pi/4))],7,(1,.72,.2)) for i in range(8)]; d.L([(-122,-190),(122,-190)],16,(.75,.78,.83)); 
    if trou: d.L([(-70,-204),(62,-204)],12,INK); d.O(20,-208,30,None,INK,8,10)
def h10(E):
    T=E.T; E.tint=hexc("FFD9CF"); E.bas=["coverr-a-cat-is-scratching-against-the-wall-3402.mp4","coverr-a-man-plays-with-his-cat-3547.mp4"]; to=mt(E,1,"tombe"); tr=mt(E,3,"trou"); ou=mt(E,4,"ouvre"); fa=mt(E,4,"tourner"); E.fx=[(to,'boing'),(to+.8,'boum'),(tr,'ding'),(ou+.3,'pop'),(fa+.3,'pop'),(T(5,.6),'pop'),(T(6),'ding')]
    def back(d):
        t=d.t; peint(d,"FFD9CF")
        if t<T(2)-.05:
            table(d,790); k=ez((t-.5)/(to-.5)); 
            if t<to: d.at(520,500,can_cote,1,1,0,-230*k,.05*sin(t*8)*k)
            else:
                u=t-to; d.at(520,500,lambda d:can_cote(d,3000)); x=540+330*min(1,u/.8); y=130-160*u+950*u*u; d.at(x,min(y,765),lambda d:(d.L([(0,-280),(0,280)],42,INK),d.L([(0,-280),(0,280)],30,WH),[d.L([(-13,-240+60*i),(13,-255+60*i)],11,RO) for i in range(9)]),1,1,min(pi/2,u*2)); u>.8 and d.at(850,250,croix,app(t,to+.8)*1.2)
        elif t<T(3)-.05:
            peint(d,(.96,.66,.22)); d.L([(540,1000),(540,120-70*ez((t-T(2))/2))],96,INK); y0=120-70*ez((t-T(2))/2); d.L([(540,1000),(540,y0)],80,WH); [d.L([(506,y0+60+110*i),(574,y0+20+110*i)],26,RO) for i in range(9)]
            for i in range(38): s=8+16*rnd(i,3); x=(420 if i%2 else 660)+(rnd(i,1)-.5)*(170 if i%3 else 620); y=950-((t*(170+90*rnd(i,4))+900*rnd(i,2))%1000); d.O(x,y,s,(1,.84,.52),(1,.95,.80),5)
            fl(d,250,640,250,360,24); fl(d,830,640,830,360,24); d.at(540,790,lambda d:bandeau(d,"les bulles poussent",62),app(t,mt(E,2,"bulles")))
        elif t<T(7)-.05:
            o=1 if t>ou+.3 else 0; r=ez((t-fa)/.8); p=ez((t-T(5))/(T(5,.7)-T(5))) if t>T(5) else 0; z=1.45 if t<T(4) else 1.5; d.at(540,470,canette,z*(.8+.2*ez((t-T(3))/.4)),1,.012*sin(t*10) if t>T(6) else 0,1,o,r,p,1 if tr<=t<T(4) and int(t*5)%2 else 0)
            if tr<=t<T(4): fl(d,860,180,630,300,20)
            if o and t<fa: d.at(870,760,lambda d:bandeau(d,"clac !",66),app(t,ou+.3))
            if fa<t<T(5): d.S([(790,300),(860,470),(790,640)],15,RO); fl(d,800,625,775,655,14)
            if t>T(6): d.at(200,190,coche,app(t,T(6))*1.4); d.at(540,850-20,lambda d:bandeau(d,"elle ne bouge plus",62),app(t,T(6)+.2))
        elif t<T(8)-.05:
            table(d,790); [d.at(x,520,can_cote,.88*max(.001,app(t,T(7)-.25+.15*i)),1,0,-60,.0,1) for i,x in enumerate((200,540,880))]; d.at(540,110,lambda d:bandeau(d,"porte-paille gratuit",68),app(t,mt(E,7,"gratuit")))
        else: suite(d,T(8),lambda d:d.at(0,60,verre,.9,1,0,1,1))
    E.back=back
# ================= 11 : le verre haut-parleur =================
VV=(.72,.88,.96)
def smart(d,son=0): rr(d,-70,-172,140,334,20,NU,8); d.R(-56,-146,112,270,hexc("8E7CC3"),None,4); d.T("♪",0,20,110,WH,"DejaVu Sans"); [d.O(-24+16*i,146,4,WH,0) for i in range(4)]
def verre(d,tel=0,ondes=0):
    d.L([(-135,-190),(135,-190),(105,200),(-105,200)],0,0,True,mix(d.bg,VV,.55)); d.O(0,-190,135,mix(VV,WH,.4),None,7,24)
    if tel: d.at(6,-30,smart,1.0,1,.05)
    c=d.c; c.set_source_rgba(.75,.9,1,.35); c.move_to(-135,-190); c.line_to(135,-190); c.line_to(105,200); c.line_to(-105,200); c.fill(); d.L([(-135,-190),(-105,200),(105,200),(135,-190)],10); d.L([(-104,-120),(-90,90)],9,WH)
    if ondes: [d.S([((-110-45*j)*1.0,-250-55*j-14*abs(sin(d.t*8+j))),(0,-305-62*j-14*abs(sin(d.t*8+j))),(110+45*j,-250-55*j-14*abs(sin(d.t*8+j)))],14,RO) for j in range(int(ondes*3+.01))]
def saladier(d): d.S([(-230,-60),(-190,110),(-80,170),(80,170),(190,110),(230,-60)],10,None,True,hexc("F2C14E")); d.O(0,-60,230,hexc("F7DB8D"),None,8,42)
def h11(E):
    T=E.T; E.tint=hexc("DCD3F5"); E.bas=["coverr-making-cotton-candy-626.mp4","coverr-mini-donuts-on-a-plate-1910.mp4","coverr-mixed-peppercorns-falling-8413.mp4"]; po=mt(E,4,"dedans"); E.fx=[(T(2,.6),'pop'),(T(3),'ding'),(po+.2,'pop'),(T(6),'ding'),(mt(E,7,"saladier"),'pop')]
    def back(d):
        t=d.t; peint(d,"DCD3F5"); 
        if t<T(2)-.05:
            table(d); d.at(720,520,smart,1); d.S([(810,430),(835,460),(810,490)],7,(.5,.5,.6)); gars(d,330,690,'lean',t*.3,1.25,eyes='o',look=1); z=mt(E,1,"enceinte"); d.at(720,190,lambda d:(d.R(-60,-90,120,180,(.35,.36,.42)),d.O(0,30,40,(.6,.6,.68)),d.O(0,-46,22,(.6,.6,.68))),app(t,z-.2)); t>z+.2 and d.at(720,190,croix,app(t,z+.2)*1.3)
        elif t<T(3)-.05: 
            table(d,740,"E9E4DC"); d.R(60,90,960,300,hexc("B98B5E"),None,10); [d.R(90+230*i,130,210,230,(.95,.9,.82)) for i in range(4)]; [(d.L([(140+230*i,300),(250+230*i,300),(240+230*i,352),(150+230*i,352)],7,None,True,co)) for i,co in enumerate((RO,BL,JA,VE))]; k=ez((t-T(2,.5))/.5); d.at(540,900-370*k,verre,1.0); 
        elif t<T(4)-.05: table(d); d.at(540,470,verre,1.25,1,pi*ez((t-T(3))/.4)*(1-ez((t-T(3,.85))/.3)) if False else .08*sin(t*7)); d.at(870,240,lambda d:bandeau(d,"vide",72),app(t,T(3))); d.at(870,390,lambda d:bandeau(d,"bien sec",72),app(t,mt(E,3,"sec")))
        elif t<T(5)-.05:
            table(d); k=ez((t-T(4)-.2)/(po+.2-T(4)-.2)); 
            if k<1: d.at(546,470-37-470*(1-k)+0,smart,1.25,1,.05); d.at(540,470,verre,1.25)
            else: d.at(540,470,verre,1.25,1,0,1)
            t>mt(E,4,"fond") and (fl(d,250,540,250,680,18),d.at(215,480,lambda d:bandeau(d,"le son en bas",46),1))
        elif t<T(6)-.05:       # coupe : le son rebondit
            table(d,800); d.L([(300,120),(780,120),(720,790),(360,790)],0,0,True,mix(d.bg,VV,.6)); d.L([(300,120),(360,790),(720,790),(780,120)],16); d.at(560,410,smart,1.35,1,.03)
            for j in range(4):
                for s in(-1,1):
                    P=[(560,650),(560+s*150-20*(s>0),760),(540+s*205,560),(540+s*170,330),(540+s*215,110),(540+s*150,-20)]; u=((t-T(5))*.55+j/4)%1; u=u if t>T(5) else 0; q=u*5; i=min(4,int(q)); f=q-i; x,y=P[i][0]+(P[i+1][0]-P[i][0])*f,P[i][1]+(P[i+1][1]-P[i][1])*f; d.O(x,y,18,RO,None,5)
        elif t<T(7)-.05: table(d); d.at(540,520,verre,1.05,1,.02*sin(t*22),1,1); gars(d,200,690,'cheer',t,.9,eyes='^'); d.at(860,200,lambda d:bandeau(d,"plus fort !",66),app(t,mt(E,6,"plus"))) if False else d.at(880,640,lambda d:bandeau(d,"plus fort !",60),app(t,mt(E,6,"plus")))
        elif t<T(8)-.05: 
            table(d); d.at(270,480,verre,.9,1,0,1,.67 if t<T(7,.5) else .34); z=mt(E,7,"saladier"); s=app(t,z-.3); s>0 and d.at(760,460,smart,.8*s,1,.25); s>0 and d.at(760,530,saladier,.95*s); [d.S([(650-30*j,350-50*j),(760,300-55*j),(870+30*j,350-50*j)],13,RO) for j in range(3) if t>z+.3+.15*j]
        else: suite(d,T(8),lambda d:(d.O(0,40,190,(.95,.87,.60),None,10),d.O(0,40,150,(.98,.93,.72),(.8,.68,.4),5),d.O(0,40,95,JA,None,9),d.T("?",0,80,120,INK,FT,True)))
    E.back=back
