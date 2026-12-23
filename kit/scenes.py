from moteur import *
def cities(d,y=GY,par=.45,sp=300,far=False): d.strip(par,sp,y,imm,.15,far=far)
def hills(d,y=GY,par=.15): d.strip(par,760,y,mont,.3,far=True)
def soc(d,X,Y,k=.7,rot=0,par=None): d.w(X,Y,chauss,k,1,rot)
def nuit(d,a): 
    if a>0: d.c.set_source_rgba(.12,.14,.32,.42*a); d.c.rectangle(-d.m,-d.m,W+2*d.m,H+2*d.m); d.c.fill()
def astres(d,t0,t1,n,y=760):
    """soleils et lunes qui passent n fois entre t0 et t1"""
    k=(d.t-t0)/(t1-t0)*n
    if 0<=k<n:
        for q,f in((k%1*2,soleil),((k+.5)%1*2,lune)):
            if q<1.15: d.at(-120+1320*q/1.0,y+260-480*sin(pi*min(1,q)),f)
def bub(d,x,y,txt,a,b,s=64,dr=1,k=1):
    t=d.t
    if a<=t<b: d.at(x,y,bulle,k*ez((t-a)/.15)*(1 if b-t>.12 else max(.05,(b-t)/.12))+.01,1,0,txt,s,dr)
def pluie(d,n=70,a=1):
    for i in range(int(n*a)):
        x=rnd(i,1)*1300-60; y=(rnd(i,2)*2000+d.t*1500*(.8+.4*rnd(i,3)))%2000; d.L([(x,y),(x-10,y+46)],4,mix(d.bg,(.25,.35,.6),.55))
def neige(d,n=60):
    for i in range(n): d.O((rnd(i,1)*1200+30*sin(d.t+i)-d.cam*.6)%1200-60,(rnd(i,2)*2000+d.t*130*(.7+.6*rnd(i,3)))%2000,7,WH,0)
def zz(d,x,y):
    for i in range(3): k=(d.t*.6+i/3)%1; d.T("z",x+60*k+20*i,y-170*k,40+40*k)

def e1(E):
    T,F=E.T,E.fin; E.tint=hexc("F3E2C4"); m6=T(6,.55)
    E.build([(0,'crawl',150),(T(5),'crawl',90),(T(6),'sad',0),(m6,'crawl',-150,0,-1),(T(8),'sit',0,0,-1),(T(9),'crawl',210),(T(9)+(T(8)-m6)*150/210,'dig',0),(F+.2,'stand',0)])
    E.mood=[(T(6),0),(T(9),1),(F+.9,.1)]; E.eyes=[(T(6),'-'),(T(7),'o'),(T(8),'-'),(T(9),'g'),(F+.3,'O')]; E.fx+=[(T(6)+.2,'boum'),(T(7),'ding'),(F+.1,'pop')]
    Xe=E.X(T(6))+230
    def back(d):
        t=d.t; Xw=min(Xe,E.X(t)+230) if t<T(6) else Xe
        c=d.c; c.set_source_rgb(*mix(d.bg,(.5,.32,.16),.42)); c.paint(); br=mix(d.bg,(.5,.32,.16),.6)
        d.L([(-40,-40),(W+40,-40),(W+40,470),(-40,470)],0,0,True,d.bg); d.L([(-40,470),(W+40,470)],9); d.strip(1,170,470,herbe,.6)
        d.strip(1,310,1560,lambda d,i:(caillou(d) if i%3 else os_(d)),.8); d.strip(1,270,1760,caillou,.9); d.strip(1,330,760,lambda d,i:d.S([(0,-280),(20,-200),(-20,-120),(16,-40)],7,br),.7)
        d.w(E.X(T(2))+190,900,caillou,1.6); d.w(E.X(T(2))+330,880,caillou,2); d.w(E.X(T(3))-60,1440,os_,1.7,1,.3); d.w(E.X(T(4))+290,1610,velo,1.5,1,-.35); soc(d,E.X(T(4))+385,1405,.8,.6)
        x=d.wx(Xw); y0=GY-330
        d.L([(-60,y0),(x-40,y0),(x,y0+90),(x+22,y0+200),(x,GY-30),(x-20,GY),(-60,GY)],0,0,True,d.bg); d.L([(-60,y0),(x-40,y0),(x,y0+90),(x+22,y0+200),(x,GY-30),(x-20,GY),(-60,GY)],9)
        k=ez((t-F-.7)/.8); q=ez((t-F-2.2)/1.4); 
        if t>T(7)-.2: 
            d.S([(x+36,GY-170),(x+120,GY-215),(x+330,GY-190),(x+340,GY+14),(x+40,GY+14)],0,0,True,d.bg); d.w(Xe+165+700*q,GY+4-(20*abs(sin(t*14)) if q else 0),coffre,.95)
        if t>F: d.L([(x+320,GY-200),(x+900,GY-200),(x+900,GY+10),(x+320,GY+10)],0,0,True,d.bg); 
        if t>F+.4: d.w(Xe+165+700*q,GY+4-(20*abs(sin(t*14)) if q else 0),coffre,.95); d.w(Xe+900-610*k+660*q,GY,chien,1.1,-1 if q<.05 else 1)
        for i,s in enumerate(("Arrête !","Laisse tomber","Rentre !")): bub(d,(230,800,520)[i],(620,650,560)[i],s,T(5)+.4*i,T(6),54)
    def front(d):
        t=d.t; g=E.key(t)
        if g[1] in('crawl','dig') and g[4]!=-1: x,y=d.hand; d.L([(x-40,y-30),(x+50,y+16)],10); d.L([(x+44,y-6),(x+92,y+14),(x+72,y+50),(x+30,y+36)],None,None,True,WH)
        if t<T(6) or (g[1]=='dig'): 
            for i in range(7): k=(t*2.4+rnd(i))%1; d.O(CX+190-150*k,GY-60-260*k*(1-k)*2*rnd(i,2)-20,7,d.t3,None,4)
        if T(6)<t<T(9): d.w(Xe-120,GY-6,lambda d:(d.L([(-60,0),(50,-8)],10),d.L([(44,-30),(96,-14),(84,14),(40,12)],None,None,True,WH)))
    E.back,E.front=back,front
def mur(d,h=1500,w=170):
    d.L([(w/2,0),(w/2+120,-90),(w/2+120,-90-h),(w/2,-h)],None,None,True,d.t3); d.R(-w/2,-h,w,h,d.t2)
    for j in range(int(h/70)): d.L([(-w/2,-70*j),(w/2,-70*j)],5); d.L([((-30 if j%2 else 30),-70*j),((-30 if j%2 else 30),-70*j-70)],5)
def e2(E):
    T,F=E.T,E.fin; E.tint=hexc("E3EAF0"); tp=F+1.5
    E.build([(0,'run',430),(T(1,.8),'up',0),(T(3),'up',0),(T(7),'push',0),(T(8),'walk',-230),(T(9),'stand',0),(T(9)+.6,'think',0),(T(10),'hands',0),(T(11),'walk',560),(tp,'fall',0),(tp+.2,'lie',0)],[(T(3),240),(T(5),420,.9),(T(3)+1.0 if T(5)-T(3)>1.6 else T(3)-.8,200,.6)])
    E.mood=[(T(4),.2),(T(6),0),(T(9),.9),(F,1),(tp+.1,0)]; E.eyes=[(T(1,.8),'O'),(T(3),'g'),(T(6),'x'),(T(7),'g'),(T(9),'O'),(T(10),'o'),(F,'^'),(tp,'x')]; E.fx+=[(T(4),'boum'),(T(6),'boum'),(T(9)+.1,'ding'),(tp,'boum')]
    XW=E.X(T(1,.8)+.3)+175; XP=E.X(tp)+95
    E.zoom=lambda t:1-.4*ez((t-T(8,.3))/1.2)+.4*ez((t-T(11)-.2)/1.4)
    def back(d):
        d.cloud(); cities(d,GY-60,.4,310,True); cities(d,GY,.75,360); d.ground(); d.w(E.X(0)+300,GY,lampad); d.w(XW,GY,mur); d.w(XP,GY+60,lampad,1.15)
        d.strip(.75,360*9,GY,lambda d,i:d.at(-55,-470,chauss,.55),0)
    E.gq=lambda d:dict(y=GY+60*ez((d.t-T(11))/.4)); E.back=back
    def front(d):
        if tp<d.t: [d.T("★",d.head[0]+80*cos(d.t*5+i*2.1),d.head[1]-60+24*sin(d.t*5+i*2.1),46,None,"DejaVu Sans") for i in range(3)]
    E.front=front
def echelle(d,x,y0,y1):
    d.L([(x-42,y0),(x-42,y1)],9); d.L([(x+42,y0),(x+42,y1)],9); y=y0-(0)
    n=int((y0-y1)/64)
    for i in range(n):
        yy=y0-64*i
        if -80-d.m<yy<H+80+d.m: d.L([(x-42,yy),(x+42,yy)],7)
def e3(E):
    T,F=E.T,E.fin; E.tint=hexc("DCEEF7"); a=T(2)-.1; j=T(8)+.45; s=j+1.75; c2=F+.4
    E.build([(0,'climb',0,430),(a,'walk',230,0),(a+.75,'shake',0,0),(T(8),'run',330,0),(j,'jump',200,-1250),(s,'swim',0,0),(T(10),'swim',110,0),(F,'swim',0,0),(c2,'climb',0,620)],[(j-.05,170,.6)])
    E.mood=[(a,.2),(a+1,0),(T(9),1)]; E.eyes=[(a+.4,'O'),(T(8),'x'),(j,'O'),(s,'^'),(c2,'o')]; E.fx+=[(s,'plouf'),(c2,'plouf')]
    X0=E.X(0)+88; Xb=E.X(j)+30; yb=GY-E.Y(a+.7); sea=1200-E.Y(s+.6); X2=E.X(F+1)+88
    def back(d):
        t=d.t; astres(d,a+.6,T(8),4,560); d.strip(.6,520,900,lambda d,i:cloud(d),.5); 
        for i in range(9): d.at((i*397+130)%1080,d.wy(300-i*520),cloud,.8+.4*rnd(i))
        echelle(d,d.wx(X0+20),d.wy(GY+960),d.wy(yb)) if t<s else 0
        if t<s: y=d.wy(yb); x=d.wx(X0-60); d.R(x,y,d.wx(Xb)-x,24,WH)
        for i in range(14): d.w(E.X(j)+100+260*rnd(i),yb+300+i*210,oiseau,1,1,0,i) if t>a else 0
        if t>F-.3: echelle(d,d.wx(X2),d.wy(sea)+500,-100)
    def front(d):
        t=d.t; y=d.wy(sea)
        if y<H+100:
            xs=d.wx(X2)-260
            if t>T(6): 
                d.at(CX+330-60*sin(t),y+10,requin,.9,-1)
                if t>F: bub(d,CX+300,y-130,"Bravo !",F+.7,99,60)
            d.at(CX+305-60*sin(t),y-95,chauss,.5)
            vagues(d,y+20); 
            for i in range(5): d.at((i*300-d.cam)%1500-200,y+260+70*(i%3),poisson,1,1 if i%2 else -1)
            if s<t<s+.7: k=(t-s)/.7; [d.O(CX+(i-5)*50*k*1.4,y-420*k*(1-k)*2*(1-abs(i-5)/7),13,WH,None,6) for i in range(11)]
        bub(d,CX+230,760,"Chute ?",T(4),T(5),56); bub(d,CX+230,760,"Plat ?",T(5),T(6),56); bub(d,CX+210,760,"Requins ?",T(6),T(8),56)
    E.gq=lambda d:dict(y=GY-150*ez((d.t-j)/.5)+0*ez((d.t-c2)/.3)); E.back,E.front=back,front
def plan(d,i=0): d.L([(-60,0),(0,-170),(60,0)],8); d.R(-95,-330,190,180,(.86,.92,1)); d.at(0,-172,bateau,.42)
def radeau(d,n=3): d.R(-110,-26,220,26,WH); d.L([(-40,-26),(-40,0)],5); d.L([(35,-26),(35,0)],5)
def e4(E):
    T,F=E.T,E.fin; E.tint=hexc("F8EBCF")
    E.build([(0,'walk',250),(T(3),'cheer',0),(T(4),'stand',0),(T(5),'walk',170),(T(8),'stand',0),(T(9),'think',0),(T(10),'walk',170),(F,'row',150)]); E.mood=[(T(3),1),(T(8),.2),(T(10),.8),(F,1)]; E.eyes=[(T(3),'^'),(T(4),'O'),(T(5),'o'),(T(8),'O'),(T(9),'-'),(T(10),'o'),(F+.3,'^')]
    E.fx+=[(T(5)+.3,'plouf'),(T(7)+.4,'plouf'),(T(8),'ding'),(F+.2,'pop'),(T(4)+.4,'boum'),(T(4)+.9,'boum'),(T(6)+.3,'boum')]
    def back(d):
        t=d.t; d.cloud(480); d.at(860,620,soleil); vagues(d,980,.3,mix(d.bg,(.45,.7,.85),.45),10); d.strip(.2,700,985,lambda d,i:bateau(d),.6,.35,True)
        # voisin en mer
        V=dict(col=None)
        def vois(d,x,y,pz,sink,sail,fl=1):
            d.at(x,y+160*sink,lambda d:(radeau(d),P(d,0,-26,pz,k=.62,acc=('casquette',)),sail and (d.L([(80,-26),(80,-260)],8),d.at(100,-150,chauss,2.0))),1,1,.5*sink)
        w=1110
        if T(4)<=t<T(6): k=ez((t-T(5)-.2)/.9); vois(d,250+60*min(t-T(4),2.5),w,'hammer' if t<T(5) else 'cheer',1.5*k,0)
        elif T(6)<=t<T(8): k=ez((t-T(7)-.6)/.9); vois(d,300+190*(t-T(6))*.8,w,'hammer' if t<T(7) else 'wave',1.5*k,0)
        elif t>=T(8): d.at(800,1075,lambda d:(d.S([(-230,20),(-120,-60),(40,-80),(170,-40),(240,20)],None,None,True,WH),d.S([(110,-60),(130,-190),(100,-300)],12),[d.S([(100,-300),(100+90*cos(a),-330+50*sin(a)),(100+130*cos(a),-280+60*sin(a))],8) for a in(0,1,2.2,3.3,5)],P(d,-60,-66,'cheer',k=.6,acc=('casquette',),eyes='^')),.95)
        if t>=T(8): d.at(470+20*sin(t),1120,lambda d:(radeau(d),d.L([(0,-26),(0,-240)],8),d.at(20,-120,chauss,2.1)),.9)
        d.L([(-40,1165),(W+40,1165)],6,mix(d.bg,WH,.8)); vagues(d,1160,1,mix(d.bg,(.45,.7,.85),.25),8)
        if t<F: d.ground(mix(d.bg,(.85,.65,.35),.3),True,1230)
        for i in range(6): d.w(E.X(0)+260+470*i,GY,plan) if E.X(0)+260+470*i<E.X(T(4))+600 else 0
        if t>=F-.2: vagues(d,1240,1,mix(d.bg,(.45,.7,.85),.55),16)
    def front(d):
        t=d.t
        if t<F and E.key(t)[1] in('walk','think','stand','cheer'): x,y=d.hand; d.R(x-10,y-44,84,64,(.86,.92,1),None,5)
        if t>=F: y=GY-44+10*sin(t*2); d.L([(CX-190,y-60),(CX-70,y-30),(CX,y-130),(CX+70,y-30),(CX+190,y-60),(CX+110,y+60),(CX-110,y+60)],None,None,True,(.86,.92,1)); vagues(d,GY+10,1,mix(d.bg,(.45,.7,.85),.7),16)
    E.gq=lambda d:dict(y=(GY-60+10*sin(d.t*2)) if d.t>=F else GY); E.back,E.front=back,front
def e5(E):
    T,F=E.T,E.fin; E.tint=hexc("EAE3F5"); vx,vy=165,120; top=F-.2
    E.build([(0,'stairs',vx,vy),(T(2),'stand',0),(T(2,.6),'sit',0),(T(6),'think',0),(T(7),'stairs',vx,vy),(T(8,1),'stairs',vx*1.6,vy*1.6),(T(10),'stairs',vx*2.4,vy*2.4),(T(11),'stairs',vx,vy),(top,'walk',210,0),(F+1.2,'stand',0),(F+2.4,'flat',0)])
    E.mood=[(T(3),0),(T(7),.7),(T(10),1),(F+2.4,0)]; E.eyes=[(T(2),'O'),(T(3),'-'),(T(6),'o'),(T(10),'^'),(F+1.2,'O'),(F+2.4,'x')]; E.fx+=[(T(7)+.1,'pop'),(T(8)+.1,'pop'),(T(9)+.1,'pop'),(T(10),'ding'),(F+1.3,'ding'),(F+2.45,'boum')]
    x0=E.X(0); sl=vy/vx; xt=E.X(top)+30; 
    def back(d):
        t=d.t; d.strip(.1,760,1500,mont,.3,1.2,True,alt=.08); 
        for i in range(14): d.at((i*397-d.cam*.3)%1400-150,d.wy(500-i*330)*1.0,cloud,.8+.5*rnd(i))
        y=lambda X:d.wy(GY-(X-x0)*sl); w=110; pts=[]; i0=int((d.cam-900-x0)//w)
        for i in range(i0,i0+20):
            a=x0+i*w; 
            if a>=xt: break
            b=min(a+w,xt); yy=d.wy(GY-(i*w+w*.5)*sl); pts+=[(d.wx(a),yy),(d.wx(b),yy)]
        ytop=d.wy(GY-(xt-x0)*sl)
        if pts and pts[-1][0]<W+100: pts+=[(d.wx(xt),ytop),(W+60,ytop)]
        if not pts: pts=[(-60,ytop),(W+60,ytop)]
        d.L(pts+[(pts[-1][0],H+60),(pts[0][0],H+60)],0,0,True,d.t2); d.L(pts,9)
        if t>top-2: X=E.X(F+1.2)+230; d.at(d.wx(X),ytop,panneau,1.05,1,0,"Ascenseur",56); d.at(d.wx(X)-8,ytop+4,chauss,1.1,1,3.14)
        if t<T(7): d.at(CX+300,GY-560,panneau,.0001) 
    E.back=back
    def front(d):
        bub(d,CX+190,800,"10 000 ?!",T(2)+.1,T(3),60)
    E.front=front
def e6(E):
    T,F=E.T,E.fin; E.tint=hexc("E6F0DC"); fe=F+.7
    E.build([(0,'lean',150),(T(2),'run',330),(T(3),'lean',-330),(T(4),'lean',140),(T(5),'lean',0),(T(6),'flat',0),(T(6)+.7,'crawl',110),(T(8),'crawl',110),(T(9),'sit',0),(T(10),'crawl',120),(F-.1,'lean',150),(fe,'flat',0),(fe+1.8,'cheer',0)])
    E.mood=[(T(3),.1),(T(9),.9),(fe,0),(fe+1.8,1)]; E.eyes=[(0,'-'),(T(3),'x'),(T(5),'g'),(T(6),'-'),(T(9),'^'),(T(10),'g'),(fe,'x'),(fe+1.8,'^')]; E.fx+=[(.1,'vent'),(T(3),'vent'),(T(5),'vent'),(T(6),'boum'),(T(7),'vent'),(fe,'boum')]
    X6=E.X(T(6))
    def fly(d,t0,fn,y,k=1,v=900,sp=3):
        q=d.t-t0
        if 0<q<3: d.at(W+250-v*q,y+60*sin(q*4),fn,k,1,-q*sp)
    def back(d):
        t=d.t; w=1-ez((t-fe+.3)/.4); hills(d); d.strip(.5,420,GY,lambda d,i:arbre(d),.5,.75); d.ground()
        d.strip(1,120,GY,lambda d,i:(d.c.rotate(-.55*w),herbe(d)),.6); 
        for i in range(int(16*w)): x=(rnd(i,1)*1700-t*1500*(.7+.6*rnd(i,2)))%1700-300; y=420+rnd(i,3)*880; d.S([(x,y),(x+90,y-8),(x+180,y+6),(x+260,y)],4,d.far)
        fly(d,T(1)+.7,vache,720,1,700,2); fly(d,T(3)+.1,lambda d:(chaise(d),d.at(20,-70,chauss,.8)),680,1.2,620,2.2); fly(d,T(4),panneau,560); fly(d,T(5),maison,650,1,560,1.2); fly(d,T(7),velo,600,1.3,800,3); fly(d,T(8)-.2,parapluie,620,.9,900,4)
        if t>T(6): 
            for i in(1,2,3): 
                X=X6+i*(E.X(T(9))-X6)/3+40
                if t>T(7)-.3+.3*i-.3: d.w(X,GY+150,panneau,.75,1,0,f"{i} m",56,120,110)
        if T(9)<t<T(10): d.at(800,640,lune)
    E.back=back
def planche_(d): d.L([(-52,0),(52,0),(52,24),(-52,24)],None,None,True,WH)
def e7(E):
    T,F=E.T,E.fin; E.tint=hexc("E9EAEC")
    E.build([(0,'walk',170),(1.2,'stand',0),(T(3),'think',0),(T(4),'sit',0),(T(5),'stand',0),(T(5,.35),'tip',60),(T(6),'up',0),(T(7),'stand',0),(T(8),'walk',78),(T(9),'walk',84),(F+.3,'stand',0,0,-1),(F+1.7,'wave',0,0,-1)])
    E.mood=[(T(4),.1),(T(5),0),(T(6),.9)]; E.eyes=[(T(4),'-'),(T(5,.35),'x'),(T(6),'O'),(T(8),'o'),(F+.3,'O'),(F+1.7,'^')]; E.fx+=[(T(6),'pop'),(F+.4,'ding')]
    Xb=E.X(T(5))+45; E.zoom=lambda t:1-.52*ez((t-F-.2)/1.1); 
    n=int((E.X(F+.5)-Xb)/112)+3; E.fx+=[(T(8)+1.35*i,'pop') for i in range(6)]
    def back(d):
        t=d.t; fg=1-ez((t-F-.3)/1); hills(d,GY+100); d.ground(None,True,GY,None,Xb); x=d.wx(Xb); d.L([(x,GY),(x-26,GY+140),(x+10,GY+260),(x-30,GY+420),(x-12,H+80+d.m)],9)
        for i in range(n):
            a=Xb+60+i*112; tv=T(6)-.15 if i==0 else (T(8)-.4 if i==1 else None); g=E.X(t)+190
            if (tv and t>tv) or (tv is None and g>a and t>T(8)): d.w(a,GY,planche_)
        if t>T(6): d.L([(x,GY+30),(min(d.wx(E.X(t)+190),d.wx(Xb+n*112)),GY+30)],5)
        for i in range(8): 
            X=Xb-90-125*i
            if t>F-1: d.w(X,GY,lambda d,i=i:body(d,0,0,pose('stand' if i%3 else 'think',i),acc=(('chapeau',),('cheveux',),('casquette',),('bonnet',),('lunettes',))[i%5],sock=.7 if i==2 else None,eyes='-' if i%2 else 'o'),.93)
        for s,a,b in(("Lundi",T(2),T(3)),("Mardi",T(3),T(4)),("Printemps",T(4),T(5))): bub(d,CX+20,820,s,a,b,64)
        if fg>0:
            for i in range(9): 
                d.c.set_source_rgba(1,1,1,0.5*fg); d.c.save(); d.c.translate((i*233-t*40*(1+i%3)-d.cam*.8)%1900-350+(260 if i<5 else 0),950+(i*131)%560); d.c.scale(3.4,1); d.c.arc(0,0,100,0,7); d.c.restore(); d.c.fill()
    E.back=back
def e8(E):
    T,F=E.T,E.fin; E.tint=hexc("DDEBF5"); G=[(0,'slide',420)]; L=[]; t=.9
    while t<T(2)-.1: L.append(t); G+=[(t,'fall',150),(t+.16,'lie' if len(L)%2 else 'flat',60),(t+.5,'slide',420*(1 if len(L)%2 else 1))]; t+=.95
    a=T(2)+.3
    for q in(a+.6,a+2.0,a+3.2): 
        if q<T(5)-.6: L.append(q); G+=[(q,'fall',-120),(q+.16,'lie',0),(q+.6,'slide',300)]
    L.sort(); sp=T(5)+.3; G+=[(T(5),'slide',480),(sp+.2,'spin',260),(T(5,.8),'slide',-430,0,-1),(T(6),'slide',300),(T(7),'spin',200),(F,'slide',150),(F+.5,'bow',0),(F+1.7,'fall',120),(F+1.85,'lie',0)]
    G.sort(key=lambda g:g[0]); E.build(G); E.fx+=[(x+.12,'boum') for x in L]+[(F+1.85,'boum'),(sp,'ding')]
    E.mood=[(1,0),(T(5),1),(F+1.8,0)]; E.eyes=[(0,'O')]+[(x,'x') for x in L[:1]]+[(T(3),'O'),(T(5),'^'),(F+1.7,'x')]; 
    def back(d):
        t=d.t; c=d.c
        for j in range(4): 
            y=1010-j*95; d.L([(-40,y),(W+40,y)],5,d.far); ink=d.ink; d.ink=d.far; d.strip(.55,105,y,lambda d,i,j=j:(d.O(0,-30-(12*abs(sin(t*8+i)) if t>T(5) and t<T(6) or t>F else 0),24,WH),(d.L([(20,-20),(44,-70)],6),d.at(44,-70,chauss,.6)) if i%14==9 and j==1 else 0),.2); d.ink=ink
        d.L([(-40,1010),(W+40,1010),(W+40,1140),(-40,1140)],0,0,True,WH); d.L([(-40,1010),(W+40,1010)],8); d.L([(-40,1140),(W+40,1140)],8); d.strip(1,300,1140,lambda d,i:d.L([(0,0),(0,-130)],6),0)
        d.R(330,470,420,170,WH); d.T("Chutes",540,525,54); n=47 if t<F+1.85 else 48; n=int(47*cl((t-.9)/(T(1,1)-.6))) if t<T(2) else n; d.T(str(n),540,618,96,mix(OR,(0,0,0),.1) if n==48 else None)
        c.set_source_rgb(*mix(d.bg,WH,.65)); c.rectangle(-40,1144,W+80,900); c.fill(); d.strip(1,240,1500,lambda d,i:d.S([(-90,0),(0,-16),(90,6)],5,d.far),.8); d.strip(1,310,1700,lambda d,i:d.S([(-70,10),(0,-12),(100,0)],5,d.far),.8)
        for u,v in((T(2),T(5)),(T(6),T(7,1))):
            if u-.1<t<v: 
                k=ez((t-u+.1)/.35); d.at(-160+400*k,1225,lambda d:(d.R(-90,0,180,20,d.t3),body(d,0,0,pose('stand',t*2),acc=('chapeau','lunettes'),eyes='-')),.95)
    E.back=back; E.gq=lambda d:dict(x=CX+(150*ez((d.t-T(2))/.4)*(1-ez((d.t-T(5))/.4)) +150*ez((d.t-T(6))/.4)*(1-ez((d.t-T(7,1))/.4))),rot=(d.t*0))
HAB=[('chapeau',),('cheveux','robe'),('casquette',),('bonnet',),('lunettes',),('barbe',),('cheveux',),('manteau','casquette')]
def per(d,x,y,nm='stand',i=0,ph=None,**q): P(d,x,y,nm,None if ph is None else ph,**{**dict(k=.92,acc=HAB[i%8]),**q})
def abribus(d): d.L([(-130,0),(-130,-420)],10); d.L([(130,0),(130,-420)],10); d.L([(-165,-420),(165,-420),(165,-455),(-165,-455)],None,None,True,d.t3); d.at(210,0,panneau,1,1,0,"BUS",58,None,330)
def flaque(d,i=0): d.S([(-70,0),(0,-10),(70,2),(0,12)],5,None,True,mix(d.bg,WH,.5))
def e9(E):
    T,F=E.T,E.fin; E.tint=hexc("F7E1D8"); E.build([(0,'walk',250),(T(2)-.6,'run',470),(T(3),'run',560),(T(6),'run',640),(T(7,.9),'tired',90),(T(8),'stand',0),(T(9),'think',0),(T(11),'hands',0),(F+1.6,'sad',0)],[(T(4)+.3,150),(T(5)+.2,110)])
    E.mood=[(T(2),.9),(T(7,.9),.3),(F+1.6,0)]; E.eyes=[(.7,'O'),(T(2),'g'),(T(7,.9),'-'),(T(8),'O'),(T(11),'o'),(F+.5,'O'),(F+1.6,'-')]; E.fx+=[(T(8),'ding'),(F+.3,'pop')]
    A,B,C_=E.X(T(4))-100,E.X(T(5))+100,E.X(T(6))+500; Xs=E.X(T(8))+250
    def off(t): return np.interp(t,[0,.5,T(2),T(4),T(6),T(7,.9),T(8)],[-700,-250,330,360,350,230,250])
    def back(d):
        t=d.t; d.cloud()
        for j in range(3): d.L([(d.wx(-900,.5),1230-80*j),(max(-900,d.wx(A)),1230-80*j)],5,d.far); d.strip(.5,95,1230-80*j,lambda d,i:d.O(0,-26,22,WH,d.far,5),.2,x1=A*1.0+200)
        d.strip(.5,600,980,lambda d,i:(d.L([(0,0),(0,-170)],8),d.L([(0,-170),(90,-140),(0,-110)],None,None,True,d.t3),d.at(0,-172,chauss,.8) if i==1 else 0),0,x1=A)
        d.strip(.7,230,GY,sapin,.4,1.4,x0=A+100,x1=B); d.strip(1,300,GY+10,sapin,.4,1.8,x0=A+200,x1=B-200)
        if d.wx(B)<W+500 and d.wx(C_)>-600: 
            c=d.c; c.save(); c.rectangle(d.wx(B),0,d.wx(C_)-d.wx(B),H); c.clip(); vagues(d,1130,.5,mix(d.bg,(.45,.7,.85),.5),14); c.restore(); d.strip(1,520,GY,lambda d,i:(d.L([(0,0),(0,-260)],8),d.S([(-150,-210),(0,-320),(150,-210)],None,None,True,WH)),.3,x0=B+200,x1=C_-200)
        d.strip(.8,290,GY,imm,.1,x0=C_); d.ground(); d.w(Xs+40,GY,abribus) 
        k=ez((t-F+.4)/.7); q=ez((t-F-.9)/1.0); 
        if t<F+.5: per(d,CX+off(t),GY-(150*max(0,1-((t-T(4))/.35-1)**2) if T(4)<t<T(4)+.7 else 0),'run' if t<T(8) else 'stand',2,face=1,eyes='o')
        if t>F-.4: d.at(CX+1200-960*k-1500*q,GY+40,bus,1.15,-1)
    E.back=back
def e10(E):
    T,F=E.T,E.fin; E.tint=hexc("DDE4F2"); E.build([(0,'hold',190),(T(3),'holdst',0),(T(6),'hold',190),(T(7),'tired',150),(T(8),'stand',0),(T(9),'walk',190),(F,'walk',120)])
    E.mood=[(T(4),.4),(T(6),1),(T(7),0),(T(8,.7),1)]; E.eyes=[(T(3),'O'),(T(4),'-'),(T(6),'^'),(T(7),'-'),(T(8),'O'),(T(8,.7),'^')]; E.fx+=[(T(6),'pop'),(T(8,.4),'ding'),(F+.3,'pop'),(F+.8,'pop'),(F+1.4,'pop')]
    def back(d):
        cities(d,GY,.4,290,True); cities(d,GY,.8,390); d.ground(); d.strip(1,430,GY+110,flaque,.7); d.strip(1,900,GY,lampad,.1)
        if d.t>F: 
            k=(d.t-F); d.at(CX-330-500*(1-ez((k-1.2)/.6)),GY,girafe,1.05); 
            for i in range(9): 
                z=ez((k-.12*i)/.4); 
                if z>0: per(d,CX-370+92*i+(-600 if i<4 else 600)*(1-z),GY,'walk',i,d.t*7+i,eyes='^')
            d.at(CX+440+500*(1-ez((k-.8)/.5)),GY,chien,.9); d.at(CX+440+500*(1-ez((k-.8)/.5))-34,GY-2,chauss,.55)
    def front(d):
        t=d.t; o=lambda a,b,v,w:v+(w-v)*ez((t-a)/(b-a))
        if t<T(7): 
            x=o(T(2)-.3,T(3),1300,860) if t<T(6) else o(T(6),T(6)+.7,860,680); wet=t<T(6)+.4
            if t<T(7): per(d,x,GY,'tired' if t<T(3) or t>=T(6) else 'shake',1,face=-1 if t<T(6) else 1,eyes='x' if wet else '^')
            hx,hy=d.hand if False else (CX+32,GY-440); K_=1+.3*ez((t-T(6))/.5); d.at(CX+42+60*ez((t-T(6))/.5),GY-330,parapluie,1.05,1,0,K_)
        elif t<F+.0:
            x=o(T(8)-.4,T(8,.6),1400,700); 
            if t>T(8)-.4: per(d,x,GY,'holdst' if t<T(9) else 'hold',1,face=-1 if t<T(9) else 1,eyes='^'); d.at(x-(50 if t<T(9) else 30)-90*ez((t-T(8,.6))/.3),GY-330,parapluie,1.05,1,0,1.3)
        else: d.at(CX,GY-330,parapluie,1.1,1,0,1.5+1.3*ez((t-F)/1.6))
        pluie(d)
    E.back,E.front=back,front
def e11(E):
    T,F=E.T,E.fin; E.tint=hexc("EDE0EA"); E.build([(0,'walk',210),(T(2),'walk',180),(T(4),'tired',110),(T(6),'crawl',70),(T(7),'crawl',40),(T(9),'cheer',0),(T(10),'walk',200),(T(11),'run',480),(F,'stand',0),(F+1.4,'think',0)],[(T(11)+.2,190),(T(11,1)+.1,160)])
    E.mood=[(T(4),.3),(T(6),0),(T(9),1),(F+.8,.5)]; E.eyes=[(.6,'g'),(T(4),'-'),(T(6),'x'),(T(7),'-'),(T(9),'^'),(F+.4,'o'),(F+1.4,'g')]; bt=[.9,T(3),T(4),T(5)]; E.fx+=[(q+.3,'pop') for q in bt]+[(T(9)+.2,'boum'),(F+.5,'pop')]; X9=E.X(T(9))
    def sac(d,r): d.S([(-r*.5,-r*2),(-r*.7,-r*1.6),(-r*1.1,-r*.5),(-r*.7,0),(r*.7,0),(r*1.1,-r*.5),(r*.7,-r*1.6),(r*.5,-r*2)],None,None,True,d.t3); d.L([(-r*.6,-r*1.72),(r*.6,-r*1.72)],8); d.T("GRRR",0,-r*.6,r*.6)
    def back(d):
        t=d.t; d.cloud(); hills(d,GY,.2); d.strip(.6,480,GY,arbre,.5,.8); d.ground()
        for a,i,s in((bt[0],0,"Pousse-toi !"),(bt[1],0,None),(bt[2],2,None)): 
            if i==0 and s is None: per(d,CX+330,GY,'wave',0,eyes='g') if a<=t<bt[2]-.1 else 0
            elif s: per(d,CX+320-300*(t-a),GY,'run',0,face=-1,eyes='g') if a-1.2<=t<a+3 and t<T(3)-.1 else 0
            else: per(d,CX+330,GY,'hands',2,eyes='g') if a<=t<T(5)-.1 else 0
        if T(5)-.25<=t<T(6): d.at(CX+300+500*(1-ez((t-T(5)+.25)/.35)),GY,pigeon,1.9,-1)
        for a,g in zip(bt,(1.1,1.2,1.2,2.5)):      # le caillou saute dans le sac
            k=(t-a+.25)/.6
            if 0<k<1: d.at(CX+190-270*k,GY-10-230*k-560*k*(1-k),caillou,g,1,k*5)
        if T(7)<=t<T(9): per(d,CX+330,GY,'cheer',0,eyes='^')
        if T(8)<=t<T(9): d.at(CX+190,GY-16*abs(sin(t*9)),pigeon,1.4,-1)
        n=sum(t>q+.3 for q in bt); r=0 if n==0 else 48+n*20+70*ez((t-T(5,1))/.8)
        if r and t<T(9)+.15: 
            if t<T(6): d.at(CX-62-r*.35,GY-190-(t>T(4))*-20,sac,1,1,-.12,r)
        if t>=T(9)+.15: 
            k=ez((t-T(9)-.15)/.3); d.w(X9-190,GY,sac,1,1,-1.2*k,110+20*(1-k)); [d.w(X9-330+44*i-(20*(i%3)),GY,caillou,.9+.5*rnd(i)) for i in range(8)]; soc(d,X9-130,GY+50,.9,1.3)
        if t>F+.3: d.at(CX+280,GY,pigeon,1.6,-1); bub(d,CX+330,GY-150,"Crrrou.",F+.5,F+1.6,50)
        if t>F+1.3: d.at(CX+130,GY,caillou,1.2)
    def front(d):
        t=d.t
        if T(6)<=t<T(9)+.15: d.at(CX-20,GY-168,sac,1,1,0,150)
        bub(d,CX+300,800,"Pousse-toi !",bt[0]-.2,bt[0]+1.4,54)
    E.back,E.front=back,front
def e12(E):
    T,F=E.T,E.fin; E.tint=hexc("DCEBDD"); a2,a3=T(2),T(3); E.build([(0,'walk',200),(a2,'shout',0),(T(3),'shout',0),(T(4),'hands',0),(T(5),'stand',0),(T(6),'wave',0),(T(7),'cheer',0),(T(8),'walk',170),(F,'walk',230),(F+2.2,'stand',0,0,-1)])
    E.mood=[(T(4),.2),(T(7),1)]; E.eyes=[(T(1,.4),'g'),(T(5),'o'),(T(7),'^'),(T(8),'o'),(F+2.2,'O')]; E.fx+=[(a2+.2,'pop'),(T(2,.55),'pop'),(T(3)+.2,'pop'),(T(3,.55),'pop'),(T(7),'ding'),(F+1.2,'pop')]; X0=E.X(T(6))
    def back(d):
        t=d.t; d.cloud(430); astres(d,T(4),T(5),3,560); 
        def grand(d):
            d.L([(-620,0),(-330,-380),(-250,-340),(-40,-720),(60,-640),(300,-300),(380,-340),(640,0)],None,None,True,d.t2); c=T(2)<t<T(5) or t>F; e=-400
            for x in(-70,70): d.O(x,e,24,WH); d.O(x-6,e+3,8,INK); d.L([(x-34,e-44+(24 if x>0 else 0)*0+(20 if (x<0) else -4)*0+( -10 if x<0 else 14)*(1 if c else 0)),(x+34,e-44+(14 if x<0 else -10)*(1 if c else 0))],8)
            d.S([(-46,-300),(0,-290 if not c else -318),(46,-300)],8); d.at(-22,-705,chauss,1.25,1,.1)
        d.at(CX+190-(d.cam-X0)*.22,GY,grand); d.strip(.7,330,GY,sapin,.5,.9); d.ground()
        if t>T(7)-.1: 
            for i in range(9): d.w(X0-420+i*150+40*rnd(i),GY+30*(i%2),lambda d:d.c.scale(1,1) or fleur(d),max(.05,1.3*ez((t-T(7)-.08*i)/.35)))
        if T(5)-.2<t<T(8): per(d,CX-330+(-400)*(1-ez((t-T(5)+.2)/.5)),GY,'point',1,eyes='o')
    def front(d):
        t=d.t; m=lambda i:T(i,.55)
        bub(d,CX-60,820,"Idiote !",T(2,.2),m(2)+.5,64,-1); bub(d,CX+230,640,"Idiote !",m(2)+.2,T(3),72)
        bub(d,CX-60,820,"Tais-toi !",T(3,.2),m(3)+.5,64,-1); bub(d,CX+230,640,"Tais-toi !",m(3)+.2,T(4),72)
        bub(d,CX-190,800,"Essaie bonjour.",T(5,.4),T(6),52); bub(d,CX,820,"Bonjour ?",T(6),T(7)+.2,64,-1); bub(d,CX+220,640,"Bonjour !",T(7),T(8),76); bub(d,CX+100,640,"…idiote.",F+1.1,F+2.6,52)
    E.back,E.front=back,front
def papillon(d): s=abs(sin(d.t*13)); d.S([(0,0),(-46*s-4,-44),(-56*s-4,0),(0,6)],6,None,True,WH); d.S([(0,0),(46*s+4,-44),(56*s+4,0),(0,6)],6,None,True,WH); d.L([(0,-22),(0,22)],7)
def cactus(d,i=0): d.S([(-26,0),(-26,-190),(0,-220),(26,-190),(26,0)],None,None,False,WH); d.S([(26,-80),(76,-90),(80,-150)],18); d.S([(-26,-110),(-70,-116),(-74,-160)],18)
def e13(E):
    T,F=E.T,E.fin; E.tint=hexc("FAF0C8"); r=F+.6; E.build([(0,'walk',190),(T(3),'walk',210),(T(4),'walk',230),(T(5),'run',300),(T(7),'walk',210),(T(8),'stand',0),(T(9),'hands',0),(F,'stand',0,0,-1),(r,'walk',-230,0,-1),(F+2.6,'stand',0,0,1)])
    E.mood=[(T(4),.4),(T(7,.5),0),(F,.9)]; E.eyes=[(T(4),'o'),(T(7,.4),'O'),(T(8),'-'),(F,'o'),(F+2.6,'O')]; E.fx+=[(T(7,.7),'ding'),(F+2.6,'boum')]; Xc=E.X(T(4))
    def back(d):
        t=d.t; d.at(840,600,soleil); d.strip(.6,300,GY,imm,.2,.9,x1=Xc-200); d.strip(.6,380,GY,cactus,.6,1.2,x0=Xc+500); d.ground()
        # la foule glisse vers l'arrière quand Gus la remonte
        o=float(np.interp(t,[0,T(3),T(4),T(5),T(6),T(7),T(8)],[-900,-560,-300,-420,-760,-1080,-1100])); mv=t<T(8); dr=-1 if t>r else 1
        nm='walk' if mv or r+.3<t<F+2.6 else 'stand'
        for i in range(14):
            x=CX+o+118*i+(-20 if i%2 else 0); 
            if t>=T(8): x=CX-170-100*i if t<r else CX-170-100*i+(700)*ez((t-r)/1.2)*1 if i>=0 else 0
            if t>=r: x=CX+150+105*i-(0) - 0; x=x if t>r+1 else x+900*(1-ez((t-r)/1))
            if abs(x-CX)<95: continue
            if i==13 and t<T(8): continue
            per(d,x,GY-18*(i%2),nm,i,t*7+i*1.3,face=dr); 
            if i%6==2: x2,y2=d.hand; d.L([(x2,GY-10),(x2,y2-120)],9); d.at(x2,y2-120,chauss,.7) if i==8 else 0
        if T(6)-.3<t<T(8): per(d,CX+300+300*(1-ez((t-T(6)+.3)/.6)),GY,'walk',1,face=1)
        if T(7)-.2<t<F: d.at(CX+300+60*sin(t*2)+700*ez((t-T(9,.3))/2),1000+50*sin(t*5),papillon,1.3)
    E.back=back
def etal(d,i=0,so=False): d.R(-130,-110,260,110,WH); [d.O(-90+45*j,-126,20,d.t3) for j in range(5)]; d.L([(-120,-110),(-120,-330)],8); d.L([(120,-110),(120,-330)],8); d.L([(-155,-320),(-120,-390),(120,-390),(155,-320)],None,None,True,d.t2); so and (d.at(66,-112,chauss,.95),d.at(20,-40,lambda d:(d.R(-44,-30,88,50,WH,None,5),d.T("1 €",0,12,44))))
def sacm(d): d.R(-34,-8,68,56,d.t3); d.S([(-22,-8),(0,-46),(22,-8)],6)
def e14(E):
    T,F=E.T,E.fin; E.tint=hexc("F9E2E6"); s1=T(3)+.15; s2=T(3)+1.0; p=T(4)+.35; E.build([(0,'walk',190),(T(1,.5),'up',60),(T(2),'run',540),(p,'flat',90),(T(5),'cheer',0),(T(6),'stand',0,0,-1),(T(6)+1.6,'think',0,0,-1),(T(7),'stand',0),(T(8),'stand',0)],[(s1,230,.75),(s2,230,.75),(p-.3,110,.4)])
    E.mood=[(T(5),1),(T(6),.2),(T(7),0)]; E.eyes=[(T(1,.4),'O'),(T(2),'g'),(T(5),'^'),(T(6),'O'),(T(7),'-'),(F+1.5,'o')]; E.fx+=[(p,'boum'),(T(5),'ding'),(T(7),'pop')]; Xb=E.X(T(7))+560; a1,a2=E.X(s1+.37),E.X(s2+.37)
    E.zoom=lambda t:1-.25*ez((t-T(6))/.6)
    def back(d):
        t=d.t; cities(d,GY,.4,300,True); d.strip(.8,420,GY,lambda d,i:maison(d),.2,1.5); d.ground(); d.w(E.X(T(2))-260,GY,etal,1,1,0,1,False); d.w(a1,GY,etal,.62,1,0,1,True); d.w(a2,GY,etal,.62); d.w(Xb-120,GY,abribus)
        o=np.interp(t,[0,T(1,.35),T(2),T(3),T(4),p,T(6),T(7)],[-650,-120,380,400,300,150,150,170]); 
        nm='run' if t<p else ('flat' if t<T(6) else ('lie' if t<T(6)+.8 else 'point')); y=GY-(200*max(0,1-((t-s1+.55)/.38-1)**2) if s1-.55<t<s1+.21 else 0)-(200*max(0,1-((t-s2+.55)/.38-1)**2) if s2-.55<t<s2+.21 else 0)
        per(d,CX+o,y,nm if t<T(7) else 'stand',2,eyes='x' if p<t<T(7) else ('-' if t>T(7) else 'o')); h=d.hand; d.at(h[0],h[1]+30,sacm) if t<T(7) else 0
        if t<T(1,.5): per(d,CX+300-190*t*.4,GY,'walk',1)
        if t>T(6)-.1: x=CX-160-700*(1-ez((t-T(6)+.1)/.9)); per(d,x,GY,'run' if x<CX-170 else ('hands' if t<T(7) else 'stand'),1,eyes='o' if t<T(7) else '-'); 
        if t>T(7): d.at(d.hand[0],d.hand[1]+30,sacm)
        d.at(d.wx(Xb)+60+2200*ez((t-T(7)+.2)/2.0),GY+36,bus,1.05)
    def front(d): bub(d,CX-150,800,"Mon bus !",T(6)+.4,T(7),60)
    E.back,E.front=back,front
def barque(d): d.S([(-190,-70),(-120,20),(120,20),(190,-70)],None,None,False,WH); d.L([(-195,-70),(195,-70)],9)
def e15(E):
    T,F=E.T,E.fin; E.tint=hexc("D3DEEC"); E.build([(0,'row',170),(T(2),'row',120),(T(5),'row',30),(T(6),'row',0),(T(8),'row',0),(T(9),'row',200),(F,'wave',150)]); E.mood=[(T(3),.4),(T(5),0),(T(8,.7),1)]; E.eyes=[(T(2,.6),'^'),(T(3),'o'),(T(4),'^'),(T(5),'O'),(T(6),'-'),(T(8),'O'),(T(9),'^')]
    E.fx+=[(T(8,.5),'pop'),(F,'ding'),(T(5),'plouf')]; Ys=GY-20
    def gros(d,i=0,m=0): d.L([(-420,-150),(430,-150),(350,0),(-350,0)],None,None,True,WH); d.R(-120,-300,240,150,d.t2); [d.O(-70+70*j,-230,20,WH) for j in range(3)]; d.R(40,-400,60,100,d.t3); d.L([(-300,-150),(-300,-380)],8); m and d.at(-285,-330,chauss,1.4)
    def back(d):
        t=d.t; nuit(d,.55); [d.O(rnd(i,7)*1080,430+rnd(i,8)*430,4+3*abs(sin(t*2+i)),WH,0) for i in range(24)]; d.at(850,620,lune); d.at(990-20*sin(t*.1),1160,phare,.62,1,0,1 if t>T(8) else 0); vagues(d,1140,.4,mix(d.bg,(.3,.45,.7),.4),16)
        for j,(a,b,m) in enumerate(((T(2)-.3,T(3)-.1,0),(T(3)-.2,T(5)-.1,0),(T(5)-.1,F,1))):
            if a<t<b: x=1650-1500*(t-a)/(b-a)*1.45 if j<2 else 1650-900*ez((t-a)/1.4); d.at(x,1215+8*sin(t*2),gros,.8,1,0,1,m); d.at(x+190,1215-120,lambda d:P(d,0,0,'wave' if t<T(8) else 'point',k=.62,acc=('casquette','barbe'),face=-1))
        vagues(d,1210,.7,mix(d.bg,(.3,.45,.7),.55),16)
        if t>=F: d.at(CX,GY+20+8*sin(t*2),gros,1.25); [per(d,CX+130*(i-3.4)+ (60 if i>2 else 0),GY-168+8*sin(t*2),'wave' if i%2 else 'stand',i,t*9+i,k=.8,eyes='-' if i%3 else '^') for i in range(7)]
    def front(d):
        t=d.t; k=ez((t-T(5))/.5)*(1-ez((t-T(9))/.8)); dy=60*k+10*sin(t*2)
        if t<F:
            d.at(CX,Ys+dy,barque); a=.5*sin(t*4)*(t<T(6) or t>T(9)); d.L([(CX+40,Ys-120+dy),(CX+150+60*a,Ys+80+dy)],9)
        if T(8,.3)<t<F: q=ez((t-T(8,.3))/.5); d.S([(CX+60,GY-170+dy),(CX+60+130*q,GY-110),(CX+60+290*q,1100)],8)
        vagues(d,GY+20,1,mix(d.bg,(.3,.45,.7),.7),20)
        for a,b in((T(2,.5),T(3)),(T(3,.4),T(4)),(T(5,.6),T(6))): bub(d,790,940,"Ça va ?",a,b,58)
        bub(d,CX-80,830,"Ça va.",T(2,.78),T(3)+.1,58,-1); bub(d,CX-80,830,"Très bien !",T(4),T(5),58,-1); bub(d,CX-80,850,"Non.",T(6),T(7),64,-1); bub(d,CX-80,850,"Pas trop.",T(7),T(8),58,-1)
    E.gq=lambda d:dict(y=GY-60+60*ez((d.t-T(5))/.5)*(1-ez((d.t-T(9))/.8))+10*sin(d.t*2) if d.t<F else GY-168+8*sin(d.t*2),**(dict(k=.85) if d.t>=F else {})); E.nogus=lambda t:False; E.back,E.front=back,front
def boutique(d,txt,fn,k=1): d.R(-190,-520,380,520,WH); d.L([(-215,-400),(215,-400),(190,-340),(-190,-340)],None,None,True,d.t3); d.T(txt,0,-440,58); d.R(-140,-310,190,200,d.t2); d.at(-45,-120,fn,k); d.R(80,-250,80,250,d.t2)
def montre(d): d.L([(0,0),(0,-150)],26,d.t3); d.O(0,-75,48,WH); d.L([(0,-75),(0,-105)],6); d.L([(0,-75),(20,-65)],6)
def livre(d): d.R(-60,-130,110,130,d.t3); d.L([(-40,-130),(-40,0)],6); d.L([(-20,-90),(30,-90)],6)
def e16(E):
    T,F=E.T,E.fin; E.tint=hexc("E8F0F7"); E.build([(0,'walk',330),(T(2),'think',0),(T(3),'walk',420),(T(4),'think',0),(T(5),'walk',420),(T(6),'think',0),(T(7),'hands',0),(T(7,1),'walk',420),(T(8,.4),'sad',0),(T(8,.4)+.01,'tired',90),(T(9),'stand',0),(T(10),'push',0),(T(11),'stand',0),(T(12),'cheer',0),(F+.6,'stand',0)])
    E.mood=[(T(8),.1),(T(9),.9)]; E.eyes=[(T(2),'O'),(T(3),'x'),(T(4),'O'),(T(5),'-'),(T(6),'O'),(T(7),'g'),(T(8),'-'),(T(9),'^'),(F+.6,'o')]; E.fx+=[(T(9),'ding'),(F+.6,'pop'),(T(10),'pop'),(T(10)+.4,'pop')]; S=[E.X(T(i,.5))+140 for i in(2,4,6)]; Xa=E.X(T(9))
    def back(d):
        t=d.t; hills(d); d.strip(.6,360,GY,sapin,.4,1.1); 
        for X,n,f,k in zip(S,("MONTRES","LIVRES","ANIMAUX"),(montre,livre,canard),(1.1,1.2,1.2)): d.w(X,GY,boutique,1,1,0,n,f,k)
        d.w(Xa+420,GY,maison,1.8); d.ground(mix(d.bg,WH,.7),False)
        if t>T(8): 
            k=ez((t-T(9,.5))/1.6); b=T(11)<t; X=Xa+185
            if t>T(9,.5): d.w(X,GY,bneige,max(.05,k)); 
            if t>T(10): d.w(X+4,GY-207,chauss,.75,1,-1.5)
            per(d,d.wx(Xa+390),GY,'push' if T(10)<=t<T(11) else ('cheer' if t>T(12) else 'wave'),3 if not b else 5,face=-1,eyes='^')
        if t>F+.4: d.at(170-300*(1-ez((t-F-.4)/.6)),GY+90,canard,1.8)
    E.gq=lambda d:dict(age=29 if d.t>T(11) else E.age); E.back=back; E.front=lambda d:neige(d)
JR=["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi"]
def e17(E):
    T,F=E.T,E.fin; E.tint=hexc("F1E9DA"); f=T(6,.55); E.build([(0,'walk',150),(1.6,'push',90),(T(3),'push',150),(T(4),'push',230),(T(5),'push',230),(T(6),'walk',330),(T(6,.3),'up',0),(f,'flat',0),(T(8),'up',0),(T(9),'hands',0),(F+.4,'stand',0)])
    E.mood=[(T(3),.9),(T(6),.4),(f,0)]; E.eyes=[(T(3),'^'),(T(5),'g'),(T(6,.3),'O'),(f,'x'),(T(8),'-'),(T(9),'O'),(F+.4,'-')]; E.fx+=[(T(3,.6),'pop'),(T(4,.6),'pop'),(T(5,.6),'pop'),(f+.1,'boum'),(f+.4,'boum'),(f+.7,'boum'),(F+.9,'pop')]
    ps=[E.X(T(3,.6))+170,E.X(T(4,.6))+190,E.X(T(5,.6))+210,E.X(f)+190]
    def back(d):
        t=d.t; d.L([(-40,700),(W+40,700)],6,d.far); d.strip(1,240,700,lambda d,i:d.L([(0,0),(0,GY-700)],4,d.t2),0); d.ground(None,False); d.strip(1,300,GY+130,lambda d,i:d.L([(-80,0),(80,0)],6),.3)
        for X,j in zip([ps[0]-430]+ps,("Lundi","Demain","Demain","Demain","Demain")): d.w(X,GY,porte,1.12,1,0,j)
        d.strip(1,430,900,lambda d,i:(d.R(-60,-70,120,90,WH),d.T(JR[i%5][:3],0,-6,44)),0) if False else 0
        for q,(ti,n) in enumerate(((T(3),1),(T(4),2),(T(5),3))):    # cartons poussés
            te=T(3+q,.75); a=max(1.4 if q==0 else T(3+q-1,.95),0)
            if a<t<te: [d.at(CX+118+0*k,GY-88*k,carton,.95) for k in range(n)]; (q==2) and d.at(CX+118,GY-88*3-4,chauss,.8)
    def front(d):
        t=d.t
        if t>f-.12:
            for i in range(16):
                a=f-.12+.05*i; k=cl((t-a)/.3); tx=CX-220+110*(i%5)+20*(i//5); ty=GY-84*(i//5)
                if k>0: d.at(CX+190+(tx-CX-190)*k,-0+ (700+(ty-700)*k*k),carton,.98,1,(1-k)*2+.08*(rnd(i)-.5))
            if t>f+1: d.at(CX+230,GY-250,chauss,.9,1,.3)
        if t>F+.4: 
            k=ez((t-F-.4)/.4); x,y=CX-60,GY-250; d.L([(x,y),(x+6,y-150*k)],13); d.O(x+6,y-150*k,14,WH); 
            if t>F+.9: d.at(x+20,y-150,lambda d:(d.R(-110,-130,220,120,(1,.96,.6)),d.T("Lundi",0,-50,70)),1,1,-.06)
    E.gq=lambda d:dict(y=GY-165*ez((d.t-T(8))/.4)) if E.age else {}; E.back,E.front=back,front
def e18(E):
    T,F=E.T,E.fin; E.tint=hexc("E5F2D8"); E.build([(0,'walk',220),(1.0,'dig',0),(T(2),'point',0),(T(3),'stand',0),(T(5),'think',0),(T(7),'hands',0),(T(8),'shout',0),(T(9),'sit',0),(T(10),'up',0),(T(11),'cheer',0),(T(12),'stand',0),(T(13),'point',0),(F,'bow',0),(F+1.7,'stand',0),(F+2.1,'sit',0)],[(T(5),70,.35),(T(7),70,.35)])
    E.mood=[(T(7),.2),(T(9),.1),(T(10),1),(F+2.1,.2)]; E.eyes=[(T(3),'o'),(T(5),'-'),(T(8),'g'),(T(9),'-'),(T(10),'O'),(T(11),'^'),(F,'-'),(F+2.1,'x')]; E.fx+=[(T(10),'ding'),(T(11),'pop'),(F+2.1,'boum'),(1.4,'pop')]; Xg=E.X(1.6)+215
    def back(d):
        t=d.t; d.cloud(470); astres(d,T(3),T(9),6,560); hills(d,GY,.2); d.strip(1,520,GY,lambda d,i:(d.L([(-240,-90),(240,-90)],9),d.L([(-240,-45),(240,-45)],9),[d.L([(-200+100*j,-120),(-200+100*j,0)],9) for j in range(5)]),0); d.ground(mix(d.bg,(.5,.35,.2),.35))
        r=ez((t-T(3))/(T(10)-T(3))); R_=random.Random(4)
        def rac(x,y,a,l,n):
            if n==0 or l<8: return
            x2,y2=x+l*sin(a),y+l*cos(a); d.S([(x,y),((x+x2)/2+8*sin(y),(y+y2)/2),(x2,y2)],4+n*1.6,WH); rac(x2,y2,a-.5+R_.random()*.3,l*.75,n-1); rac(x2,y2,a+.4+R_.random()*.3,l*.75,n-1)
        gx=d.wx(Xg)
        if t>1.3: d.O(gx,GY+46,15,d.t3); 
        if r>0: rac(gx,GY+60,0,120*r,5)
        g=ez((t-T(10,.4))/.5); a=ez((t-T(11,.3))/.9)
        if t>1.3 and a<.5: d.at(gx+95,GY,panneau,.8,1,0,"Graine",50,190,100)
        if g>0 and a<=.02: d.at(gx,GY,lambda d:(d.L([(0,0),(0,-70)],9),d.S([(0,-66),(40,-110),(80,-96),(44,-60)],None,None,True,(.72,.9,.6)),d.S([(0,-50),(-40,-90),(-70,-70),(-34,-42)],None,None,True,(.72,.9,.6))),max(.05,g))
        if a>0.02: d.at(gx,GY,lambda d:(arbre(d,0,330),[d.O(x,y,16,WH) for x,y in((-60,-390),(10,-440),(60,-370))],d.at(20,-505,chauss,.62,1,.5)),1.35*a)
    def front(d):
        t=d.t
        if T(2)-.1<t<T(3)+.2 or T(13)<t<F: 
            x,y=d.hand; d.R(x-6,y-26,64,56,WH); d.L([(x+58,y),(x+104,y-30)],9); [d.O(x+110+30*((t*2+i/6)%1),y-20+170*((t*2+i/6)%1)**1.5,5,(.5,.7,.95),0) for i in range(6)]
        bub(d,CX-150,800,"Paresseuse !",T(8,.15),T(9),58); bub(d,CX-140,850,"Pardon.",F+.2,F+1.6,56)
        if t>F+1.6: k=cl((t-F-1.6)/.45); X=d.wx(Xg)-65; q=ez((t-F-2.1)/.4); d.O(X+(CX+10-X)*k-140*q,840+(d.head[1]-60-840)*k*k-70*sin(pi*q)+(GY-18-d.head[1]+60)*q*(q>0),18,WH)
        bub(d,CX-160,860,"Aïe.",F+2.3,99,56)
    E.back,E.front=back,front
def e19(E):
    T,F=E.T,E.fin; E.tint=hexc("D6EDEB"); G=[(0,'walk',300),(.9,'hammer',0),(T(3),'lie',0),(T(4),'sit',0),(T(6),'think',0),(T(9),'stand',0),(T(9,.5),'up',0),(T(10),'hands',0),(T(11),'stand',0),(F,'point',0),(F+.9,'cheer',0),(F+1.6,'walk',-230,0,-1)]
    E.build(G); E.mood=[(T(3),0),(T(9),.6),(F+.8,1)]; E.eyes=[(.9,'g'),(T(3),'-'),(T(4),'o'),(T(9),'O'),(T(10),'-'),(T(11),'o'),(F+.8,'^')]; E.fx+=[(1+.449*i,'boum') for i in range(int((T(3)-1.1)/.449))]+[(F+.35,'pop')]+[(T(4)+.62*i,'pop') for i in range(int((T(9)-T(4))/.62))]; X=E.X(1.5)+285
    def back(d):
        t=d.t; c=d.c; dk=mix(d.bg,(.2,.4,.42),.35); 
        P_=[(-60,-60),(-60,700)]+[(x,690+90*rnd(i,3)+(130 if i%3==0 else 0)) for i,x in enumerate(range(-40,1160,90))]+[(1140,-60)]; d.L(P_,None,None,True,dk)
        d.strip(1,260,610,lambda d,i:(d.L([(-50,-20),(-8,170+80*rnd(i,2)),(40,-20)],None,None,True,dk),i==1 and d.at(-6,170+80*rnd(i,2)+45,chauss,.8)),.4)
        d.strip(.3,420,GY,lambda d,i:rocher(d),.4,1.3,True); astres(d,T(3),T(4),3,900) if False else 0; d.ground(dk,False); g=ez((t-T(5))/(T(9)-T(5)))
        d.w(X,GY,rocher,2.1); gx=d.wx(X)+40; gy=GY-240
        if g>0: d.O(gx,gy+80*g,46*g+3,dk,None,None,20+80*g)
        if t>1: k=(t%.62)/.62; y=760+(gy-760)*k*k; d.S([(gx,y-18),(gx+11,y+4),(gx,y+14),(gx-11,y+4)],5,None,True,(.6,.8,1)); d.L([(gx-26,600),(gx,756),(gx+26,600)],None,None,True,dk)
    def front(d):
        t=d.t
        if .9<t<T(3): x,y=d.hand; d.L([(x-10,y+30),(x+20,y-64)],10); d.R(x-26,y-108,92,48,d.t3)
        if T(3)<t<T(4): zz(d,CX-100,GY-110)
        if F<t<F+.9: x,y=d.hand; d.T("toc",x+30,y-50,60)
    E.back,E.front=back,front
def e20(E):
    T,F=E.T,E.fin; E.tint=hexc("F7ECC9"); orr=(1,.87,.45); E.build([(0,'walk',220),(T(2),'cheer',0),(T(3),'push',150),(T(5),'push',130),(T(6),'hands',0),(T(7),'think',0),(F-.05,'cheer',0)]); E.mood=[(T(2),1),(T(4),.3),(T(6),0),(F,1)]; E.eyes=[(T(2),'^'),(T(4),'-'),(T(5),'o'),(T(6),'O'),(T(7),'-'),(F,'^')]; E.fx+=[(T(2),'ding'),(T(5),'pop'),(F,'ding')]
    def car(d,s=1): voiture(d,0,orr); s and (d.at(28,-160,chauss,.42))
    def back(d):
        t=d.t
        if t<F-.05:
            cities(d,GY,.45,290); d.ground(); d.strip(1,240,GY+130,lambda d,i:d.L([(-60,0),(60,0)],10),0); d.strip(1,840,GY,lampad,.2)
            if T(3)<=t: 
                for i in range(9): 
                    X=E.X(T(3))+560+i*300; x=d.wx(X); 
                    d.at(x,GY-14,lambda d,i=i:per(d,0,0,'stand' if i%2 else 'think',i,face=-1 if x>CX else 1,k=.85)); 
                    if t>T(6) and -50<x<W+50: d.at(x+20,GY-440-30*(i%2),lambda d:(d.S([(-120,0),(-130,-110),(-60,-170),(60,-170),(130,-110),(120,0),(0,20)],None,None,True,WH),d.at(0,-14,car,.42,1,0,0),d.O(6,-100,17,WH,None,6)),.95)
            x=CX+330 if t>=T(2) else CX+330+900*(1-ez((t-T(2)+.5)/.6)); d.at(x-(0),GY+30,car,1.05)
        else: vagues(d,1130,.3,mix(d.bg,(.45,.7,.85),.5),14); d.at(860,640,soleil); d.S([(60,GY),(250,GY-90),(540,GY-120),(850,GY-80),(1030,GY)],None,None,True,mix(d.bg,WH,.5)); d.S([(880,GY-60),(910,GY-260),(860,GY-430)],16); [d.S([(860,GY-430),(860+100*cos(a),GY-470+50*sin(a)),(860+150*cos(a),GY-400+60*sin(a))],9) for a in(0,1,2.2,3.3,5)]
    def front(d):
        if d.t>=F-.05: d.at(CX-20,GY-80,car,1.3); vagues(d,GY+20,.5,mix(d.bg,(.45,.7,.85),.7),16)
    E.gq=lambda d:dict(y=GY-170) if d.t>=F-.05 else {}; E.back,E.front=back,front
def e21(E):
    T,F=E.T,E.fin; E.tint=hexc("F6E3D3"); E.build([(0,'walk',250),(T(2),'run',520),(T(3),'run',460),(T(4),'carry',330),(T(5),'tired',150),(T(6),'stand',0),(T(7),'think',0),(T(8),'walk',200),(F,'walk',260),(F+1.6,'stand',0,0,-1)]); E.mood=[(T(5),0),(T(8),.9)]; E.eyes=[(T(1,.5),'O'),(T(2),'g'),(T(5),'x'),(T(6),'o'),(T(7),'O'),(T(8),'^'),(F+1.6,'O')]; E.fx+=[(T(3),'pop'),(T(4),'pop'),(T(7),'ding'),(F+1.6,'ding')]
    x1,x2=E.X(0)-1000,E.X(T(6)); E.zoom=lambda t:1-.35*ez((t-F-1)/.8)
    def gouttes(d,x,y,n=6): [d.O(x+4*sin(i*9),y+(GY-y)*((d.t*1.6+i/n)%1)**1.5,6,(.5,.7,.95),0) for i in range(n)]
    def back(d):
        t=d.t; hills(d); d.at(850,620,soleil); d.strip(.6,460,GY,maison,.4); d.ground(mix(d.bg,(.8,.5,.3),.25)); d.w(E.X(0)-190,GY,puits,1.25); d.w(E.X(0)-190,GY-190,chauss,.9); d.w(E.X(T(3))+500,GY,puits,1.25)
        if t>T(5): 
            i=0; X=x1
            while X<E.X(t)-230: 
                z=ez((t-F-.6-.03*((E.X(t)-X)/90))/.4) if X>x2-2600 else 0
                if z>.03: d.w(X,GY+(26 if i%2 else 0),fleur,1.25*z*(.8+.5*rnd(i)))
                X+=75; i+=1
        if T(6)-.3<t<T(8): per(d,CX+300+400*(1-ez((t-T(6)+.3)/.5)),GY,'point',3,k=.62,face=-1)
    def front(d):
        t=d.t; x,y=d.hand; leak=t<T(8)
        if T(4)<=t<T(5): 
            d.at(CX+4,GY-560,seau,1.2,1); d.at(CX+4,GY-660,seau,1.2,1); [gouttes(d,CX-20+40*j,GY-560,5) for j in(0,1)]
        else:
            k=1 if t<T(3) else 1.55; d.at(x,y+118*k,seau,k); leak and gouttes(d,x,y+118*k)
            if t>=T(8): d.L([(x-16,y+118*k-24),(x+16,y+118*k-4)],7); d.L([(x+16,y+118*k-24),(x-16,y+118*k-4)],7)
            if T(7)<=t<T(8): d.O(x,y+118*k-6,40,None,OR,8)
    E.back,E.front=back,front
def e22(E):
    T,F=E.T,E.fin; E.tint=hexc("F4E0D0"); E.build([(0,'run',430),(T(2),'run',380),(T(3),'walk',330),(T(4),'run',520),(T(5),'cheer',0),(T(7),'think',0),(T(8),'run',430),(T(9),'walk',90),(T(10),'stand',0),(F,'chair',0)],[(.9,200),(1.8,200),(T(4,.3),200),(T(8,.4),220)]); E.mood=[(T(5),1),(T(7),.4),(T(9),.2),(T(10),.9)]; E.eyes=[(T(2),'o'),(T(3),'-'),(T(4),'g'),(T(5),'^'),(T(7),'o'),(T(8),'g'),(T(9),'-'),(T(10),'^')]; E.fx+=[(T(5),'ding'),(T(9),'pop')]
    sp=lambda t:(np.interp(t,[0,T(9),F,99],[0,T(9),T(9)+1.0,T(9)+1.3]))
    def back(d):
        t=d.t; a=sp(t); ink=d.ink; d.ink=d.far
        d.strip(.35,430,760,lambda d,i:(d.c.rotate(a*(1 if i%2 else -1)*.9+i),engr(d,190,14,d.t2)),0); d.ink=ink
        d.strip(.7,520,1060,lambda d,i:(d.at(0,0,lambda d:engr(d,170,12),1,1,-a*1.3+i),i==1 and d.at(210,-60,chauss,.8,1,.7)),0); d.L([(-40,GY),(W+40,GY)],10); d.L([(-40,GY),(W+40,GY),(W+40,H+40),(-40,H+40)],0,0,True,d.t2); d.L([(-40,GY),(W+40,GY)],10)
        d.strip(1,330,GY+165,lambda d,i:(d.c.rotate(a*2+i),engr(d,120,11,d.t3)),0)
        if T(10)<=t: 
            per(d,CX+190+500*(1-ez((t-T(10))/.5)),GY,'stand',1,face=-1,eyes='^') if t<F else 0
        if t>=F-.02:
            c0=(CX-40,900); g=-.95+1.05*ez((t-F-.3)/3); d.O(*c0,350,WH); [d.L([(c0[0]+300*sin(i*pi/6),c0[1]-300*cos(i*pi/6)),(c0[0]+335*sin(i*pi/6),c0[1]-335*cos(i*pi/6))],9) for i in range(12)]; d.L([c0,(c0[0]-20,c0[1]-190)],14)
    def tipp(d): 
        g=-.75+1.0*ez((d.t-F-.3)/2.6); return CX-40+430*cos(g),900+430*sin(g)
    def front(d):
        t=d.t; x,y=d.hand
        if t>=F-.02: hx,hy=tipp(d); d.L([(CX-40,900),(hx,hy)],14); d.O(CX-40,900,20,INK)
        if T(2)<=t<T(3): d.L([(x-30,y-6),(x+36,y-14),(x+30,y-34),(x-28,y-26)],None,None,True,(1,.9,.65))
        if T(3)<=t<T(4): zz(d,CX+60,840)
        bub(d,CX+120,790,"+ 40 jours",T(5,.4),T(7),64); bub(d,CX+130,800,"Et donc ?",T(7),T(8),60)
    def gq(d):
        if d.t<F: return {}
        hx,hy=tipp(d); return dict(x=hx-70,y=hy+92)
    E.gq=gq; E.back,E.front=back,front
def e23(E):
    T,F=E.T,E.fin; E.tint=hexc("E6EAD0"); E.build([(0,'walk',-170,0,-1),(T(2)-.1,'walk',190),(T(3),'stand',0),(T(4),'think',0),(T(6),'stand',0),(T(8),'walk',-190,0,-1),(T(9)-.05,'walk',190),(T(10),'hands',0),(T(11),'stand',0),(T(12),'walk',-330,0,-1),(F,'walk',-420,0,-1),(F+1.5,'up',0,0,-1),(F+2.6,'sad',0,0,-1)])
    E.mood=[(T(5),.3),(T(10),.1),(T(12),.9),(F+2.5,0)]; E.eyes=[(T(3),'O'),(T(4),'-'),(T(6),'o'),(T(10),'O'),(T(12),'^'),(F+1.5,'O'),(F+2.6,'-')]; E.fx+=[(T(6),'pop'),(T(7),'pop'),(T(12),'ding'),(F+1.5,'boum')]; X0=E.X(T(3)); X2=E.X(F+1.6)-10
    def carre(d,s=False): fleche(d,"Mer",-1,330); d.at(0,-130,lambda d:(d.L([(-110,-90),(110,-90),(155,-45),(110,0),(-110,0)],None,None,True,WH),d.T("Montagne",0,-28,46)),1); s and d.at(120,-214,chauss,.85)
    def back(d):
        t=d.t; hv=T(6)<t<T(7); d.cloud(); astres(d,T(5),T(8),4,560); hills(d,GY,.2); d.strip(.6,310,GY,lambda d,i:(sapin(d) if i%2 else arbre(d)),.4,1.1); d.ground(); d.w(X0+190,GY,carre,1.05,1,0,True); d.w(X2-200,GY,carre,1.05)
        g=cl((t-T(6))/(T(10)-T(6))); 
        if g>0: d.w(X0-160,GY,arbre,.05+1.25*g,1,0,0,230); [d.w(X0-300+60*i,GY+4,herbe,.3+1.2*g) for i in range(9)]
        if T(6)<=t<T(7,1): [d.w(X0-260+90*i,GY+40+20*(i%2),fleur,.9*ez((t-T(6))/.3)) for i in range(7)]
    def front(d):
        t=d.t
        if T(4)-.1<=t<T(6): 
            L=60+420*ez((t-T(4))/(T(6)-T(4))); x,y=CX+100,1010; d.L([(x,y),(x+130,y),(x+130,y+L),(x,y+L)],None,None,True,WH); [d.L([(x+18,y+26+26*i),(x+60+50*rnd(i),y+26+26*i)],5) for i in range(int((L-20)/26))]
    E.back,E.front=back,front
def cascade(d,i=0): d.L([(-260,0),(-230,-520),(-110,-560),(-110,0)],None,None,True,d.t2); d.L([(260,0),(230,-500),(110,-560),(110,0)],None,None,True,d.t2); d.L([(-110,-556),(110,-556),(110,0),(-110,0)],0,0,True,(.82,.92,1)); [d.L([(-90+36*j,-540+((d.t*500+j*130)%440)),(-90+36*j,-470+((d.t*500+j*130)%440))],6,(.45,.65,.9)) for j in range(6)]
def e24(E):
    T,F=E.T,E.fin; E.tint=hexc("F3DEE9"); E.build([(0,'phone',240),(T(5,.6),'stand',0),(T(6),'up',0),(T(7),'up',0),(T(8),'sit',0),(F+1,'wave',0)]); E.mood=[(T(5,.6),.2),(T(7),1)]; E.eyes=[(T(5,.6),'O'),(T(6),'O'),(T(8),'^')]; E.fx+=[(T(i)+.15,'pop') for i in(2,3,4)]+[(T(7),'ding'),(F+1.2,'pop')]; q=ez; Xm,Xc,Xb=[E.X(T(i,.5)) for i in(2,3,4)]
    def back(d):
        t=d.t; n=ez((t-T(6))/1); d.cloud(480) if n<.5 else 0; nuit(d,1.5*n)
        if n>0:
            c=d.c; 
            for j,cc in enumerate(((.45,.95,.7),(.5,.75,1),(.85,.6,1))):
                p=[(x,560+90*j+70*sin(x*.006+t*.8+j)+30*sin(x*.013-t)) for x in range(-40,W+80,40)]; c.set_source_rgba(*cc,.42*n); c.move_to(*p[0]); [c.line_to(*z) for z in p]; [c.line_to(x,y-230) for x,y in p[::-1]]; c.fill()
            for i in range(40): d.O(rnd(i,1)*W,400+rnd(i,2)*700,(3+3*abs(sin(t*2+i)))*n+.1,WH,0)
        d.strip(.4,760,GY,mont,.3,1,True); d.w(Xm+100,GY,mont,1.5); d.w(Xc+60,GY,cascade,1.25); vagues(d,GY-60,1,mix(d.bg,(.45,.7,.85),.5),12) if False else 0
        x=d.wx(Xb)+150; 
        if -900<x<W+900: 
            k=sin(pi*cl((t-T(4)+.4)/(T(5)-T(4)+.5))); d.at(x,GY+150-240*k,baleine,1,1,-.25+.3*(1-k)) 
            d.L([(x-420,GY-14),(x+420,GY-14),(x+420,GY+4),(x-420,GY+4)],0,0,True,(.6,.78,.92))
        if t>F: d.at(CX+300,GY+30-60+60*(1-ez((t-F)/.5)),baleine,.85,-1); d.at(CX+140,GY-200,lambda d:(d.c.rotate(-.1),tel(d)),1.3)
        d.ground()
        if F+1.2<t<F+1.42: d.c.set_source_rgba(1,1,1,.85); d.c.paint()
    def front(d):
        t=d.t
        if t<T(6): x,y=d.hand; d.at(x+14,y+34,tel,1,1,.15)
        for i in(2,3,4):    # photo qui surgit
            if T(i,.35)<t<T(i+1): 
                k=ez((t-T(i,.35))/.2); d.at(800,1000,lambda d,i=i:(d.R(-150,-330,300,330,WH),d.c.rectangle(-125,-305,250,230),d.c.clip(),d.R(-130,-310,260,240,d.bg),d.at(-30,-60,(mont,cascade,baleine)[i-2],.36),perso(d,40,0,pose('stand',0),E.age or 15,k=.5,eyes='^'),d.at(100,-90,chauss,.55)),k,1,.07)
        bub(d,CX+170,880,"0 %",T(5,.6),T(6),60)
    E.back,E.front=back,front
def vitrine(d,i=0,s=False): d.R(-200,-560,400,560,WH if i%2 else d.t2); d.L([(-225,-430),(225,-430),(200,-370),(-200,-370)],None,None,True,d.t3); d.T(("CHAPEAUX","MODE","CAPES","STYLE")[i%4],0,-470,60); d.R(-165,-335,200,250,mix(d.bg,WH,.6)); d.L([(-65,-90),(-65,-240)],8); d.O(-65,-270,28,WH); d.L([(-110,-220),(-20,-220)],8); s and d.at(-68,-160,chauss,.95); d.R(75,-280,90,280,d.t3)
def e25(E):
    T,F=E.T,E.fin; E.tint=hexc("EAE4F6"); r=T(8,.4); E.build([(0,'walk',210),(T(7),'tired',100),(T(8),'shake',0),(r,'cheer',0),(T(9),'walk',220),(F,'walk',220),(F+2.4,'stand',0)],[(r,120,.5)]); E.mood=[(T(3),.4),(T(7),0),(r,1)]; E.eyes=[(T(2),'^'),(T(3),'O'),(T(4),'o'),(T(7),'x'),(r,'^'),(F+2.4,'O')]
    ti=[('chapeau',T(2,.5)),('manteau',T(4,.5)),('cape',T(5,.4)),('chapeau2',T(6,.4))]; E.fx+=[(x,'pop') for _,x in ti]+[(r,'boing'),(r+.1,'ding'),(F+.3,'pop')]
    def back(d):
        t=d.t; d.strip(.8,450,GY,lambda d,i:vitrine(d,i,i==1),0); d.ground()
        for j,(tx,a,b,i) in enumerate((("Mets un chapeau !",.3,T(2,.4),2),("Trop de chapeau !",T(3,.3),T(4,.4),1),("Une cape ?",T(5),T(5,1)+.2,4))):
            if a-.3<t<b+.6: x=CX+310+700*(1-ez((t-a+.3)/.35))-900*ez((t-b)/.6); per(d,x,GY,'point',i,face=-1)
        if T(7)-.2<t<r: d.at(CX+300,GY,chien,1.1,-1); d.T("?",CX+215,GY-190,90)
        if t>F-.2: 
            for i,(o,q) in enumerate(((-370,1),(230,4),(390,6))): per(d,CX+o+(900 if o>0 else -900)*(1-ez((t-F+.2-.25*i)/.7)),GY,'walk' if t<F+2.4 else 'wave',q,t*7+i,sock=.7,eyes='^')
    def front(d):
        t=d.t
        for tx,a,b in (("Mets un chapeau !",.3,T(2,.4)),("Trop de chapeau !",T(3,.3),T(4,.4)),("Une cape ?",T(5),T(6))): bub(d,790,860,tx,a,b,52)
        if r<t<r+1.2:
            k=t-r; 
            for i,(fn,vx) in enumerate(((lambda d:(d.L([(-72,0),(72,0)],13),d.R(-42,-78,84,78,INK)),-330),(lambda d:(d.L([(-60,0),(60,0)],11),d.R(-30,-56,60,56,d.t3)),380),(lambda d:d.L([(-34,0),(34,0),(52,150),(-52,150)],None,None,True,d.t2),-480),(lambda d:d.L([(0,0),(-90,170),(20,160)],None,None,True,d.t3),500))): d.at(CX+vx*k,min(GY-10,GY-430-650*k+1100*k*k),fn,1,1,min(k,.85)*3.7*(1 if i%2 else -1))
    E.gq=lambda d:dict(acc=tuple(a for a,x in ti if x<=d.t<r)); E.back,E.front=back,front
def e26(E):
    T,F=E.T,E.fin; E.tint=hexc("FBE3D3"); a=.75; b=T(3,.4); E.build([(0,'walk',240),(a,'flat',60),(T(3)-.4,'stand',0),(T(4),'bow',0),(T(4,.6),'stand',0),(T(5),'stand',0),(T(6),'stand',0),(T(9),'walk',190),(F+.4,'stand',0),(F+1.6,'bow',0),(F+2.8,'wave',0)]); E.mood=[(a,0),(T(4),.6),(T(9),1)]; E.eyes=[(a,'x'),(T(3)-.4,'-'),(b,'O'),(T(4),'o'),(T(6),'-'),(T(7),'g'),(T(8),'o'),(T(9),'^'),(F+.6,'O'),(F+1.6,'^')]; E.fx+=[(a+.1,'boum'),(b+.1,'boum'),(F+.7,'boum'),(F+1.8,'ding')]
    lk=lambda t:-1 if T(6)<t<T(9) else 0
    def back(d):
        t=d.t; hills(d); d.strip(.6,470,GY,lambda d,i:(maison(d) if i%3==0 else arbre(d)),.4,.9); d.ground(); d.strip(1,170,GY+190,herbe,.5,1.3); d.strip(.8,1500,GY,lambda d,i:(epouv(d),d.at(-112,-122,chauss,.95)),0,1.1)
        if T(3)-.9<t<T(9)+1.5: 
            x=CX+310+(700)*(1-ez((t-T(3)+.9)/.8))+500*ez((t-T(9))/1.4); per(d,x,GY,'walk' if t<b or t>T(9) else ('flat' if t<T(4,.6) else 'stand'),2,face=-1 if t<T(9) else 1,eyes='x' if b<t<T(4,.6) else '^')
    def mini(d):
        t=d.t; hx,hy=d.head
        if t<F+.4: x,y=hx-62,hy+48; nm='chair'
        elif t<F+.75: k=(t-F-.4)/.35; x,y=CX-62-70*k,GY-330+300*k*k; nm='fall'
        elif t<F+2.4: x,y=CX+(-130)+0,GY; nm='flat'
        else: x,y=CX-140,GY; nm='cheer'
        if a<t<T(3)-.4: x,y=CX-120,GY-60; nm='chair'
        perso(d,x,y+(18 if nm=='chair' else 0),pose(nm,t*9),E.age,k=.36,sock=.5,eyes='g' if t<T(8) else ('O' if t<T(9) else ('-' if t<F+.4 else ('x' if t<F+2.4 else '^'))))
    def front(d):
        t=d.t; h=d.head; mini(d); L=CX-160
        bub(d,L,800,"Bravo, champion.",T(2,.35),T(3),54,-1); bub(d,CX+60,790,"Ça arrive, viens !",T(4,.2),T(5),54,-1); bub(d,CX+110,800,"Et moi ?",T(7,.3),T(8),58,-1); bub(d,L,820,"Euh…",T(8),T(9),58,-1)
    E.gq=lambda d:dict(look=lk(d.t),face=-1 if d.t>F+.6 else 1); E.back,E.front=back,front
def jauge(d,v): d.R(-130,-70,240,84,WH); d.R(110,-46,18,36,INK); v>.02 and d.R(-118,-58,216*v,60,OR if v<.25 else (.55,.82,.5),0)
def e27(E):
    T,F=E.T,E.fin; E.tint=hexc("D5DBE8"); z=T(5,.45); E.build([(0,'run',430),(T(2),'walk',250),(T(4),'tired',110),(T(5),'crawl',90),(z,'flat',0),(T(8),'lie',0),(F+1.5,'sit',0),(F+2.6,'lie',0)]); E.mood=[(T(2),.4),(T(5),0),(T(8,.5),.5),(F,1)]; E.eyes=[(T(2),'-'),(T(4),'o'),(T(5),'-'),(z,'x'),(T(8),'-'),(F+.7,'O'),(F+2.6,'-')]; E.fx+=[(z+.1,'boum'),(T(8),'ding'),(F+.6,'ding'),(F+.9,'ding'),(F+1.2,'ding')]; Xz=E.X(z)
    def lit(d,i=0): imm(d,i,470+(i%3)*90); [d.R(-75+57*(j%3),-430+90*(j//3),38,46,(1,.88,.45),None,5) for j in range(9) if rnd(i*9+j,6)>.5]; i==1 and (d.R(-18,-430,38,46,(1,.88,.45),None,5),d.at(-4,-390,chauss,.55))
    def back(d):
        t=d.t; p=t>=T(8); nuit(d,.75 if not p else .2); d.at(860,620,lune if not p else soleil); [d.O(rnd(i,7)*1080,430+rnd(i,8)*400,3+2*abs(sin(t*2+i)),WH,0) for i in range(22)] if not p else 0
        if p: d.strip(.5,330,GY,arbre,.4,1.25); d.at(CX-330,GY,arbre,1.7); d.ground(mix(d.bg,(.5,.8,.45),.4)); d.strip(1,120,GY+20,herbe,.6); d.strip(1,300,GY+90,fleur,.6)
        else: d.strip(.6,280,GY,lit,.1); d.ground(None,False); d.strip(1,620,GY,lampad,.1); [d.w(Xz-250+130*i,GY+50,lambda d:d.L([(0,0),(80,0),(50,130),(-30,130)],0,0,True,WH)) for i in range(5)]
        v=float(np.interp(t,[0,T(2),T(4),T(5),z,T(8),F],[.62,.45,.24,.1,0,0,1])); d.at(CX+10,(GY-520) if t<z else GY-250,jauge,1.05,1,0,v)
        for i,(txt,a) in enumerate((("Téléphone 100 %",T(1,.3)),("Montre 100 %",T(2)),("Brosse à dents 100 %",T(3)))):
            if a<t<T(5): d.at(CX,480+72*i,lambda d:d.T(txt,0,0,60,WH),max(.05,ez((t-a)/.2)))
    def front(d):
        t=d.t
        if t>=T(8)+.4 and t<F: zz(d,CX-120,GY-300)
        if t>F-.2: 
            r=F+.6<t<F+1.9; d.at(CX+230+(5*sin(t*70) if r else 0),GY+26,tel,1.15); r and d.T("Dring !",CX+240,GY-90,60)
            if t>F+1.9: k=ez((t-F-1.9)/.5); d.S([(CX+170,GY+36-200*(1-k)),(CX+230,GY-60-200*(1-k)),(CX+310,GY-20-200*(1-k)),(CX+250,GY+44-200*(1-k))],None,None,True,(.72,.88,.6)); 
    E.back,E.front=back,front
def e28(E):
    T,F=E.T,E.fin; E.tint=hexc("E4E6EA"); E.build([(0,'walk',200),(T(3),'run',520),(T(3,.6),'run',560),(T(4),'crawl',160),(T(4,.6),'crawl',0),(T(5),'sit',0),(T(6,1),'up',0),(T(7),'walk',220),(F+1,'cheer',0)],[(T(3,.3),180),(T(7,.8),170)]); E.mood=[(T(1,.6),.3),(T(5),0),(T(6),.4),(T(7),1)]; E.eyes=[(T(1,.5),'O'),(T(3),'x'),(T(4),'o'),(T(5),'-'),(T(6),'O'),(T(7),'^')]; E.fx+=[(T(6,.8),'pop'),(F+.2,'ding')]
    Xk=E.X(T(4,.5))
    E.sun=lambda t:ez((t-T(6))/1.2)
    def back(d):
        t=d.t; s=E.sun(t); 
        if s>0: d.c.set_source_rgba(1,.93,.62,.75*s); d.c.paint(); d.at(870,660-400*(1-s),soleil)
        hills(d); d.strip(.6,420,GY,arbre,.5,.95); d.ground(); d.strip(1,150,GY+20,herbe,.6)
        if t>T(7): d.strip(1,190,GY+60,fleur,.6,1.1)
        d.w(Xk+30,GY,lambda d:(d.L([(-190,-180),(190,-180)],14),d.L([(-150,-180),(-150,0)],11),d.L([(150,-180),(150,0)],11)),1.1)
    def front(d):
        t=d.t; lag=0
        if t<.0: return
        k=1-ez((t-T(5,.5))/(T(6,.9)-T(5,.5))); x=CX+ (float(E.X(t-.22)-E.X(t))*.9)+0; y=760+12*sin(t*3)
        if t<T(6,.95): 
            kk=.55+.95*k; a=ez(t/.5)
            for i in range(int(14*k)+2): q=(t*1.9+rnd(i))%1; X=x+(rnd(i,2)-.5)*260*kk; d.L([(X,y+40+520*q),(X-3,y+76+520*q)],6,(.45,.6,.85))
            d.at(x+70*kk,y+68*kk,chauss,.85); d.at(x,y-300*(1-a),lambda d:(cloud(d,mix(WH,(.4,.42,.5),.55*k)),[d.O(X,-14,6,INK) for X in(-24,24)],d.S([(-16,18),(0,8),(16,18)],6)),1.7*kk)
        if t>F: 
            q=ez((t-F)/.6)
            for i,cc in enumerate(((.95,.45,.4),(1,.7,.35),(1,.9,.4),(.55,.82,.5),(.45,.65,.95),(.7,.5,.85))): d.c.set_line_width(19); d.c.set_source_rgb(*cc); d.c.arc(CX,850,(215-18*i),pi,pi+pi*q); d.c.stroke()
            d.at(CX-165,862,cloud,.55); q>.9 and d.at(CX+165,862,cloud,.55)
    E.back,E.front=back,front
def e29(E):
    T,F=E.T,E.fin; E.tint=hexc("FBE4EC"); E.build([(0,'walk',300),(T(1,.5),'stand',0),(T(2),'geant',280),(T(3),'stand',0),(T(4),'tip',170),(T(5),'stand',0),(T(6),'trois',170),(T(7),'walk',220),(T(7,.6),'hands',0),(T(8),'walk',170),(F,'trois',200)]); E.mood=[(T(2),1),(T(3),.1),(T(5),.3),(T(7),.7)]; E.eyes=[(T(1,.5),'O'),(T(2),'^'),(T(3),'O'),(T(4),'-'),(T(5),'O'),(T(6),'x'),(T(7),'o'),(F,'^')]; E.fx+=[(T(1,.5),'ding'),(T(3),'pop'),(T(5),'boing')]; M=[E.X(T(i,.6))+225 for i in(1,3,5)]
    def miroir(d,j):
        d.R(-140,-640,280,640,d.t3); c=d.c; c.save(); c.rectangle(-116,-616,232,592); c.set_source_rgb(*mix((.85,.93,1),WH,.3)); c.fill_preserve(); c.clip(); g=E.key(d.t); 
        if abs(d.cam-(M[j]-225))<330:
            off=(d.cam-(M[j]-225)); c.translate(-off*.8,-40)
            if j==0: c.scale(1.05,1.36)
            if j==1: c.scale(1.25,.42)
            q=pose('stand',d.t*2)
            if j==2: q['l']=26; q['g']=[40,-50,-30,38]; q['a']=[60,-40,-60,40]; q['h']=-40
            perso(d,0,0,q,E.age or 13,face=-1,sock=.7,eyes='O'); j==1 and d.at(-62,-330,chauss,1.25)
            if j==1: pass
        c.restore(); d.R(-116,-616,232,592,None); d.L([(-80,-560),(-50,-590)],5); d.L([(-80,-510),(-20,-575)],5)
    def back(d):
        t=d.t; x=(d.cam*.25)%1500; ro=d.t*.3; cx=1000-x*.6
        for i in range(8): a=ro+i*pi/4; d.L([(cx,900),(cx+260*cos(a),900+260*sin(a))],5,d.far); d.O(cx+260*cos(a),900+260*sin(a),26,WH,d.far,5)
        d.O(cx,900,260,None,d.far); d.L([(cx,900),(cx-120,GY)],7,d.far); d.L([(cx,900),(cx+120,GY)],7,d.far)
        d.strip(.6,460,GY,lambda d,i:(d.L([(-170,0),(-170,-220),(170,-220),(170,0)],None,None,True,WH),d.L([(-190,-215),(0,-370),(190,-215)],None,None,True,d.t2 if i%2 else d.t3),d.L([(0,-370),(0,-430)],7),d.L([(0,-430),(50,-412),(0,-395)],6,None,True,d.t3)),0,1); d.ground()
        o=-(d.cam%1200); d.S([(o+300*i,560+(60 if i%2 else 0)) for i in range(-1,9)],5); [d.L([(o+100*i-16,575+(30 if (i//3)%2 else 10)),(o+100*i+16,575+(30 if (i//3)%2 else 10)),(o+100*i,625+(30 if (i//3)%2 else 10))],5,None,True,WH if i%2 else d.t3) for i in range(0,24)]
        for j in range(3): d.w(M[j],GY,miroir,1,1,0,j)
    E.back=back
def carte(d): d.L([(-70,-50),(-24,-60),(24,-46),(70,-58),(70,44),(24,56),(-24,42),(-70,54)],None,None,True,(1,.95,.78)); d.L([(-50,20),(-20,-10),(10,10)],5); d.L([(30,-24),(50,-4)],6,OR); d.L([(50,-24),(30,-4)],6,OR)
def liane(d,i=0): d.S([(-30,-60),(20,60),(-20,200),(24,320+120*rnd(i))],8); [d.S([(0,60+90*j),(50,50+90*j),(60,86+90*j)],6,None,True,d.t2) for j in range(3)]
def feuil(d,i=0): [d.S([(0,0),(60*sin(a)*1.4-10,-60*cos(a)),(130*sin(a),-130*cos(a)),(60*sin(a)*1.4+22,-46*cos(a))],None,None,True,d.t2) for a in(-1.1,-.5,.1,.7,1.2)]
def e30(E):
    T,F=E.T,E.fin; E.tint=hexc("DDEFE4"); s=T(6,.25); o=T(8); E.build([(0,'walk',210),(T(2),'walk',220),(T(3),'stand',0),(T(3,.6),'walk',230),(T(4),'walk',240),(T(5),'stand',0),(T(6),'walk',170),(s,'swim',150),(o,'climb',120),(o+.8,'walk',150),(T(9),'dig',0),(T(10),'walk',200),(F,'point',0),(F+1,'wave',0),(F+2.3,'up',0)],[(T(3,.6)+.72,190)]); E.mood=[(T(3),.4),(s,0),(T(9),.8)]; E.eyes=[(T(3),'O'),(T(5),'O'),(s,'x'),(T(7),'o'),(T(9),'o'),(F,'^'),(F+2.2,'O')]; E.fx+=[(s+.2,'plouf'),(F+2.1,'plouf'),(T(3),'pop')]; Xt=E.X(T(3,.6))+260; r0=E.X(s)+20; r1=E.X(o+.4)+20; r2=E.X(F)+620; E.zoom=lambda t:1-.22*ez((t-F)/.6)
    def back(d):
        t=d.t; d.strip(.4,300,GY,arbre,.4,1.7,True); d.strip(.7,340,GY,lambda d,i:(d.L([(-20,0),(-14,-900)],8),d.L([(20,0),(14,-900)],8)),.4); d.strip(.7,290,420,liane,.5); d.strip(.7,2600,560,lambda d,i:(singe(d),d.at(46,195,chauss,.8)),0,1.15) 
        d.ground(None,True,GY,None,r0); d.ground(None,True,GY,r1,r2); d.ground(None,True,GY,r2+520,None)
        for a in(r0,r1,r2,r2+520): d.w(a,GY,lambda d:d.L([(0,0),(0,700)],9))
        if t<T(6): d.w(Xt,GY,lambda d:(d.L([(-30,0),(-34,-80),(-10,-60),(8,-96),(34,-70),(30,0)],None,None,True,WH),d.at(60,-24,arbre,1,1,1.45)),1.1)
        d.w(r0-170,GY,panneau,.95,1,0,"Pont",60); d.strip(1,330,GY,feuil,.5,.8,x0=r1+100,x1=r2-150); d.strip(1,330,GY,feuil,.5,.8,x1=r0-330)
        if t>F-.3: 
            k=ez((t-F-1.1)/1.0); q=cl((t-F-1.95)/.35); d.w(E.X(F)+290+400*k,GY+260*q*q,lambda d:per(d,0,0,'stand' if t<F+1.1 else ('walk' if q==0 else 'fall'),0,face=-1 if t<F+1.1 else 1)); t>F+.6 and q<.3 and d.at(d.hand[0]+0,d.hand[1],lambda d:0)
    def front(d):
        t=d.t; hx,hy=d.hand
        if s<=t<o: d.L([(CX+40,GY-20),(CX+56,GY-190)],12); d.at(CX+70,GY-230,carte,1.05,1,.1*sin(t*4))
        elif t<T(9) or t>=T(10): t<F+.5 and d.at(hx+20,hy-10,carte,1)
        elif t>=T(9): d.at(CX+190,GY-10,lambda d:(d.c.scale(1.5,.5),carte(d))); d.L([(hx,hy),(hx+34,hy+56)],9)
        c=mix(d.bg,(.45,.7,.85),.6)
        for a,b in((r0,r1),(r2,r2+520)):
            x0,x1=d.wx(a),d.wx(b)
            if x1>-d.m and x0<W+d.m: c_=d.c; c_.save(); c_.rectangle(x0+5,0,x1-x0-10,H+400); c_.clip(); vagues(d,GY+75,1,c,14); c_.restore()
        if t>F+2.05: bub(d,CX+560,GY-120,"PLOUF",F+2.1,99,84)
    E.gq=lambda d:dict(y=GY+(80*ez((d.t-s)/.3))*(1-ez((d.t-o)/.7))); E.back,E.front=back,front
def lac(d): d.S([(-280,0),(-100,-40),(140,-36),(290,0),(100,34),(-150,30)],None,None,True,(.7,.86,.98)); d.S([(-120,0),(-60,-8),(0,0)],5); d.at(90,-14,canard,.5)
def e31(E):
    T,F=E.T,E.fin; E.tint=hexc("FCE5CC"); vx,vy=300,165; sl=vy/vx; t1=T(3)-.25; t2=T(6)-.15; E.build([(0,'run',vx,vy),(T(2),'run',vx*1.45,vy*1.45),(t1,'stand',0,0),(T(4),'shake',0,0),(T(5),'sit',0,0),(t2,'walk',vx*.9,-vy*.9),(T(9),'stand',0,0),(T(10),'walk',vx*.45,-vy*.45),(T(11),'hands',0,0),(F-.1,'walk',-vx*.8,vy*.8,-1)])
    E.mood=[(T(2),.8),(T(4),.1),(T(6),.6),(T(8),1)]; E.eyes=[(0,'g'),(t1,'O'),(T(4),'x'),(T(5),'-'),(t2,'o'),(T(6,.4),'O'),(T(9),'O'),(T(10),'^')]; E.fx+=[(T(3,.5),'boum'),(T(4),'vent'),(T(6,.6),'ding'),(T(7),'pop'),(T(8),'pop'),(F,'ding')]; X0=E.X(0); Xs=E.X(t1+.3); top=GY-(E.Y(t1+.3)); x_a=Xs-20; x_b=Xs+30
    def yy(X): return top+(x_a-X)*sl if X<x_a else (top if X<x_b else top+(X-x_b)*sl)
    def back(d):
        t=d.t; [d.at((i*397-d.cam*.2)%1400-150,d.wy(560-i*380+(top-GY)*.0),cloud,.8+.4*rnd(i)) for i in range(9)]; d.strip(.12,760,1420,mont,.3,1.1,True,alt=.08); d.at(200,640,soleil,.9)
        pts=[(x,d.wy(yy(d.cam+x-CX))) for x in [-60]+sorted([cl(d.wx(x_a),-59,W+59),cl(d.wx(x_b),-59,W+59)])+[W+60]]; d.L(pts+[(W+60,H+60),(-60,H+60)],0,0,True,d.t2); d.L(pts,9)
        a=math.atan(sl); [d.w(x_a-140*i-60,yy(x_a-140*i-60)+60,herbe,.9,1,-a) for i in range(1,26)]; [d.w(x_b+170*i+60,yy(x_b+170*i+60),fleur,1.1) for i in range(1,24)]
        d.w(x_a+130,yy(x_a+130)+6,rocher,.8); 
        X6,X7,X8=E.X(T(6,.55))+150,E.X(T(7,.5))+130,E.X(T(8,.75))+240
        d.w(X6,yy(X6)+150,lac,.95,1,0); d.w(X7,yy(X7),chevre,1.25,-1); d.w(X7+190,yy(X7+190),chevre,1.05); d.w(X7+12-90-10,yy(X7)-116,chauss,.7) 
        d.w(X8+60,yy(X8+60)+6,lambda d:(d.R(-150,0,300,90,d.t2,0),P(d,0,0,'wave',k=.8,acc=('barbe','chapeau'),face=-1),stand(d,"CRÊPES")),1.05)
        if T(4)<t<t2: [d.S([(x,y),(x+80,y-10),(x+180,y+4)],5,d.far) for x,y in [((rnd(i)*1500-t*1500)%1500-200,700+i*90) for i in range(8)]]
    def front(d):
        t=d.t; x,y=d.hand
        if t>T(9): d.at(x+8,y-4,crepe,.9); 
        if t>F-.1: d.at(CX-150,GY-240,crepe,.0001); d.at(CX+70,GY-215,crepe,.9)
    E.back,E.front=back,front
def e32(E):
    T,F=E.T,E.fin; E.tint=hexc("F6EFE0"); E.hint=False; b=T(5); w=T(10); V=-520
    E.build([(0,'run',V,0,-1),(T(2),'swim',-430,0,-1),(T(3),'run',V,0,-1),(b,'walk',-260,0,-1),(T(5,.8),'up',0,0,-1),(T(8),'stand',0,0,-1),(T(9),'shake',0,0,-1),(w,'walk',-190,0,-1),(F+3.4,'walk',-190,0,-1)],[(T(1,.6),180),(T(3,.4),200)]); E.mood=[(T(5,.8),0),(w,1)]; E.eyes=[(T(4),'O'),(b,'-'),(T(5,.8),'O'),(T(9),'g'),(w,'^')]; E.fx+=[(T(2),'plouf'),(T(5,.8),'ding'),(w,'pop')]
    X=E.X; A,B=X(T(2)),X(T(3)); Xo=X(T(5,.9))-235; tn=[(0,"F6EFE0"),(T(2),"DCEEF7"),(T(3),"EAE3F5"),(T(4),"E6F0DC"),(b,"FCE8D2")]
    def back(d):
        t=d.t; cc=hexc("F6EFE0")
        for a,h in tn: cc=mix(cc,hexc(h),ez((t-a)/.4))
        d.bg=cc; d.t2=mix(cc,(.35,.35,.42),.16); d.t3=mix(cc,(.25,.25,.33),.34); d.far=mix(INK,cc,.62); d.c.set_source_rgb(*cc); d.c.paint()
        d.cloud()
        if t>T(5): d.at(300,900,soleil,1.5)
        d.strip(.8,270,GY,imm,.1,x0=A+200); d.strip(.7,560,GY,mont,.2,1.1,x0=X(T(4))-200,x1=B); d.strip(1,400,GY,sapin,.4,1.2,x0=X(b),x1=B)
        if T(4)-.2<t<b+.5: k=t-T(4)+.2; d.at(-200+900*k,760+50*sin(k*5),vache,1.1,1,k*2)
        d.ground(None,True,GY,A,None); d.ground(None,True,GY,Xo-5000 if t>w else Xo-220,B)
        if t<w: x=d.wx(Xo-220); d.L([(x,GY),(x+26,GY+140),(x-10,GY+260),(x+30,GY+420),(x+10,H+80)],9); x>-100 and d.w(Xo-110,GY,panneau,.8,1,0,"Fin du monde",44,None,330)
        [d.w(q,GY,lambda d:d.L([(0,0),(0,700)],9)) for q in(A,B)]
        if t>T(4,.5): 
            x=d.wx(Xo) if t<w else CX-215+0*(t-w); g=t<T(7,.9)
            perso(d,x,GY,pose('sit' if g else ('stand' if t<w else 'walk'),t*7+1),64,sock=.85,pied=0,haut=(.80,.55,.66),chev=(.93,.92,.94),eyes='o' if t<T(8) else ('O' if t<T(9) else ('g' if t<w else '^')),face=1 if t<w else -1,acc=('femme',))
    def front(d):
        t=d.t; x0,x1=d.wx(B),d.wx(A)
        if x1>0 and x0<W: c=d.c; c.save(); c.rectangle(x0+5,0,x1-x0-10,H); c.clip(); vagues(d,GY+60,1,mix(d.bg,(.45,.7,.85),.6),16); [d.at((i*330-d.cam)%1500-200,GY+230+70*(i%3),poisson) for i in range(5)]; c.restore()
        if t>F+.9: k=ez((t-F-.9)/.5); d.T("Fin de la saison 1",CX,560+0*k,84*k+1)
    E.gq=lambda d:dict(y=GY+75*ez((d.t-T(2)+.1)/.3)*(1-ez((d.t-T(3)+.1)/.3))); E.back,E.front=back,front
