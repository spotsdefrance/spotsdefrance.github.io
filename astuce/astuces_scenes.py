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
