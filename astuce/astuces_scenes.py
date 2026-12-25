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
# ================= 12 : le scotch =================
TA=(.98,.90,.62); CA=(.78,.60,.40)
def rouleau(d,rot=0,bout=1,q=0):
    """rouleau vu de face ; bout : petit trait du bout sur le bord"""
    d.O(0,0,230,TA); [d.O(0,0,r,None,mix(TA,CA,.35),4) for r in(206,184,162)]; d.O(0,0,140,CA); d.O(0,0,112,d.bg)
    c=d.c; c.save(); c.rotate(rot); d.L([(118,0),(134,0)],10,mix(CA,INK,.4)); d.L([(-118,0),(-134,0)],10,mix(CA,INK,.4)); bout and d.L([(214,-20),(236,8)],7); c.restore()
def ruban(d,x0,x1,y,pli=0,h=120,col=TA):
    """bande vue de dessus de x0 à x1 ; pli 0..1 : le bout se replie sur lui-même"""
    w=110; a=cos(pi*pli); xb=x1-w if pli>0 else x1; d.L([(x0,y-h/2),(xb,y-h/2),(xb,y+h/2),(x0,y+h/2)],8,None,True,col)
    if pli>0: e=26*sin(pi*pli); d.L([(xb,y-h/2),(xb+w*a,y-h/2-e),(xb+w*a,y+h/2-e),(xb,y+h/2)],8,None,True,mix(col,CA,.45) if a<0 else mix(col,WH,.3))
def ciseaux(d,o=0):
    for s in(-1,1):
        c=d.c; c.save(); c.rotate(s*(.12+.35*o)); d.L([(-12,0),(0,-250),(14,0)],8,None,True,(.82,.86,.90)); d.O(-s*34,92,46,None,RO,24); c.restore()
    d.O(0,0,12,INK)
def trombone(d): d.S([(60,-34),(-70,-34),(-96,0),(-70,34),(80,34),(100,8),(80,-16),(-50,-16),(-62,2),(-50,16),(50,16)],10,BL)
def h12(E):
    T=E.T; E.tint=hexc("D5EEDD"); re=mt(E,4,"replies"); cl_=mt(E,7,"trombone"); E.fx=[(T(2),'vent'),(T(3,.5),'pop'),(re+.4,'pop'),(T(5),'pop'),(mt(E,6,"attrapes"),'ding'),(cl_,'pop')]
    def back(d):
        t=d.t; peint(d,"D5EEDD")
        if t<T(3)-.05:
            v=2.2 if t<T(2) else 6; d.at(540,520,rouleau,1.15,1,t*v*.5); gr=14*sin(t*16); d.at(540+gr,262,doigt,.8,1,pi+.12*sin(t*16))
            if t>T(2): [d.at(170+740*i,300+60*i,lambda d:d.T("?",0,0,150,RO,FT,True),app(t,T(2)+.3*i)) for i in(0,1)]; d.at(900,700,lambda d:d.T("grrr",0,0,90,RO,FT,True),app(t,mt(E,2,"énerves")))
        elif t<T(4)-.05:
            k=ez((t-T(3))/(T(3,.5)-T(3))); x=430+430*k; d.L([(300,285),(x,285)],16,mix(CA,TA,.4)); d.at(300,500,rouleau,.93,1,1.2*k,0); z=T(3,.62); o=abs(sin((t-z)*7)) if t>z else 1; d.at(700,560 if t<z else 430,ciseaux,1.1,1,0,o); t>T(3,.9) and d.L([(700,285),(860,285)],18,d.bg)
        elif t<T(6)-.05:
            p=ez((t-re+.1)/.9); ruban(d,-20,800,430,p,240); [d.L([(60+120*i,330),(110+120*i,530)],4,mix(TA,CA,.3)) for i in range(5)]
            if t<re-.1: fl(d,950,230,760,230,20)
            elif t<T(5): d.at(800-110-30-60*p,560,doigt,.8); 
            if p>.95 and t<T(5): d.L([(580,250),(690,250)],9); d.L([(580,232),(580,268)],9); d.L([(690,232),(690,268)],9); d.at(635,190,lambda d:bandeau(d,"1 cm",60),app(t,mt(E,4,"centimètre")))
            if t>T(5): d.at(640,470+30*abs(sin((t-T(5))*5)),doigt,.85); d.at(540,150,lambda d:bandeau(d,"une languette",70),app(t,T(5))); d.at(890,430,coche,app(t,mt(E,5,"colle"))*1.3)
        elif t<T(7)-.05:
            a=mt(E,6,"attrapes"); k=ez((t-a)/.9); x=470+430*k; d.L([(360,274),(x,274)],16,mix(CA,TA,.4)); d.L([(x-70,274),(x,274)],30,INK); d.L([(x-66,274),(x-4,274)],18,mix(TA,CA,.6)); d.at(360,510,rouleau,1.02,1,.8*k,0); d.at(x-20,300,doigt,.8); k>.9 and d.at(860,700,coche,app(t,a+.9)*1.4)
        elif t<T(8)-.05:
            ruban(d,-20,760,430,0,240); u=ez((t-cl_+.25)/.5); d.at(730+260*(1-u),430,trombone,1.9); u>.9 and d.at(540,150,lambda d:bandeau(d,"sans plier",70),app(t,cl_+.4)); u>.9 and d.at(890,700,coche,app(t,mt(E,7,"marche"))*1.3)
        else: suite(d,T(8),lambda d:chaussure(d,.72,pi/2,.8),590)
    E.back=back
# ================= 13 : le lacet =================
def noeud(d,ang=0,s=1,col=WH):
    """nœud papillon ; ang=0 : en travers, pi/2 : dans la longueur ; s : taille des boucles"""
    c=d.c; c.save(); c.rotate(ang)
    for w,co in((30,INK),(17,col)):
        for m in(-1,1):
            c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*co); c.set_line_width(w); c.move_to(0,0); c.curve_to(m*90*s,-95*s,m*215*s,-60*s,m*170*s,5); c.curve_to(m*130*s,45*s,m*50*s,20*s,0,0); c.stroke()
            c.move_to(0,0); c.curve_to(m*30,60,m*(100-30*s),70,m*(150-40*s),135); c.stroke()
    c.restore(); d.O(0,0,27,col,None,8)
def chaussure(d,k=1,ang=0,s=1,col=BL):
    """chaussure vue de dessus, bout vers le haut"""
    c=d.c; c.save(); c.scale(k,k); d.S([(-120,-400),(0,-450),(120,-400),(165,-230),(140,0),(150,230),(100,380),(0,410),(-100,380),(-150,230),(-140,0),(-165,-230)],16,None,True,col); d.S([(-100,-330),(0,-385),(100,-330),(60,-265),(-60,-265)],8,None,True,WH); d.S([(-62,-210),(62,-210),(74,90),(-74,90)],8,None,True,mix(col,WH,.55)); d.S([(-92,130),(0,95),(92,130),(100,300),(0,360),(-100,300)],8,None,True,mix(col,INK,.55))
    for y in(-180,-110,-40): d.L([(-84,y),(84,y+52)],20,INK); d.L([(84,y),(-84,y+52)],20,INK); d.L([(-84,y),(84,y+52)],11,WH); d.L([(84,y),(-84,y+52)],11,WH)
    c.translate(0,55); noeud(d,ang,s); c.restore()
def sens(d,s,co,t):
    """une boucle dressée et l'autre lacet qui tourne autour, dans un sens ou dans l'autre"""
    for w,c_ in((44,INK),(28,WH)): d.S([(0,150),(-46,0),(-50,-130),(0,-190),(50,-130),(46,0),(0,150)],w,c_)
    d.L([(-190,210),(190,210)],30,INK); d.L([(-190,210),(190,210)],16,WH)
    P=[(s*130*cos(a),10+48*sin(a)) for a in [pi*.95-pi*1.55*i/14 for i in range(15)]]; d.S(P,20,co); (x0,y0),(x1,y1)=P[-2],P[-1]; fl(d,x0,y0,x1,y1,20,co); u=(t*.8)%1; i=int(u*14); d.O(*P[i],20,JA,None,6)
def h13(E):
    T=E.T; E.tint=hexc("FFE3C2"); E.fx=[(T(1,.5),'boing'),(T(3),'pop'),(mt(E,3,"envers"),'boum'),(T(5),'pop'),(T(6),'ding'),(T(7),'pop')]
    def back(d):
        t=d.t; peint(d,"FFE3C2")
        if t<T(2)-.05:
            [d.L([(0,120+230*i),(1080,120+230*i)],6,mix(d.bg,INK,.15)) for i in range(4)]; u=ez((t-.4)/(T(1,.6)-.4)); 
            for x,o in((330,0),(750,pi)): d.at(x,470+34*sin(t*6+o),chaussure,.92,1,0,1,pi/2+.25*u,1-.72*u)
        elif t<T(3)-.05: d.at(540,470,chaussure,1.75+.0*t,1,0,1,pi/2,.8); 
        elif t<T(4)-.05:
            d.at(400,470,chaussure,1.0,1,0,1,pi/2,1); fl(d,690,500,690,170,22); fl(d,690,500,690,800,22); d.at(870,440,lambda d:(d.T("longueur",0,0,62,INK,FT,True)),app(t,mt(E,3,"longueur"))); d.at(870,640,croix,app(t,mt(E,3,"envers"))*1.4)
        elif t<T(5)-.05:
            u=(t-T(4))/(T(4,1)-T(4)); n=min(3,int(max(0,u)*4)); d.at(540,470+50*abs(sin(t*6)),chaussure,1.05,1,0,1,pi/2+.1*n,1-.24*n); [d.at(170 if i%2 else 910,740-190*i,lambda d:bandeau(d,f"pas {i+1}",56),app(t,T(4)+i*(T(4,1)-T(4))/4)) for i in range(4)]
        elif t<T(6)-.05:
            z=mt(E,5,"l'autre"); d.at(290,480,sens,1.0,1,0,1,mix(GR,INK,.3) if t>z else RO,t); d.at(790,480,sens,1.0*max(.01,app(t,z-.3)),1,0,-1,VE,t); d.at(290,150,lambda d:bandeau(d,"avant",64,GR),1); d.at(790,150,lambda d:bandeau(d,"maintenant",64,(.6,.9,.6)),app(t,z-.2)); t>z and d.at(290,810,croix,app(t,z)); d.at(790,810,coche,app(t,z+.3))
        elif t<T(7)-.05: d.at(420,470,chaussure,1.05,1,0,1,0,1); fl(d,420,760,150,760,20,VE); fl(d,420,760,690,760,20,VE); d.at(880,300,coche,app(t,T(6)+.3)*1.5); d.at(870,520,lambda d:bandeau(d,"en travers",58,(.6,.9,.6)),app(t,mt(E,6,"travers")))
        elif t<T(8)-.05:
            table(d,790,"A9C98B"); [d.L([((1300-t*900+400*i)%1500-200,300+130*i),((1300-t*900+400*i)%1500-60,300+130*i)],8,WH) for i in range(4)]; gars(d,500,790,'run',t,1.6,eyes='^'); d.at(880,190,coche,app(t,mt(E,7,"mieux"))*1.4)
        else: suite(d,T(8),lambda d:(d.at(-150,40,oeuf,.9),d.at(150,40,oeuf,.9),d.T("?",-150,80,120,INK,FT,True),d.T("?",150,80,120,INK,FT,True)))
    E.back=back
# ================= 14 : l'œuf =================
OE=(.96,.82,.66)
def oeuf(d,rot=0,coupe=0,t=0):
    c=d.c; c.save(); c.rotate(rot); P=[(0,-170),(80,-120),(125,10),(95,120),(0,160),(-95,120),(-125,10),(-80,-120)]; d.S(P,11,None,True,OE)
    if coupe: d.S([(x*.88,y*.88) for x,y in P],5,None,True,(1,.98,.92)); d.O(34*sin(t*9),30+20*cos(t*7),56,(1,.72,.18),None,7)
    else: d.S([(-62,-70),(-82,-10),(-76,40)],12,mix(OE,WH,.7)); [d.O(x,y,6,mix(OE,CA,.6),0) for x,y in((40,-60),(70,20),(20,60),(-10,-110),(50,90))]
    c.restore()
def tourne(d,rot,k=1,n=3,col=INK): d.at(0,26,lambda d:d.O(0,0,165,hexc('BF9A6D'),0),1); oeuf(d,rot); [d.S([(r*cos(a),r*sin(a)) for a in [rot*.7+j*2*pi/n+.12*i for i in range(7)]],9,col) for j in range(n) for r in(215,)] if n else 0
def h14(E):
    T=E.T; E.tint=hexc("CDE8F6"); ar=mt(E,6,"arrête"); la=mt(E,6,"lâche"); E.fx=[(T(2,.5),'vent'),(mt(E,3,"dur"),'ding'),(mt(E,4,"cru"),'boum'),(ar,'pop'),(T(7),'boing'),(mt(E,7,"cru"),'ding')]
    def back(d):
        t=d.t; peint(d,"CDE8F6" if t<T(2)-.05 else "E2BE92")
        if t<T(2)-.05:
            d.R(70,70,940,800,WH); d.L([(70,470),(1010,470)],10,GR); d.L([(70,850),(1010,850)],10,GR)
            for i in range(6): x,y=(230+310*(i%3),330 if i<3 else 710); d.at(x,y-30*abs(sin(t*5-i*.8))*(t>mt(E,1,"lequel")),oeuf,.82); d.S([(x-105,y+50),(x-80,y+130),(x+80,y+130),(x+105,y+50)],9,None,True,(.70,.82,.92)); t>mt(E,1,"lequel") and d.at(x,y,lambda d:d.T("?",0,20,110,INK,FT,True),app(t,mt(E,1,"lequel")+.08*i))
        elif t<T(3)-.05: u=max(0,t-T(2,.45)); d.at(540,470,tourne,1.35,1,0,.4+min(u,1)*u*9,1,3 if u>.3 else 0); u<.5 and d.at(730+80*u,470,doigt,.9,1,-.5)
        elif t<T(4)-.05: d.at(540,480,tourne,1.35,1,0,t*17,1,3,VE); d.at(540,130,lambda d:bandeau(d,"DUR",100,(.6,.9,.6)),app(t,mt(E,3,"dur"))); d.at(900,760,coche,app(t,mt(E,3,"dur"))*1.2)
        elif t<T(5)-.05: d.at(540+26*sin(t*13),480+20*sin(t*17),tourne,1.35,1,.2*sin(t*11),t*3.2,1,2,RO); d.at(540,130,lambda d:bandeau(d,"CRU",100,RO,WH),app(t,mt(E,4,"cru")))
        elif t<T(6)-.05: d.at(540+14*sin(t*9),480,oeuf,1.75,1,.16*sin(t*8),.25,1,t); d.at(540,120,lambda d:bandeau(d,"liquide",74),app(t,mt(E,5,"liquide")))
        elif t<T(8)-.05:
            r=t*4 if t<ar+.2 else (ar+.2)*4; f=t<la+.1; r+=0 if t<T(7) else (t-T(7))*2.6; d.at(540+(16*sin(t*12) if t>T(7) else 0),500,tourne,1.35,1,0,r,1,3 if t<ar or t>T(7) else 0,RO if t>T(7) else INK); 
            if ar-.3<t<la+.5: d.at(600,470+ (0 if f else 700*(t-la-.1)) + 260*max(0,(ar-t)/.3),doigt,1.0)
            ar<t<la and d.at(540,120,lambda d:bandeau(d,"stop !",84),app(t,ar)); t>T(7) and d.at(540,120,lambda d:bandeau(d,"il repart = CRU" if t>mt(E,7,"cru") else "il repart",74,RO,WH),app(t,T(7)))
        else: suite(d,T(8),lambda d:(d.R(-300,-130,600,240,RO),d.T("- 30 %  ?",0,40,130,WH,FT,True)))
    E.back=back
# ================= 15 : le pourcentage à l'envers =================
def pct(d,a,b,ca=BL,cb=VE,y=0,s=150,r=None):
    """« a % de b » avec les deux nombres en couleur ; renvoie les positions"""
    d.T("% de",-20 if r is None else -110,y,s*.72,INK,FT,True); X=(-300+60*(len(a)==1),240-(40 if len(b)==1 else 0)) if r is None else (-365+60*(len(a)==1),120-(40 if len(b)==1 else 0)); d.T(a,X[0],y,s,ca,FT,True); d.T(b,X[1],y,s,cb,FT,True); r is not None and d.T("= "+r,330,y,s,RO,FT,True)
def pomme(d,col=RO): d.S([(0,-52),(44,-66),(72,-20),(50,50),(0,62),(-50,50),(-72,-20),(-44,-66)],9,None,True,col); d.S([(0,-50),(6,-80),(20,-96)],9); d.O(-30,-22,9,mix(col,WH,.6),0)
def h15(E):
    T=E.T; E.tint=hexc("FFF0C9"); mo=mt(E,4,"moitié"); q4=mt(E,4,"quatre"); E.fx=[(T(1,.2),'pop'),(mt(E,2,"retourne"),'boing'),(mo,'pop'),(q4,'ding'),(T(5,.8),'ding'),(T(7),'pop')]
    def back(d):
        t=d.t; peint(d,"FFF0C9")
        if t<T(2)-.05: d.at(540,190,lambda d:pct(d,"8","50"),app(t,.25)*1.05); gars(d,400,900,'think',t,1.3,look=1); d.at(740,560,lambda d:d.T("= ?",0,0,150,RO,FT,True),app(t,mt(E,1,"combien")))
        elif t<T(4)-.05:
            z=mt(E,2,"retourne"); k=ez((t-z)/.9); s=150; X0,X1=240,780; y=480; h=150*sin(pi*k); d.T("% de",540-20,y,s*.72,INK,FT,True); d.T("8",X0+(X1-X0)*k,y-h,s,BL,FT,True); d.T("50",X1+(X0-X1)*k,y+h,s,VE,FT,True)
            if 0<k<1 or t<T(3): t>z-.2 and (d.S([(260,300),(520,200),(760,290)],14,JA) , d.S([(760,560),(520,670),(270,570)],14,JA))
            t>T(3) and d.at(540,720,lambda d:bandeau(d,"facile !",80),app(t,mt(E,3,"sais")))
        elif t<T(5)-.05:
            d.at(540,170,lambda d:pct(d,"50","8",VE,BL),.8); sp=70*ez((t-mo)/.4); g=ez((t-mo-.3)/.4)
            for i in range(8): x=(i%4-1.5)*190; y=430+(i//4)*200; d.at(540+x,y+(sp if i>3 else 0),pomme,1.05,1,.05*sin(t*4+i),mix(RO,d.bg,.75*g) if i>3 else RO)
            t>mo and d.L([(150,560),(930,560)],9,INK); t>q4 and d.at(940,300,lambda d:d.T("= 4",0,0,130,RO,FT,True),app(t,q4))
        elif t<T(6)-.05: d.at(540,330,lambda d:pct(d,"50","8",VE,BL,0,140,"4"),1.05); d.at(540,620,lambda d:pct(d,"8","50",BL,VE,0,140,"4" if t>mt(E,5,"quatre") else "?"),1.05*max(.01,app(t,T(5)+.1))); d.at(540,810,lambda d:bandeau(d,"pareil !",74,(.6,.9,.6)),app(t,mt(E,5,"aussi")))
        elif t<T(7)-.05:
            z=mt(E,6,"même"); 
            for j,(a,b,ca,cb) in enumerate((("8","50",BL,VE),("50","8",VE,BL))): 
                y=300+330*j; d.R(110,y-150,860,210,WH); d.T(a,250,y,140,ca,FT,True); d.T("×",420,y,120,INK,FT,True); d.T(b,580,y,140,cb,FT,True); d.T("÷ 100",810,y,86,INK,FT,True)
            t>z and d.at(540,440,lambda d:bandeau(d,"=",84),app(t,z)); d.at(540,810,lambda d:bandeau(d,"même multiplication",60),app(t,z+.2))
        elif t<T(8)-.05: d.at(540,360,lambda d:pct(d,"16","25"),1.15*(1+.02*sin(t*5))); d.at(540,570,lambda d:d.T("= ?",0,0,170,RO,FT,True),1); d.at(540,770,lambda d:bandeau(d,"dis-le en commentaire",62),app(t,mt(E,7,"dis")))
        else: suite(d,T(8),lambda d:d.at(0,20,banane,.9,1,.5))
    E.back=back
# ================= 16 : la banane =================
BA=(1,.85,.25)
def banane(d,ouv=0,mor=0,fente=0):
    """queue en haut, bout noir en bas ; ouv 0..1 : la peau s'ouvre par le bas ; fente : début d'ouverture"""
    c=d.c; G=[(-30,-250),(-78,-150),(-88,0),(-60,150),(10,262)]; Dr=[(48,250),(70,140),(62,0),(48,-140),(24,-250)]
    if ouv>0:
        a=1-ouv*.55; ch=(1,.96,.80); y1=262-150*mor; d.S([(-60,-40),(-52,60),(-38,150),(0,y1),(40,y1-6),(50,130),(46,-40)],9,None,True,ch)
        for m,x in((-1,-74),(1,60)): d.S([(x*.6,-60),(x,-30),(x+m*(90+90*ouv),40+60*(1-ouv)),(x+m*(120+130*ouv),-20+190*(1-ouv)),(x+m*(60+100*ouv),-20+110*(1-ouv)),(x*.9,30)],9,None,True,mix(BA,ch,.35))
        d.S([(-30,-250),(-78,-150),(-88,-20),(-20,24),(62,-20),(48,-140),(24,-250)],10,None,True,BA)
    else: d.S(G+Dr,10,None,True,BA); d.S([(-20,-190),(-42,-60),(-36,70),(6,190)],7,mix(BA,CA,.6)); d.S([(4,268),(30,282),(54,256),(28,244)],8,None,True,(.25,.18,.14)); fente and d.L([(28,250),(14,250-150*fente)],12)
    d.L([(-26,-240),(-14,-330),(20,-330),(22,-240)],10,None,True,mix(BA,(.45,.55,.2),.45))
def h16(E):
    T=E.T; E.tint=hexc("D9F0C6"); re=mt(E,3,"retourne"); pi_=mt(E,5,"pinces"); fe=mt(E,5,"fend"); E.fx=[(mt(E,2,"purée"),'plouf'),(re,'boing'),(mt(E,4,"noir"),'pop'),(fe,'pop'),(T(6,.6),'ding'),(T(7),'pop')]
    def back(d):
        t=d.t; peint(d,"D9F0C6")
        if t<T(2)-.05: d.at(520,540,banane,1.15,1,.04*sin(t*4)); d.at(566,205,doigt,.75,1,-1.2); d.at(870,560,lambda d:d.T("?",0,0,220,RO,FT,True),app(t,mt(E,1,"comme")))
        elif t<T(3)-.05:
            pu=mt(E,2,"purée"); b=min(1,max(0,t-T(2))/.6); d.at(540+12*sin(t*30)*(t<pu),540,banane,1.15,1,.10*sin(t*22)*b*(t<pu)); d.at(566+14*sin(t*30)*(t<pu),205,doigt,.75,1,-1.2); 
            t>pu and (d.at(530,250,lambda d:d.S([(-120,20),(-90,-50),(-20,-30),(20,-80),(70,-30),(130,-20),(100,50),(10,70),(-70,60)],9,None,True,(1,.95,.72)),app(t,pu)),d.at(850,250,croix,app(t,pu+.1)*1.4))
        elif t<T(4)-.05: d.at(540,480,banane,1.15,1,pi*ez((t-re)/.7)); d.S([(850,250),(930,470),(850,690)],16,RO); fl(d,866,660,830,715,16)
        elif t<T(6)-.05:
            z=1.15+.75*ez((t-T(4))/.6); y=480+300*ez((t-T(4))/.6); d.at(540,y,banane,z,1,pi,0,0,ez((t-fe)/.5)); tx,ty=540-30*z,y-262*z
            if t<T(5): fl(d,250,ty+60,tx-70,ty+6,22); d.at(300,ty+150,lambda d:bandeau(d,"le bout noir",62),app(t,mt(E,4,"noir")))
            else: g=60*(1-ez((t-pi_)/.3)); d.at(tx-46-g,ty+20,doigt,.8,1,pi/2-.2); d.at(tx+46+g,ty+20,doigt,.8,1,-pi/2+.2); t>fe and d.at(200,780,lambda d:bandeau(d,"clac",80),app(t,fe))
        elif t<T(7)-.05: k=ez((t-T(6)-.1)/.9); d.at(540,500,banane,1.2,1,pi,max(.05,k)); k<1 and (d.at(540-150-150*k,300+120*k,doigt,.75,1,.9),d.at(540+130+150*k,300+120*k,doigt,.75,1,-.9)); d.at(890,150,coche,app(t,T(6,.6))*1.3)
        elif t<T(8)-.05: z=mt(E,7,"poignée"); m=1 if t>T(7,.45) else 0; d.at(430,400,banane,1.1,1,pi,1,m*.7); [d.L([(410-26*0,730+0)]*2,1)]; d.L([(400,770),(400,930)],150,INK); d.L([(400,770),(400,930)],128,SK); [d.L([(345,755+44*i-60),(470,750+44*i-60)],40,INK) or d.L([(345,755+44*i-60),(470,750+44*i-60)],28,SK) for i in range(4)]; d.at(790,730,lambda d:bandeau(d,"la poignée",66),app(t,z)); t>z and fl(d,640,710,540,715,18)
        else: suite(d,T(8),lambda d:d.at(120,30,metre,.62,1,0,.5+.5*sin(t_[0]*8)))
        t_[0]=t
    t_=[0]; E.back=back
# ================= 17 : le mètre =================
def lame(d,x0,x1,y,jeu=0,h=150,u=150,col=JA,zero=None):
    """ruban de x0 à x1, crochet à gauche ; jeu 0..1 : crochet sorti ; graduations à partir de zero"""
    d.R(x0,y-h/2,x1-x0,h,col); z=x0 if zero is None else zero; i=0
    while z+u/10*i<x1-8:
        x=z+u/10*i
        if x>x0+4: L=h*(.55 if i%10==0 else (.42 if i%5==0 else .26)); d.L([(x,y-h/2+4),(x,y-h/2+L)],6 if i%10==0 else 4); i%10==0 and i and d.T(str(i//10),x-26,y+h*.32,h*.36,INK,FT,True)
        i+=1
    e=22; X=x0-e-e*jeu; d.R(X,y-h/2-8,e,h+56,(.72,.76,.82),None,7); d.R(X+e,y-34,130+0*jeu,68,(.72,.76,.82),None,7); [d.O(X+e+38+52*k,y,11,(.5,.54,.6),None,5) for k in(0,1)]
def metre(d,jeu=0): lame(d,-420,40,0,jeu,110,120); d.S([(30,-190),(230,-190),(290,-120),(290,90),(30,90)],11,None,True,RO); d.O(165,-50,78,WH); d.T("m",165,-22,90,INK,FT,True)
def h17(E):
    T=E.T; E.tint=hexc("E6DDF7"); ex=mt(E,2,"exprès"); av=mt(E,3,"avance"); rc=mt(E,4,"recule"); BO=hexc("C99763"); E.fx=[(T(1,.4),'pop'),(ex,'ding'),(av,'pop'),(rc,'boum'),(T(5,.5),'pop'),(mt(E,6,"zéro"),'ding'),(mt(E,7,"bloque"),'boum')]
    def back(d):
        t=d.t; peint(d,"E6DDF7")
        if t<T(3)-.05:
            j=.5+.5*sin(t*9); d.at(590,470,metre,1.25,1,0,j if t<ex else 0); t<ex and (fl(d,130,690,40,690,16),fl(d,90,690,190,690,16)); t<T(2) and d.at(540,150,lambda d:bandeau(d,"cassé ?",80,RO,WH),app(t,mt(E,1,"cassé"))); d.at(540,150,lambda d:bandeau(d,"fait exprès",80,(.6,.9,.6)),app(t,ex)) if t>ex else 0
        elif t<T(5)-.05:
            m=t>=T(4); z=330; k=ez((t-(rc if m else av))/.35); jeu=(1-k) if m else k
            if not m: d.R(z,540,800,220,BO); [d.S([(z+60,590+50*i),(z+350,600+50*i),(1080,588+50*i)],5,mix(BO,INK,.25)) for i in range(3)]; lame(d,z+22*jeu,1100,440,jeu,190,300,JA,z); fl(d,560,250,760,250,20,RO); d.at(660,170,lambda d:bandeau(d,"je tire",64),app(t,T(3)+.2))
            else: d.R(-20,60,z-2,820,(.86,.80,.78)); [d.L([(-20,60+110*i),(z-22,60+110*i)],6) for i in range(8)]; lame(d,z+22+22*jeu-0,1100,440,jeu,190,300,JA,z); fl(d,760,250,560,250,20,RO); d.at(660,170,lambda d:bandeau(d,"je pousse",64),app(t,T(4)+.2)); d.R(-20,700,1130,260,BO)
            d.L([(z-2 if m else z,60),(z-2 if m else z,880)],6,RO)
        elif t<T(6)-.05:
            j=.5-.5*cos(t*5); lame(d,430,1100,480,j*2.2,360,900,JA); x=430-22-22*j*2.2; ep=mt(E,5,"épaisseur"); mm=mt(E,5,"millimètre"); d.at(540,130,lambda d:bandeau(d,"sa propre épaisseur" if t<mm-.1 else "environ 1 mm",70),app(t,ep if t<mm-.1 else mm-.1)); fl(d,200,740,340,740,18); fl(d,620,790,470,790,18)
        elif t<T(7)-.05:
            z=300; d.R(z,330,900,110,BO); lame(d,z+22,1100,270,1,120,260,JA,z); d.R(-20,520,z,330,(.86,.80,.78)); [d.L([(-20,520+110*i),(z-20,520+110*i)],6) for i in range(4)]; lame(d,z+22,1100,660,0,120,260,JA,z); d.L([(z,130),(z,880)],8,RO); d.at(z,110,lambda d:bandeau(d,"zéro",70,RO,WH),app(t,mt(E,6,"zéro"))); z2=mt(E,6,"deux"); d.at(920,150,coche,app(t,z2)*1.1); d.at(920,820,coche,app(t,z2+.15)*1.1)
        elif t<T(8)-.05:
            d.at(590,500,metre,1.25,1,0,.5+.5*sin(t*9)); d.at(210,250,lambda d:(d.R(-50,-90,100,190,WH),d.L([(-50,-90),(-20,-150),(20,-150),(50,-90)],8,None,True,RO),d.T("colle",0,24,40,INK,FT,True)),1.15,1,2.6 if False else .5); d.at(210,250,croix,app(t,mt(E,7,"bloque"))*1.9)
        else: suite(d,T(8),lambda d:d.at(0,120,pot,.95,1,0,1))
    E.back=back
# ================= 18 : le pot de peinture =================
PE=(.30,.70,.72)
def pot(d,coule=0,ela=0,niv=1,couv=0):
    d.L([(-210,-150),(-210,190),(210,190),(210,-150)],0,0,True,(.80,.84,.88)); d.S([(-210,190),(-110,222),(0,230),(110,222),(210,190)],10,None,False,(.80,.84,.88)); d.L([(-210,-150),(-210,190)],11); d.L([(210,-150),(210,190)],11); d.R(-206,-30,412,150,WH,None,6); d.O(0,45,44,PE,None,6); d.O(0,-150,210,(.88,.91,.94),None,11,62); d.O(0,-146,178,PE,None,7,47)
    for i,(x,h) in enumerate(((-175,120),(-120,210),(-60,90),(40,250),(105,130),(165,190))):
        if coule>0: y=-150+62*math.sqrt(max(0,1-(x/210)**2)); d.L([(x,y),(x,y+h*coule)],30,INK); d.L([(x,y),(x,y+h*coule)],19,PE)
    if ela>0: d.L([(-14,-214),(14,-214),(14,-84),(-14,-84)],7,None,True,RO); d.L([(-14,-84),(-14,206),(14,206),(14,-84)],7,None,True,RO)
    if couv: d.O(0,-168-couv*200,216,(.88,.91,.94),None,11,62); d.O(0,-172-couv*200,170,(.80,.84,.88),None,6,44)
def pinceau(d,pe=1,gout=0): d.L([(-22,-120),(-14,-380),(14,-380),(22,-120)],10,None,True,hexc("E0A35B")); d.R(-46,-130,92,64,(.78,.82,.88)); d.S([(-46,-66),(-50,0),(-24,62),(24,62),(50,0),(46,-66)],9,None,True,PE if pe else (.95,.88,.72)); gout and [d.S([(x,60+y),(x-10,84+y),(x,98+y),(x+10,84+y)],5,None,True,PE) for x,y in((-14,gout),(16,gout*.6))]
def h18(E):
    T=E.T; E.tint=hexc("FBDDE6"); es=mt(E,1,"essuies"); co=mt(E,2,"coule"); pa=mt(E,4,"passes"); tr=mt(E,5,"trempes"); ey=mt(E,5,"essuies"); rf=mt(E,7,"referme"); E.fx=[(co,'plouf'),(T(3,.4),'boing'),(pa+.5,'pop'),(tr+.3,'plouf'),(T(6),'pop'),(rf,'ding')]
    def back(d):
        t=d.t; peint(d,"FBDDE6"); table(d,800,"E9E4DC"); X,Y=540,560
        if t<T(3)-.05:
            k=ez((t-es)/2.2); c2=mt(E,2,"couvercle"); d.at(X,Y,pot,1.12,1,0,k); 
            if t<c2-.1: d.at(X+215+16*sin(t*7),Y-190,pinceau,.95,1,.75)
            else: d.at(X,Y,pot,1.12,1,0,1,0,1,.02+.05*abs(sin(t*14))); d.at(890,190,croix,app(t,c2+.2)*1.5)
        elif t<T(4)-.05: k=app(t,T(3)); s=1+.18*sin(t*9); d.at(540,430,lambda d:(d.O(0,0,230*s,None,INK,46,170/s),d.O(0,0,230*s,None,RO,30,170/s)),max(.01,k)); d.at(540,130,lambda d:bandeau(d,"un gros élastique",68),app(t,mt(E,3,"élastique")))
        elif t<T(5)-.05: k=ez((t-pa)/.7); d.at(X,Y,pot,1.12,1,0,0,k>=1); k<1 and d.at(X,Y-460*(1-k)-10,lambda d:(d.O(0,0,60,None,INK,34,250),d.O(0,0,60,None,RO,20,250)),1); t>mt(E,4,"milieu") and fl(d,840,200,600,330,20)
        elif t<T(7)-.05:
            d.at(X,Y,pot,1.12,1,0,0,1)
            if t<ey: u=sin(pi*cl((t-tr)/(ey-tr))); c=d.c; d.at(X-110,Y-390+250*u,pinceau,.95,1,-.1,t>tr+.4); u>.4 and (c.save(),c.rectangle(X-232,Y-172,466,130),c.clip(),d.at(X,Y-164,lambda d:d.O(0,0,199,PE,0,1,52),1),c.restore()); u>.4 and (d.L([(X-16,Y-240),(X+16,Y-240),(X+16,Y-94),(X-16,Y-94)],7,None,True,RO))
            else: s=24*sin(t*6); d.at(X-60+s,Y-262,pinceau,.95,1,-.45); g=((t*1.3)%1); [d.O(X-30+22*i,Y-215+70*((g+i*.5)%1),11,PE,None,5) for i in(0,1)]; t>T(6) and (fl(d,300,200,300,330,20,VE),d.at(300,150,lambda d:bandeau(d,"dans le pot",58,(.6,.9,.6)),app(t,T(6))))
        elif t<T(8)-.05: k=ez((t-rf+.4)/.5); d.at(X,Y,pot,1.12,1,0,0,0,1,1-k+.001 if t>rf-1.2 else 0); d.at(880,190,coche,app(t,T(7)+.3)*1.5)
        else: suite(d,T(8),lambda d:d.at(0,60,sauce,1.0,1,0,0))
    E.back=back
# ================= 19 : le petit pot de sauce =================
KE=(.86,.16,.12)
def sauce(d,k=0,n=1):
    """pot en papier plissé ; k 0..1 : on l'ouvre, il s'élargit et s'aplatit ; n : niveau de sauce"""
    R=150+190*k; b=105+75*k; h=190-120*k; ry=R*.27; rb=b*.27; N_=22
    P=[(R*cos(pi*i/N_),ry*sin(pi*i/N_)) for i in range(N_+1)]; Q=[(b*cos(pi*i/N_),h+rb*sin(pi*i/N_)) for i in range(N_+1)]; d.L(P+Q[::-1],9,None,True,WH)
    for i in range(1,N_): d.L([P[i],Q[i]],3.5,mix(WH,INK,.38-.2*k))
    d.O(0,0,R,(.93,.93,.95),None,10,ry); n and d.O(0,ry*.16,R*.84,KE,None,7,ry*.76)
def frite(d): d.L([(-17,-130),(17,-130),(17,120),(-17,120)],8,None,True,(1,.82,.36)); d.L([(17,-130),(30,-140),(30,108),(17,120)],7,None,True,(.93,.68,.22))
def h19(E):
    T=E.T; E.tint=hexc("CFE9E4"); pl=mt(E,3,"pliés"); ti=mt(E,4,"tire"); a5=mt(E,5,"assiette"); E.fx=[(mt(E,2,"trois"),'pop'),(pl,'pop'),(ti,'boing'),(a5,'ding'),(mt(E,6,"trempes"),'plouf'),(T(7),'pop')]
    def back(d):
        t=d.t; peint(d,"CFE9E4"); table(d,640,"D98E73") 
        if t<T(2)-.05: d.at(540,430,sauce,1.5,1,0,0); fl(d,170,300,270,390,20)
        elif t<T(3)-.05:
            z=mt(E,2,"trois"); [d.at(200+340*i,500,sauce,1.05*max(.01,1 if i==0 else app(t,z-.5+.3*i)),1,0,0) for i in range(3)]; w=1+.0*t; d.at(200+90*0,430+20*sin(t*6),frite,1.2,1,.25); d.at(540,170,lambda d:bandeau(d,"3 pots…",80,RO,WH),app(t,z))
        elif t<T(4)-.05: z=1.5+1.1*ez((t-T(3))/.8); d.at(540,470-140*ez((t-T(3))/.8),sauce,z,1,0,0); t>pl and [fl(d,230+310*i,880,260+280*i,740,20) for i in range(3)]; d.at(540,120,lambda d:bandeau(d,"des plis !",80),app(t,pl))
        elif t<T(6)-.05:
            k=ez((t-ti)/(T(5,.7)-ti)); d.at(540,430+110*k,sauce,1.35,1,0,k); R=(150+190*k)*1.35
            if t<T(5,.75): d.at(540-R-6,450+110*k,doigt,.8,1,.7); d.at(540+R+6,450+110*k,doigt,.8,1,-.7); fl(d,540-R-40,300,540-R-130,300,18); fl(d,540+R+40,300,540+R+130,300,18)
            else: d.at(540,170,lambda d:bandeau(d,"une petite assiette",70,(.6,.9,.6)),app(t,a5))
        elif t<T(7)-.05: d.at(540,540,sauce,1.35,1,0,1); u=abs(sin((t-T(6))*2.6)); d.at(470+60*sin(t*1.7),400+80*u-70,frite,1.35,1,.2); d.at(890,170,coche,app(t,mt(E,6,"battre"))*1.3)
        elif t<T(8)-.05:
            d.at(540,560,sauce,1.35,1,0,1); [d.at(540+x,400+30*sin(t*5+i*1.4),frite,1.15,1,r) for i,(x,r) in enumerate(((-250,-.7),(-90,-.25),(90,.25),(250,.7)))]; d.at(540,120,lambda d:bandeau(d,"un seul pot",80),app(t,T(7)))
        else: suite(d,T(8),lambda d:(touche(d.__class__ and d,"Ctrl",0,250) if False else (d.at(-150,40,lambda d:touche(d,"Ctrl",0),1.0),d.at(160,40,lambda d:touche(d,"C",0,190),1.0),d.T("?",0,-130,130,INK,FT,True))))
    E.back=back
# ================= 20 : l'historique du presse-papiers =================
def win(d,k=0): d.R(-95,-80+16,190,170,(.55,.58,.65)); d.R(-95,-90+22*k,190,160,mix(WH,JA,k)); [d.R(x,-10+22*k+y-44,40,40,BL,0) for x in(-44,4) for y in(0,48)]
def carte(d,txt,col=WH,w=620): rr(d,-w/2,-58,w,116,20,col,8); d.T(txt,0,20,56,INK,FT,True)
def ecran(d): rr(d,60,40,960,850,30,NU,10); d.R(90,72,900,786,WH,None,4)
def h20(E):
    T=E.T; E.tint=hexc("D6E2FB"); L=[("Mon adresse",(1,.92,.62)),("Le lien du film",(.78,.93,.80)),("Rendez-vous mardi",(.98,.80,.82))]; wi=mt(E,3,"Windows"); ve=mt(E,3,"V"); ou=mt(E,4,"oui"); cq=mt(E,6,"cliques"); cc=mt(E,6,"colle"); E.fx=[(T(1,.3),'pop'),(mt(E,1,"perdu"),'boum'),(wi,'pop'),(ve,'pop'),(ou,'ding'),(T(5,.6),'pop'),(cq,'pop'),(cc,'ding'),(T(7),'boum')]
    def back(d):
        t=d.t; peint(d,"D6E2FB")
        if t<T(2)-.05:
            p=mt(E,1,"perdu"); z2=mt(E,1,"autre"); g=ez((t-p)/.5); d.at(540-0*g,300+520*g*g,lambda d:carte(d,*L[0]),1.25*max(.01,app(t,.3)),1,.5*g); d.at(540,560,lambda d:carte(d,*L[1]),1.25*max(.01,app(t,z2))); t>p and d.at(540,240,lambda d:d.T("perdu ?",0,0,120,RO,FT,True),app(t,p))
        elif t<T(4)-.05:
            if t<T(3)-.05: d.at(360,480,lambda d:touche(d,"Ctrl",0),1.3); d.at(730,480,lambda d:touche(d,"V",0,190),1.3); d.at(540,480,croix,app(t,mt(E,2,"Contrôle"))*2.6)
            else: d.at(350,480,win,1.5*max(.01,app(t,T(3)-.05)),1,0,1 if t>wi else 0); d.at(740,480,lambda d:touche(d,"V",1 if t>ve else 0,190),1.5*max(.01,app(t,ve-.25))); t>ve and d.at(545,480,lambda d:d.T("+",0,40,130,INK,FT,True),1); t>wi and d.at(350,590,doigt,.7); t>ve and d.at(740,590,doigt,.7)
        elif t<T(5)-.05: ecran(d); d.at(540,330,lambda d:(d.T("Activer l'historique",0,-40,66,INK,FT,True),d.T("du presse-papiers ?",0,45,66,INK,FT,True))); d.at(540,600,lambda d:(rr(d,-170,-75,340,150,26,VE if t>ou else BL),d.T("Oui",0,26,84,WH,FT,True)),1.1 if t>ou else 1); d.at(620,640+120*(1-ez((t-ou+.5)/.5)),doigt,.7)
        elif t<T(7)-.05:
            ecran(d); s6=t>=T(6)-.05; d.T("Tout ce que tu as copié" if not s6 or t<cc-.1 else "",540,165,56,mix(INK,WH,.3),FT,True)
            if not s6 or t<cc-.1:
                for i in range(3): q=s6 and i==0 and t>cq; d.at(540,300+165*i,lambda d:carte(d,L[2-i][0] if not s6 else L[2-i][0],JA if (s6 and i==2 and t>cq) else L[2-i][1]),(1.2 if not(s6 and i==2 and t>cq) else 1.3)*max(.01,1 if s6 else app(t,mt(E,5,"tout")+.25*i)))
                s6 and d.at(700,660+140*(1-ez((t-cq+.6)/.5)),doigt,.7)
            else: d.T("Salut, c'est quoi",540,250,62,INK,FT,True); d.T("ton adresse ?",540,330,62,INK,FT,True); d.at(540,540,lambda d:carte(d,*L[0]),1.3*app(t,cc-.1)); d.at(870,730,coche,app(t,cc+.2)*1.2)
        elif t<T(8)-.05: d.at(540,430,lambda d:(d.S([(-90,-60),(-90,-190),(0,-250),(90,-190),(90,-60)],34,INK),rr(d,-160,-70,320,270,30,JA,11),d.T("****",0,120,130,INK,FT,True)),1.2); d.at(800,640,croix,app(t,mt(E,7,"mots"))*1.7)
        else: suite(d,T(8),lambda d:(d.S([(-90,-60),(-90,-170),(0,-230),(90,-170),(90,-60)],34,(.6,.64,.7)),rr(d,-160,-70,320,270,30,hexc("D9A441"),11),d.O(0,40,30,INK),d.L([(0,40),(0,100)],22,INK),d.O(95,178,13,INK),fl(d,230,260,125,196,16)))
    E.back=back
# ================= 21 : le trou du cadenas =================
def cadenas(d,coupe=0,eau=0,rot=0,roui=0,gt=0):
    """vu de face ; coupe : on voit l'intérieur ; eau 0..1 : niveau ; rot : clé tournée"""
    co=mix(hexc("E0AE4A"),(.60,.32,.18),roui); d.S([(-120,-90),(-120,-230),(0,-320),(120,-230),(120,-90)],58,INK); d.S([(-120,-90),(-120,-230),(0,-320),(120,-230),(120,-90)],38,mix((.72,.76,.82),(.60,.32,.18),roui))
    rr(d,-210,-100,420,350,36,co,12)
    if coupe:
        rr(d,-160,-50,320,240,22,(.96,.94,.90),8)
        if eau>0: h=232*eau; d.R(-154,186-h,308,h,(.45,.70,.95),0)
        d.R(100,190,26,66,(.96,.94,.90),0); d.L([(100,190),(100,256)],7); d.L([(126,190),(126,256)],7)
    else: d.O(0,60,44,(.35,.28,.2),None,8); d.L([(0,60),(0,130)],24,INK); d.O(113,228,15,INK)
    if roui>.3: [d.O(x,y,r,(.52,.26,.14),0) for x,y,r in((-150,-40,22),(-110,200,30),(150,20,18),(60,-60,14),(-40,215,16))]
def goutte(d,k=1,col=(.45,.70,.95)): d.S([(0,-30*k),(18*k,4*k),(0,24*k),(-18*k,4*k)],6,None,True,col)
def cle(d,col=(.80,.83,.88)): d.O(0,0,62,col,None,10); d.O(0,-14,20,d.bg,None,7); d.L([(-16,58),(16,58),(16,230),(-16,230)],8,None,True,col); d.L([(16,150),(48,150),(48,180),(16,180)],7,None,True,col); d.L([(16,200),(40,200),(40,226),(16,226)],7,None,True,col)
def h21(E):
    T=E.T; E.tint=hexc("CFE3EE"); tr=mt(E,1,"trou"); ru=mt(E,4,"rouille"); go=mt(E,6,"goutte"); E.fx=[(tr,'pop'),(T(3,.3),'plouf'),(mt(E,4,"bloque"),'boum'),(T(5,.5),'plouf'),(go,'pop'),(mt(E,7,"repart"),'ding')]
    pluie=lambda d,t:[d.L([(x,y),(x-10,y+44)],7,(.40,.62,.90)) for i in range(26) for x,y in [(60+(i*173)%1000,(t*900+i*211)%1000-60)]]
    def back(d):
        t=d.t; peint(d,"CFE3EE")
        if t<T(3)-.05: z=1.0+.75*ez((t-tr+.4)/.8); k=ez((t-tr+.4)/.8); d.at(540-110*k,470-190*k,cadenas,z*1.08); t>tr and (fl(d,880,860,540-110*k+113*z*1.08+34,470-190*k+228*z*1.08+26,24)); t>T(2) and d.at(310,860,lambda d:bandeau(d,"pas pour décorer",58),app(t,T(2)+.1))
        elif t<T(5)-.05:
            e=.75*ez((t-T(3))/(T(3,1)-T(3))); r=ez((t-ru+.3)/.8) if t>T(4) else 0
            pluie(d,t); d.at(540,520,lambda d:(cadenas(d,1,e,0,r),d.R(98,188,30,72,mix(hexc("E0AE4A"),(.60,.32,.18),r),0)),1.25); t>T(4) and d.at(900,170,croix,app(t,mt(E,4,"bloque"))*1.4)
        elif t<T(6)-.05: e=.75*(1-ez((t-T(5)-.2)/(T(5,1)-T(5)-.1))); d.at(540,430,cadenas,1.25,1,0,1,e); e>.02 and [d.at(540+113*1.25,770+((t*320+j*70)%210),goutte,1.1) for j in range(3)]; fl(d,850,700,850,860,20,VE); d.at(900,180,coche,app(t,mt(E,5,"ressort"))*1.3)
        elif t<T(7)-.05:
            c=d.c; d.at(540,600,cadenas,1.05,1,pi); hx,hy=540-113*1.05,600-228*1.05; y=min(hy-14,hy-150+260*((t-go)%1.1)); t>go and d.at(hx,y,goutte,1.0,1,0,1,JA); d.at(hx+30,hy-175,lambda d:(d.L([(-30,0),(-60,-60),(40,-110),(70,-50)],0,0,True,RO),d.L([(-30,0),(-60,-60),(40,-110),(70,-50)],9,None,True,RO),d.R(50,-190,140,130,RO)),1); d.at(790,250,lambda d:bandeau(d,"1 goutte d'huile",56),app(t,go))
        elif t<T(8)-.05: a=.9*sin((t-T(7))*5); d.at(540,430,cadenas,1.2); d.at(540,502,cle,1.15,1,a); d.at(890,180,coche,app(t,mt(E,7,"repart"))*1.4)
        else: suite(d,T(8),lambda d:d.at(0,170,tablev,.75,1,0,.09*sin(d.t*7)))
    E.back=back
# ================= 22 : la table bancale =================
def tablev(d,ang=0,verres=1,larg=230,court=0):
    """table vue de côté ; ang : bascule ; larg : demi-écart des pieds (change quand elle tourne)"""
    c=d.c; c.save(); c.rotate(ang); [d.L([(x-13,-290),(x+13,-290),(x+13,z),(x-13,z)],9,None,True,hexc("8B6B4A")) for x,z in((-larg,0),(-larg*.45,0),(larg*.45,0),(larg,-75*court))]; d.R(-330,-330,660,44,hexc("C99763"),None,10)
    if verres: d.L([(80,-450),(170,-450),(155,-334),(95,-334)],8,None,True,(.98,.78,.35)); d.S([(-190,-410),(-190,-334),(-90,-334),(-90,-410)],8,None,True,WH); d.S([(-90,-400),(-60,-390),(-66,-356),(-90,-350)],8)
    c.restore()
def tabdes(d,rot=0,ok=0):
    c=d.c; c.save(); c.rotate(rot); rr(d,-200,-200,400,400,30,hexc("C99763"),12); [d.O(x,y,34,VE if ok or i<3 else RO,None,8) for i,(x,y) in enumerate(((-150,-150),(150,-150),(150,150),(-150,150)))]; c.restore()
def h22(E):
    T=E.T; E.tint=hexc("FBE3C0"); q4=mt(E,5,"quatre"); co=mt(E,7,"court"); E.fx=[(T(1,.2),'boing'),(mt(E,2,"tranquille"),'pop'),(T(4),'vent'),(q4,'ding'),(mt(E,6,"démontré"),'pop'),(co,'boum')]
    sol=lambda d:(d.S([(-40,770),(140,750),(300,782),(480,752),(660,780),(850,748),(1120,775),(1120,980),(-40,980)],10,None,True,hexc("B9B4A8")),[d.S([(90+240*i,850),(150+240*i,840),(210+240*i,852)],6,mix(hexc("B9B4A8"),INK,.3)) for i in range(4)])
    def back(d):
        t=d.t; peint(d,"FBE3C0")
        if t<T(3)-.05:
            sol(d); d.at(540,772,tablev,1.25,1,.045*sin(t*8)); z=mt(E,1,"serviette"); d.at(330,745,lambda d:d.L([(-60,16),(-50,-14),(50,-14),(60,16)],8,None,True,WH),1.2*app(t,z)) if t>z else 0; t>T(2) and d.at(330,740,croix,app(t,mt(E,2,"serviette"))*1.3)
        elif t<T(5)-.05:
            r=(t-T(3)-.3)*.45 if t<T(4) else 0; r=max(0,min(pi/2,ez((t-T(3)-.4)/(T(4,1)-T(3)))*1.15)); [d.S([(x,y),(x+60,y-14),(x+120,y+4)],6,mix(d.bg,INK,.25)) for x,y in((90,160),(820,220),(120,760),(800,800),(480,90),(60,470))]; d.at(540,470,tabdes,1.15,1,0,r); R=390
            P=[(540+R*cos(a),470+R*sin(a)) for a in [-1.2+.95*i/8 for i in range(9)]]; d.S(P,20,BL); fl(d,*P[-2],*P[-1],20,BL); d.at(540,900,lambda d:bandeau(d,"un quart de tour max",58),app(t,mt(E,4,"quart")))
        elif t<T(6)-.05:
            if t<q4: d.at(540,470,tabdes,1.15,1,0,1.15)
            else: d.at(540,470,tabdes,1.15,1,0,1.15,1); d.at(540,470,coche,app(t,q4+.15)*1.7)
        elif t<T(7)-.05: d.R(120,110,840,560,hexc("3F6B55"),None,16); d.at(420,370,tabdes,.62,1,.2*t); d.T("+ ¼ tour",745,330,72,WH,FT,True); d.T("= stable",745,450,72,JA,FT,True); gars(d,190,905,'point',t,1.0,age=50,acc=('lunettes',),haut=(.55,.60,.75)); d.at(700,800,lambda d:bandeau(d,"démontré !",70),app(t,mt(E,6,"démontré")))
        elif t<T(8)-.05: d.R(-20,772,1130,220,hexc("D9D2C4")); a=.05*abs(sin(t*5)); c=d.c; d.at(540,772,lambda d:tablev(d,0,1,230,1),1.25,1,.03*sin(t*8)); fl(d,960,560,850,705,20); d.at(880,480,croix,app(t,co)*1.3)
        else: suite(d,T(8),lambda d:(cloud(d,(.62,.66,.75)),d.L([(10,20),(-50,140),(0,130),(-30,250),(70,100),(20,108),(50,20)],9,None,True,JA) if False else d.L([(10,20),(-50,140),(0,130),(-30,250),(70,100),(20,108),(50,20)],9,None,True,WH)))
    E.back=back
# ================= 23 : l'orage =================
def nuee(d,fl_=0): cloud(d,(.45,.49,.60)); fl_ and d.L([(10,14),(-46,110),(0,104),(-34,210),(62,84),(18,90),(46,14)],8,None,True,JA)
def h23(E):
    T=E.T; E.tint=hexc("5A648A"); bo=mt(E,3,"boum"); ec=mt(E,1,"éclair"); km=mt(E,4,"deux"); E.fx=[(ec,'pop'),(bo,'boum'),(bo+.1,'vent'),(km,'ding'),(T(6,.8),'boum'),(mt(E,7,"rentre"),'pop')]; no=["un","deux","trois","quatre","cinq","six"]
    def back(d):
        t=d.t; peint(d,"5A648A"); W_=(.95,.96,1)
        sol=lambda:(d.S([(-40,800),(250,770),(600,800),(900,775),(1120,800),(1120,980),(-40,980)],10,None,True,hexc("4B7A57")))
        if t<T(4)-.05:
            e=t-ec if t<T(3) else 9; 
            if 0<e<.12 or .2<e<.28: peint(d,(.95,.95,.80))
            sol(); d.at(800,240,nuee,1.6,1,0,(0<e<.9)); d.at(420,160,nuee,1.1); gars(d,220,810,'stand',t,1.25,eyes='O' if e<9 and e>0 or t>bo else 'o',look=1)
            if t>T(2) and t<T(3): d.at(620,520,lambda d:bandeau(d,"compte !",84),app(t,mt(E,2,"compte")))
            if T(3)<=t<bo:
                n=sum(t>=mt(E,3,w) for w in no); n and d.at(560,640,lambda d:d.T(str(n),0,0,330,JA,FT,True),app(t,mt(E,3,no[n-1]),.15))
            if t>=bo and t<T(4): d.at(600,600,lambda d:d.T("BOUM",0,0,200,WH,FT,True),app(t,bo,.15)*(1+.04*sin(t*50)))
        elif t<T(5)-.05: d.T("6 secondes ÷ 3",540,300,104,W_,FT,True); d.at(540,520,lambda d:d.T("= 2 km",0,0,190,JA,FT,True),app(t,km)); d.at(200,760,nuee,.9,1,0,1); gars(d,900,880,'stand',t,.62,face=-1); d.L([(330,790),(800,790)],10,W_)
        elif t<T(6)-.05:
            s=mt(E,5,"son"); d.at(190,300,nuee,1.0,1,0,1); gars(d,930,860,'stand',t,.9,face=-1); u=cl((t-T(5))/.5); d.L([(300,400),(300+500*u,400)],18,JA); d.T("lumière",560,360,60,JA,FT,True); 
            if t>s: v=cl((t-s)/(T(5,1)-s)); [d.S([(300+500*v-60*j,570),(330+500*v-60*j,630),(300+500*v-60*j,690)],13,W_) for j in range(4) if 500*v-60*j>0]; d.T("son : 3 s par km",560,530,60,W_,FT,True)
        elif t<T(7)-.05:
            sol(); k=ez((t-T(6))/(T(6,1)-T(6))); d.at(900-420*k,230,nuee,1+.9*k,1,0,int(t*3)%3==0); gars(d,220,810,'stand',t,1.2,eyes='O',look=1); [d.at(480+190*i,680,lambda d:bandeau(d,s_,66),app(t,T(6)+.55*i)) for i,s_ in enumerate(("6 s","4 s","2 s"))]
        elif t<T(8)-.05:
            sol(); d.at(740,800,maison,2.0); d.at(300,190,nuee,1.6,1,0,int(t*3)%3==0); z=mt(E,7,"rentre"); u=ez((t-z+.3)/1.2); [d.L([(x,y),(x-10,y+44)],7,(.70,.80,1)) for i in range(22) for x,y in [(60+(i*173)%1000,(t*900+i*211)%760-40)]]; u<1 and gars(d,180+540*u,815,'run' if u>0 else 'stand',t,1.05,eyes='O'); d.at(900,150,coche,app(t,z+.9)*1.3)
        else: suite(d,T(8),lambda d:d.at(0,30,sachet,1.0,1,0,.0))
    E.back=back
# ================= 24 : le sachet =================
SO=(.95,.55,.20)
def sachet(d,niv=0,mou=0,ferme=0):
    """sachet transparent à fermeture ; mou : il s'écroule"""
    w=150; dx=120*mou; dy=190*mou; d.S([(-w,200),(-w-8,0),(-w+dx*.7,-190+dy),(w+dx,-190+dy*1.25),(w+10,0),(w,200)],9,None,True,mix(d.bg,WH,.65)); 
    if niv>0: h=300*niv; d.L([(-w+8,194),(-w+4,194-h),(w-4,194-h),(w-8,194)],0,0,True,SO)
    d.L([(-w+dx*.7,-165+dy),(w+dx,-165+dy*1.25)],14,BL)
def grandv(d): d.L([(-190,-170),(190,-170),(150,230),(-150,230)],0,0,True,mix(d.bg,VV,.75)); d.L([(-190,-170),(-150,230),(150,230),(190,-170)],13)
def casser(d): d.S([(-170,-90),(-160,60),(-90,110),(90,110),(160,60),(170,-90)],11,None,True,(.55,.60,.70)); d.L([(165,-60),(370,-90)],34,INK); d.O(0,-90,170,SO,None,10,34)
def h24(E):
    T=E.T; E.tint=hexc("DDEBC8"); cr=mt(E,1,"écroule"); ra=mt(E,4,"rabats"); ve=mt(E,6,"verses"); fe=mt(E,7,"fermes"); E.fx=[(cr,'plouf'),(mt(E,2,"trois"),'pop'),(mt(E,3,"verre"),'pop'),(ra,'boing'),(ve,'plouf'),(fe,'ding')]
    def dans(d,k,n,X=540,Y=540):
        """sachet dans le verre ; k : bords rabattus"""
        d.at(X,Y,lambda d:(d.L([(-176,-170-120*(1-k)),(176,-170-120*(1-k)),(140,216),(-140,216)],7,None,True,mix(d.bg,WH,.65)),n>0 and d.L([(-140-34*n,212-330*n),(140+34*n,212-330*n),(138,212),(-138,212)],0,0,True,SO),d.L([(-190,-170),(-150,230),(150,230),(190,-170)],13),k<1 and d.L([(-176,-160-120*(1-k)),(176,-160-120*(1-k))],14,BL),k>0 and (d.L([(-196,-178),(196,-178),(206,-178+130*k),(-206,-178+130*k)],9,None,True,mix(d.bg,WH,.8)),d.L([(-206,-178+130*k),(206,-178+130*k)],14,BL))),1.2)
    def back(d):
        t=d.t; peint(d,"DDEBC8"); table(d,800)
        if t<T(3)-.05:
            m=ez((t-cr+.2)/.5); d.at(560,560,sachet,1.2,1,0,.12+.0*m,m); t<cr-.1 and d.L([(470,300),(530,330),(545,470),(545,740)],34,SO); d.at(330-60*m,230,casser,.9,-1,.35 if t<T(2) else 0); m>.3 and t<T(2) and d.S([(150,800),(320,770),(560,790),(760,775),(960,800)],10,None,True,SO); t>T(2) and d.at(815,250,lambda d:bandeau(d,"3 mains ?!",74,RO,WH),app(t,mt(E,2,"trois")))
        elif t<T(4)-.05: d.at(540,525,grandv,1.2*max(.01,app(t,T(3)+.1))); d.at(540,130,lambda d:bandeau(d,"un grand verre",74),app(t,mt(E,3,"verre")))
        elif t<T(6)-.05:
            u=ez((t-T(4))/.7); k=ez((t-ra)/.7)
            if u<1: d.at(540,520-420*(1-u),sachet,1.05); d.at(540,540,lambda d:d.L([(-190,-170),(-150,230),(150,230),(190,-170)],13),1.2)
            else: dans(d,k,0)
            if 0<k: [d.S([(540+s*250,230),(540+s*330,300),(540+s*320,430)],16,RO) or fl(d,540+s*326,400,540+s*314,450,16) for s in(-1,1)]
            t>T(5) and d.at(540,120,lambda d:bandeau(d,"comme une poubelle",68),app(t,mt(E,5,"poubelle")))
        elif t<T(7)-.05:
            n=.85*ez((t-ve)/1.0); dans(d,1,n); d.at(290,170,casser,.85,-1,-.0); 0<n<.84 and d.S([(440,130),(500,170),(520,330),(524,770-300*n)],38,SO) if False else None
            0<n<.84 and d.L([(438,110),(520,150),(540,300),(540,740-380*n)],40,SO); d.at(900,200,coche,app(t,ve+1)*1.3)
        elif t<T(8)-.05: u=ez((t-T(7))/.6); d.at(320,480,sachet,1.25*max(.01,u),1,0,.75); d.at(800,560,grandv,1.0); t>fe and fl(d,150,262,500,262,18,VE); d.at(800,250,lambda d:bandeau(d,"verre propre",62,(.6,.9,.6)),app(t,mt(E,7,"propre")))
        else: suite(d,T(8),lambda d:(d.O(0,40,120,SO,None,10),[d.L([(160*cos(a),40+160*sin(a)),(215*cos(a),40+215*sin(a))],14) for a in [i*pi/5+.3*d.t for i in range(10)]],d.T("?",0,95,150,INK,FT,True)))
    E.back=back
# ================= 25 : le coucher de soleil =================
def mainh(d,lum=0,num=False):
    """main à plat, vue de dos, doigts à l'horizontale vers la gauche ; bas du petit doigt en y=0, un doigt = 80"""
    c=d.c; c.set_line_cap(1)
    d.L([(120,-330),(700,-300),(700,-20),(120,0)],0,0,True,SK); d.L([(130,-326),(700,-300)],9); d.L([(130,-4),(700,-20)],9)
    for i in range(4):
        y=-40-80*i; x=[-150,-230,-250,-200][i]
        for w,co in((80,INK),(62,JA if i<lum else SK)): c.set_line_width(w); c.set_source_rgb(*co); c.move_to(x,y); c.line_to(170,y); c.stroke()
        d.O(x-8,y,17,(1,.93,.88),None,4); num and i<lum and d.T(str(i+1),60,y+17,50,INK,FT,True)
def h25(E):
    T=E.T; E.tint=hexc("FFD9A8"); ho=mt(E,3,"horizon"); un=mt(E,4,"doigt"); qh=mt(E,4,"quart"); q4=mt(E,5,"quatre"); he=mt(E,5,"heure"); dm=mt(E,6,"deux"); fi=mt(E,7,"fixe"); E.fx=[(T(2,.2),'pop'),(ho,'pop'),(qh,'ding'),(he,'ding'),(dm,'pop'),(fi,'boum')]
    def ciel(d,ys=300,yh=700,xs=330): peint(d,"FFD9A8"); d.R(-20,yh-150,1130,150,mix(hexc("FFD9A8"),(1,.55,.40),.45),0); d.O(xs,ys,78,(1,.62,.22),None,9); vagues_(d,yh)
    def vagues_(d,yh): d.R(-20,yh,1130,400,hexc("5C9DC4")); [d.S([(80+260*i+40*(j%2),yh+60+70*j),(130+260*i+40*(j%2),yh+50+70*j),(180+260*i+40*(j%2),yh+60+70*j)],7,WH) for i in range(4) for j in range(3)]
    def back(d):
        t=d.t
        if t<T(2)-.05: ciel(d); d.R(-20,800,1130,200,hexc("E8CF9A")); gars(d,700,850,'think',t,1.3,face=-1); d.at(540,150,lambda d:bandeau(d,"nuit dans… ?",76),app(t,mt(E,1,"nuit")))
        elif t<T(3)-.05: ciel(d); d.R(-20,800,1130,200,hexc("E8CF9A")); gars(d,700,850,'point',t,1.3,face=-1); fl(d,560,470,430,470,18)
        elif t<T(7)-.05:
            z2=t>dm and t>=T(6); ys=300 if not z2 else 700-8*46-30; yh=700
            if t<T(6)-.05:
                ciel(d,700-320-70,yh,250); dy=300*(1-ez((t-T(3))/max(.3,ho-T(3)))); n=0 if t<ho+.2 else (min(4,1+int((t-ho-.2)/.3)) if t<T(4) else (1 if t<T(5) else (min(4,1+int((t-q4)/.12)) if t>q4 else 1)))
                d.at(500,yh+dy,lambda d:mainh(d,n,True),1); d.L([(0,yh),(1080,yh)],9,RO)
                T(4)<=t<T(5) and d.at(400,860,lambda d:bandeau(d,"1 doigt = 15 min",74),app(t,qh)); t>=T(5) and d.at(400,860,lambda d:bandeau(d,"4 doigts = 1 heure",74),app(t,he-.2))
            else: ciel(d,yh-640-70 if False else 90,yh,190); d.at(520,yh,lambda d:mainh(d,4),.85); d.at(520,yh-275,lambda d:mainh(d,4),.85*max(.01,app(t,T(6)))); d.L([(0,yh),(1080,yh)],9,RO); d.at(400,860,lambda d:bandeau(d,"2 mains = 2 heures",74),app(t,mt(E,6,"heures")))
        elif t<T(8)-.05: ciel(d,280,700,300); d.R(-20,800,1130,200,hexc("E8CF9A")); gars(d,720,850,'hands',t,1.3,face=-1); d.at(300,280,croix,app(t,fi)*2.0); d.at(700,190,lambda d:bandeau(d,"à peu près !",66),app(t,T(7)+.2)) if t<fi-.1 else d.at(700,190,lambda d:bandeau(d,"ne fixe pas le soleil",60,RO,WH),app(t,fi))
        else: suite(d,T(8),lambda d:(anneau(d),d.at(0,150,cle,.8,1,.3)),500)
    E.back=back
# ================= 26 : le porte-clés =================
def anneau(d,ec=0):
    """anneau à deux tours ; ec : écartement"""
    for dy in(16+34*ec,-16-34*ec): d.O(0,dy,150,None,INK,40); d.O(0,dy,150,None,(.74,.78,.85),24)
def pince(d,s=0):
    """dégrafeuse vue de côté, dents vers la gauche ; s : serrée"""
    for m in(-1,1): c=d.c; c.save(); c.translate(320,0); c.rotate(-m*(.24-.20*s)); c.translate(-320,0); d.L([(20,m*52),(-84,m*26),(-104,-m*10),(-60,-m*2),(20,m*6)],8,None,True,(.80,.84,.90)); d.S([(330,-m*16),(150,m*8),(0,m*8),(-6,m*58),(150,m*70),(330,m*24)],10,None,True,NU if m<0 else (.3,.32,.38)); c.restore()
    d.O(318,0,17,(.80,.84,.90),None,7)
def h26(E):
    T=E.T; E.tint=hexc("F3D3E3"); on=mt(E,1,"ongle"); pi_=mt(E,3,"pince"); gl=mt(E,4,"glisse"); se=mt(E,5,"serres"); pa=mt(E,6,"passes"); to=mt(E,6,"tourner"); E.fx=[(on,'boum'),(pi_,'pop'),(gl+.5,'pop'),(se,'boing'),(pa+.4,'pop'),(T(7),'ding')]
    def back(d):
        t=d.t; peint(d,"F3D3E3")
        if t<T(2)-.05: x=10*sin(t*26); d.at(480,430,anneau,1.5); d.at(745+x,440,doigt,1.1,1,-pi/2+.2); t>on and [d.L([(770+110*cos(a),400+110*sin(a)),(770+180*cos(a),400+180*sin(a))],14,RO) for a in(-2.3,-1.6,-.9,-.3)]; t>on and d.at(780,790,lambda d:bandeau(d,"aïe !",90,RO,WH),app(t,on))
        elif t<T(4)-.05:
            table(d,740); d.R(120,420,170,320,BL); [d.L([(150+40*i,420),(150+40*i-10+8*i,270)],20,c_) for i,c_ in enumerate((RO,JA,VE))]; d.R(800,640,220,100,NU); d.R(790,590,240,52,(.3,.32,.38)); d.at(910,560,lambda d:d.T("agrafeuse",0,0,40),1); k=app(t,pi_-.3); d.at(420,590,pince,1.05*max(.35,k) if t>T(3) else .5,1,0,.2); t>T(3) and d.at(560,170,lambda d:bandeau(d,"l'ôte-agrafes",80),app(t,pi_))
        elif t<T(6)-.05:
            g=ez((t-gl-.1)/.7); s=ez((t-se)/.5); d.at(400,470,lambda d:anneau(d,.25*g+.75*s),1.4); d.at(400+210+70+260*(1-g)-60*s,470,pince,1.1,1,0,s); s>.9 and (fl(d,180,300,180,215,18,VE),fl(d,180,640,180,725,18,VE)); s>.9 and d.at(880,150,coche,app(t,se+.6)*1.3)
        elif t<T(7)-.05: e=1-ez((t-to-.6)/.4); u=ez((t-pa+.2)/.6); a=1.3*ez((t-to)/.8); d.at(500,330,lambda d:anneau(d,e),1.25); c=d.c; d.at(500+187*cos(a)+300*(1-u),330+187*sin(a)+20,cle,1.25,1,0)
        elif t<T(8)-.05: d.at(540,300,anneau,1.15); [d.at(540+x,300+y,cle,1.15,1,r,co) for x,y,r,co in((-90,150,.35,(.95,.80,.35)),(0,175,0,(.80,.83,.88)),(90,150,-.35,(.80,.62,.50)))]; d.at(880,190,coche,app(t,T(7)+.1)*1.5)
        else: suite(d,T(8),lambda d:(d.S([(-250,-50),(-240,90),(-190,120),(0,120),(50,90),(60,-50)],11,None,True,(.55,.60,.70)),d.L([(56,-20),(320,-50)],56,INK),d.L([(56,-20),(320,-50)],38,(.35,.38,.45)),d.O(300,-48,12,JA,None,5),fl(d,360,130,312,-4,18)))
    E.back=back
