import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
import json
# Ville d'argile au soleil du soir : terrasses voisines, rue du marche sous les toiles, tours a vent, montagne de jardins suspendus
CAMZ=27.;SH=-.03;cam.shift_y=SH;cam.angle=math.radians(64);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.34,.50,.86,1);bg.inputs[1].default_value=.62
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
xs=lambda y:4.5+.105*y+4.5*math.sin(y/40.-.3) # rue du marche
def hf(x,y):
    z=13.5*(1-ss(6,150,y));d=abs(x-xs(min(y,260)));z+=(34 if x<0 else 27)*ss(24,190,d)*(1-.55*ss(260,420,y))+1.6*noise.noise(Vector((x/40,y/40,2)))*ss(6,26,d);return z
MU=[teinte(bruite('mu%d'%i,a,b_,.55,.95,.5,.06,(1,1,.6),.30,.72),.485,.515,.80,1.12) for i,(a,b_) in enumerate((((.40,.215,.115),(.64,.40,.235)),((.46,.29,.165),(.72,.50,.31)),((.42,.18,.105),(.62,.32,.20)),((.60,.50,.38),(.82,.73,.59))))]
SOL=bruite('sol',(.34,.22,.13),(.60,.43,.27),.5,.95,.4,.05);BO=bruite('bois',(.075,.036,.018),(.22,.12,.065),2.2,.8,.5,.03);NOI=base('noir',(.018,.012,.010),.9);BLA=bruite('chaux',(.62,.55,.45),(.84,.78,.67),1.2,.9,.3,.03)
LUM=base('lum',(.9,.5,.2),.5,(1,.46,.13),.8);TUR=teinte(bruite('tur',(.025,.24,.27),(.08,.45,.44),1.6,.28,.4,.03),.48,.53,.8,1.15);TC=teinte(bruite('tc',(.30,.10,.05),(.55,.23,.12),2.,.8,.4,.03),.48,.52,.75,1.2)
PO=[teinte(bruite('po%d'%i,a,b_,1.6,.7,.4,.02),.49,.51,.8,1.15) for i,(a,b_) in enumerate((((.03,.15,.27),(.07,.27,.40)),((.03,.20,.16),(.08,.34,.26)),((.16,.05,.025),(.30,.11,.06)),((.26,.15,.05),(.42,.27,.11))))]
OR=base('or',(.80,.48,.14),.28);OR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8
FEU=[feuil('fl0',(.035,.085,.022),(.13,.21,.045)),feuil('fl1',(.028,.075,.035),(.09,.17,.065)),feuil('fl2',(.34,.035,.10),(.66,.11,.26))];PAL=feuil('fl3',(.050,.095,.025),(.16,.21,.06),.35);TRO=bruite('tro',(.13,.075,.04),(.30,.19,.11),3,.9,.8,.05)
ET=[etoffe('et0',(.80,.34,.04)),etoffe('et1',(.62,.055,.045)),etoffe('et2',(.045,.34,.36)),etoffe('et3',(.80,.70,.52)),etoffe('et4',(.74,.20,.09),(.82,.70,.50),.9),etoffe('et5',(.05,.10,.30)),etoffe('et6',(.82,.50,.12),(.80,.70,.52),.7),etoffe('et7',(.055,.30,.34),(.80,.72,.55),1.1),etoffe('et8',(.60,.10,.22)),etoffe('et9',(.36,.42,.12))]
COU=[couronne(1.,.7,900,.26,FEU[i]) for i in(0,1,2)];BUI=[couronne(3.,2.6,2600,.5,FEU[i%2]) for i in range(3)]
# ---------- baies
def g_(f):return groupe(f)
def moucha():
    boite((0,-.45,0),(1.7,.9,2.1),BO)
    for q in range(8):boite((-.77+q*.22,-.92,.35),(.05,.06,1.45),PO[3])
    for z in(.32,.85,1.35,1.82):boite((0,-.93,z),(1.72,.07,.07),PO[3])
    boite((0,-.45,2.1),(1.95,1.1,.12),BO);boite((0,-.45,-.12),(1.85,1.0,.12),BO)
    for s in(-.6,.6):barre((s,-.8,-.1),(s,0,-.8),.06,BO,5)
def vol_(c_):
    baie(1.0,1.6,NOI,BLA,.13)
    for s in(-1,1):boite((s*.80,-.12,.02),(.52,.06,1.25),c_)
def treillis():
    baie(1.0,1.7,NOI,None)
    for k in range(5):boite((-.4+k*.2,-.08,0),(.035,.04,1.45),BO)
    for k in range(7):boite((0,-.08,.1+k*.22),(.98,.04,.035),BO)
    baie(1.0,1.7,NOI,BLA,.12)
def porte(c_):
    baie(1.35,2.5,c_,BLA,.26,.2);boite((0,-.09,0),(.05,.05,2.3),BO)
    for z in(.5,1.1,1.7):
        for x in(-.45,-.2,.2,.45):boite((x,-.08,z),(.06,.05,.06),OR)
    boite((0,-.4,-.02),(1.8,.8,.16),BLA)
W_=[g_(lambda:baie(.75,1.25,NOI,None)),g_(lambda:baie(.95,1.6,NOI,BLA)),g_(treillis),g_(lambda:vol_(PO[0])),g_(lambda:vol_(PO[1])),g_(moucha),g_(lambda:baie(.95,1.6,LUM,BLA)),g_(lambda:baie(.35,.6,NOI,None))];PT=[g_(lambda c_=c_:porte(c_)) for c_ in PO]
def cote(me,s,u,z,w,d,h,tap=.22,o=0.): # pose me sur la face s (0:-y 1:+x 2:+y 3:-x), a u du centre
    e=-tap*z/h+.06+o;a=s*math.pi/2;L=(d if s%2==0 else w)/2+e;n=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));return put(me,n*L+t*u+Vector((0,0,z)),(0,0,a))
# ---------- objets de terrasse
def pot(p,s=1.,k=0,haut=False):
    p=Vector(p);tourne([(.20,0),(.33,.22),(.36,.42),(.28,.58),(.33,.64)],TC,p,12,s);put(COU[k],p+Vector((0,0,.55*s)),(0,0,p.x*9),(.55*s,.55*s,(1.15 if haut else .75)*s))
def jarre(p,s=1.):tourne([(.15,0),(.36,.30),(.40,.62),(.27,.95),(.15,1.08),(.21,1.18)],TC,p,14,s)
def tapis(p,l,w,rz,m,m2):
    p=Vector(p);boite(p+Vector((0,0,.02)),(l,w,.03),m,rz);boite(p+Vector((0,0,.045)),(l*.8,w*.72,.02),m2,rz);boite(p+Vector((0,0,.06)),(l*.5,w*.36,.02),m,rz)
def coussins(p,r=1.):
    p=Vector(p);tourne([(.0,.30),(.55,.30),(.58,.36),(.0,.38)],OR,p,20)
    tourne([(.12,0),(.06,.3)],BO,p,8);tourne([(.09,.38),(.13,.46),(.05,.58),(.02,.64)],OR,p+Vector((.12,.1,0)),10)
    for k in range(5):a=k*1.25+.4;tourne([(.0,0),(.34,.02),(.40,.12),(.32,.22),(0,.25)],ET[(k*3+1)%10],p+Vector((math.cos(a)*r,math.sin(a)*r,0)),12)
def linge(a,b_,n=6):
    a,b_=Vector(a),Vector(b_);barre(a-Vector((0,0,2.)),a,.05,BO,5);barre(b_-Vector((0,0,2.)),b_,.05,BO,5);P=[a.lerp(b_,t)-Vector((0,0,.5*t*(1-t))) for t in np.linspace(0,1,13)];tube(P,[.012]*13,BO,4);d=(b_-a).normalized();t=.05
    while t<.88:
        w=random.uniform(.55,1.25);u=w/(b_-a).length
        if t+u>.96:break
        p=a.lerp(b_,t)-Vector((0,0,.5*t*(1-t)+.01));q=a.lerp(b_,t+u)-Vector((0,0,.5*(t+u)*(1-t-u)+.01));h=random.uniform(.7,1.35);nn=Vector((-d.y,d.x,0))*random.uniform(-.12,.12);toile(p,q,q-Vector((0,0,h))+nn,p-Vector((0,0,h*random.uniform(.95,1.02)))+nn,random.choice(ET),.0,8,t*20,.0);o=sc.collection.objects[-1]
        for v in o.data.vertices:k=(p.z-v.co.z)/h;v.co+=Vector((-d.y,d.x,0))*(.07*math.sin(v.co.dot(d)*9+t*30)*max(0,k))
        t+=u+random.uniform(.02,.07)
def pergola(p,w,d,h=2.3,k=0):
    p=Vector(p)
    for x in(-w/2,w/2):
        for y in(-d/2,d/2):barre(p+Vector((x,y,0)),p+Vector((x*1.02,y,h+random.uniform(-.05,.1))),.07,BO,6)
        barre(p+Vector((x,-d/2-.3,h)),p+Vector((x,d/2+.3,h)),.07,BO,6)
    if k==0:
        for i in range(int(d/.22)):y=-d/2-.15+i*.22;barre(p+Vector((-w/2-.35+random.uniform(-.15,.1),y,h+.09)),p+Vector((w/2+.35+random.uniform(-.1,.15),y+random.uniform(-.05,.05),h+.10)),.045,PO[3] if i%4 else BO,4)
        put(COU[2],p+Vector((w/2-.25,-d/2,h-.55)),(0,0,1),(.62,.55,1.15));put(COU[2],p+Vector((w/2-.9,-d/2+.2,h-.15)),(0,0,2),(.8,.6,.6));put(COU[0],p+Vector((w/2-.1,-d/2+.05,h-1.3)),(0,0,2),(.34,.34,1.3));put(COU[0],p+Vector((w/2-.6,d/2,h)),(0,0,2),(1.1,.9,.6))
    else:toile(p+Vector((-w/2-.3,-d/2-.3,h+.05)),p+Vector((w/2+.3,-d/2-.3,h+.05)),p+Vector((w/2+.3,d/2+.3,h+.2)),p+Vector((-w/2-.3,d/2+.3,h+.2)),random.choice(ET),.35,12,k)
def coupole(p,r,m=None,h=.6):
    p=Vector(p);argl=random.choice(MU[:2]);tourne([(r*1.05,0),(r*1.06,h),(r*.98,h+.08)],argl,p,28);tourne([(r*.97*math.cos(a)**.9,h+.05+r*1.05*math.sin(a)) for a in np.linspace(0,1.55,16)],m or argl,p,40);tourne([(.05,0),(.12,.14),(.04,.28),(.09,.4),(.01,.62)],OR,p+Vector((0,0,h+r*1.04)),10)
    for k in range(8):a=k*math.pi/4+.2;put(W_[7],p+Vector((math.sin(a)*r*1.05,-math.cos(a)*r*1.05,h*.0+.08)),(0,0,a),.8)
def tourvent(p,w,h,m,sd=0): # badgir : fentes hautes, bois traversants, couronnement
    p=Vector(p);hb=h*.60;o=put(argile(w,w,h,m,sd,.25,.10,.22,.6,.05,.3),p)
    for s in range(4):
        a=s*math.pi/2;n=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));L=w/2-.05;ns=4
        for k in range(ns):
            u=(k-(ns-1)/2)*w*.84/ns;boite(p+n*L+t*u+Vector((0,0,hb)),(w*.84/ns*.52,.12,h*.33),NOI,a)
        for k in range(ns+1):u=(k-ns/2)*w*.84/ns;boite(p+n*(L+.03)+t*u+Vector((0,0,hb-.15)),(w*.84/ns*.36,.22,h*.33+.3),m,a)
        for z,e in((hb-.35,.12),(h*.94,.12),(h+.05,.2)):boite(p+n*(L+.02)+t*0+Vector((0,0,z)),(w+e*2,.22+e,.17),BLA if sd%2 else m,a)
        for z in(hb*.55,hb*.8):
            for u in(-.32,.32):barre(p+n*(L-.2)+t*u*w+Vector((0,0,z)),p+n*(L+.55)+t*u*w+Vector((0,0,z)),.06,BO,5)
def pigeonnier(p,r,h):
    p=Vector(p);tourne([(r,0),(r*.92,h*.55),(r*.80,h*.8),(r*.52,h*.95),(.05,h)],MU[3],p,30)
    for j in range(6):
        for k in range(14):
            a=k*2*math.pi/14+j*.22;z=h*.28+j*h*.095;rr=r*(.96-.05*j*.6);put(W_[7],p+Vector((math.sin(a)*rr*.99,-math.cos(a)*rr*.99,z)),(0,0,a),.55)
        a0=j*1.1
        for k in range(5):a=a0+k*1.256;q=p+Vector((math.sin(a)*r*.85,-math.cos(a)*r*.85,h*.3+j*h*.09));barre(q,q+Vector((math.sin(a),-math.cos(a),0))*.55,.035,BO,4)
def echelle(a,b_):
    a,b_=Vector(a),Vector(b_);t=(b_-a).cross(Vector((0,0,1))).normalized()*.25
    for s in(-1,1):barre(a+t*s,b_+t*s*.8,.045,BO,5)
    n=int((b_-a).length/.36)
    for k in range(1,n):p=a.lerp(b_,k/n);barre(p-t*1.1,p+t*1.1,.03,BO,4)
def deco(x0,x1,y0,y1,z,n): # garnit une terrasse
    cx,cy=(x0+x1)/2,(y0+y1)/2;w,d=x1-x0,y1-y0
    if min(w,d)<2.2:
        if min(w,d)>1:pot((cx,cy,z),1.,random.randrange(3))
        return
    ch=random.sample(['linge','perg','tapis','pots','jarres','coup','toile','arbre'],3)
    if 'coup' in ch and min(w,d)>4.4:coupole((cx,cy,z),min(w,d)*.36,random.choice((None,TUR,None)));pot((x0+.6,y0+.6,z),1.,random.randrange(3));return
    if 'perg' in ch:pergola((x0+w*.32,cy,z),w*.5,d*.62,2.3,0);coussins((x0+w*.32,cy,z),.8)
    elif 'toile' in ch:pergola((x0+w*.34,cy,z),w*.52,d*.6,2.2,n+1);tapis((x0+w*.34,cy,z),w*.42,d*.45,0,random.choice(ET[:3]),ET[3])
    if 'linge' in ch:linge((x1-.4,y0+.5,z+2),(x1-w*.25,y1-.5,z+2))
    if 'tapis' in ch:tapis((x1-w*.26,cy,z),1.4,2.2,.1,random.choice(ET[:3]),random.choice(ET[3:6]))
    if 'pots' in ch:
        for k in range(5):pot((x0+.5+k*(w-1)/4,y0+.55,z),random.uniform(.7,1.25),random.randrange(3),k%2)
    if 'jarres' in ch:
        for k in range(4):jarre((x1-.5-k*.62,y1-.6+.15*(k%2),z),random.uniform(.7,1.))
    if 'arbre' in ch:jp=Vector((x1-.9,y1-.9,z));tourne([(.45,0),(.55,.5),(.6,.62)],TC,jp,14);barre(jp+Vector((0,0,.4)),jp+Vector((.1,0,1.7)),.07,BO,6);put(COU[1],jp+Vector((.1,0,1.5)),(0,0,2),(1.15,1.15,1.2))
def maison(i):
    random.seed(700+i);w=random.uniform(6.8,10.8);d=random.uniform(7,10.5);n=random.choice((1,2,2,3));m=MU[(0,1,2,0,1,3)[i%6]];he=3.3;H_=n*he+.3
    def facades(w,d,h,n,z0,ox,oy,bas):
        for s in range(4):
            L=w if s%2==0 else d;nb=max(1,int(L/2.6))
            for e in range(n):
                for k in range(nb):
                    if random.random()<.17:continue
                    u=(k+.5)*L/nb-L/2+random.uniform(-.35,.35);z=e*he+random.uniform(.9,1.25);me=random.choice((W_[0],W_[1],W_[1],W_[2],W_[3],W_[4],W_[0],W_[2],W_[3],W_[4],W_[7],W_[6]))
                    if e==0 and bas:me=random.choice((W_[0],W_[7],PT[random.randrange(4)]));z=.05 if me in PT else z+.4
                    elif random.random()<.13:me=W_[5]
                    o=cote(me,s,u,z,d if 0 else w,d,h);o.location+=Vector((ox,oy,z0))
            for k in range(int(L/.95)): # poutres traversantes
                if random.random()<.8:
                    a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));p=nn*((d if s%2==0 else w)/2-.4)+t*((k+.5)*.95-L/2+.2)+Vector((ox,oy,z0+h-.35));barre(p,p+nn*random.uniform(.45,.85),.075,BO,6)
    def f():
        put(argile(w,d,8,m,i,0,.0,.4,.9),(0,0,-8));put(argile(w,d,H_,m,i,.85,.22,.45,.5,.10,.38,.35 if i%5==1 else 0));facades(w,d,H_,n,0,0,0,True)
        if i%4!=2: # etage en retrait
            w2,d2=w*random.uniform(.42,.6),d*random.uniform(.5,.72);sx,sy=random.choice((-1,1)),random.choice((-1,1));ox,oy=sx*(w-w2)/2*.96,sy*(d-d2)/2*.96;h2=3.2;o=put(argile(w2,d2,h2,random.choice((m,m,MU[3])),i+50,.6,.12),(ox,oy,H_-.05));facades(w2,d2,h2,1,H_,ox,oy,False)
            if sx>0:deco(-w/2+.6,ox-w2/2-.2,-d/2+.6,d/2-.6,H_,i)
            else:deco(ox+w2/2+.2,w/2-.6,-d/2+.6,d/2-.6,H_,i)
            zt=H_+h2
            if i%3==0:tourvent((ox,oy,zt-.1),min(w2,d2)*.52,random.uniform(5,8.5),m,i)
            elif i%3==1:coupole((ox,oy,zt),min(w2,d2)*.36,random.choice((TUR,None)))
            else:pot((ox-w2*.25,oy-d2*.25,zt),1.1,2);jarre((ox+w2*.2,oy,zt))
            px0=ox-sx*(w2/2+.9);echelle((px0,oy*.3-.3,H_),(ox-sx*(w2/2-.05),oy*.3,zt+.9))
        else:deco(-w/2+.6,w/2-.6,-d/2+.6,d/2-.6,H_,i)
    return groupe(f),w,d,H_
t0=time.time();MA=[maison(i) for i in range(20)];print('maisons',round(time.time()-t0))
sol(hf,SOL,2,700,300,300,.95)
# ---------- premier plan : terrasse voisine composee a la main
random.seed(5)
CAR=[teinte(bruite('car%d'%i,a,b_,1.5,.8,.3,.02),.49,.51,.85,1.12) for i,(a,b_) in enumerate((((.50,.30,.18),(.66,.44,.28)),((.44,.23,.13),(.58,.33,.20)),((.62,.50,.36),(.76,.65,.49))))]
ROU=bruite('roux',(.35,.14,.04),(.66,.33,.12),7,.9,.3,.01,(1,3,1))
def chat(p): # chat roux roule en boule au soleil
    p=Vector(p);P=[p+Vector((.24*math.cos(a),.20*math.sin(a),.13)) for a in np.linspace(-.6,3.9,16)];tube(P,interp([.06,.13,.15,.155,.15,.13,.10],16),ROU,14)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p+Vector((0,.01,.12)),segments=20,ring_count=12);o=bpy.context.object;o.scale=(.30,.25,.155);o.data.materials.append(ROU);bpy.ops.object.shade_smooth()
    h=p+Vector((.16,-.23,.15));bpy.ops.mesh.primitive_uv_sphere_add(radius=.105,location=h,segments=16,ring_count=10);bpy.context.object.data.materials.append(ROU)
    for s in(-1,1):put(mk([tuple(h+Vector((s*.03,-.02,.08))),tuple(h+Vector((s*.095,-.02,.06))),tuple(h+Vector((s*.075,-.01,.165)))],[(0,1,2)],ROU))
    tube([p+Vector((.30*math.cos(a),.27*math.sin(a),.05)) for a in np.linspace(3.6,6.0,10)],interp([.05,.045,.03],10),ROU,8)
def voisin(): # grande terrasse en contrebas a gauche ; dessus en z=0
    put(argile(12.5,11,14,MU[1],91,.75,.15,.5,.45,.10,.42),(0,0,-14));pergola((-3.2,1.4,0),5.0,4.6,2.5,0);coussins((-3.0,.6,0),1.25);tapis((-3.0,.9,.0),4.0,3.2,.05,ET[1],ET[6])
    linge((1.2,4.3,2.1),(5.6,1.2,2.1))
    for k,(x,y,s) in enumerate(((5.3,-4.3,1.3),(4.3,-4.6,1.0),(3.4,-4.4,1.25),(-5.4,-4.4,1.4),(-4.4,-4.6,.9),(5.4,-3.1,.95),(5.4,-.2,1.2))):pot((x,y,0),s,(2,0,1,0,2,1,2)[k],k%2)
    for k in range(4):jarre((1.0+k*.75,-4.5+.12*(k%2),0),.75+.12*(k%3))
    for a in range(14):
        for b in range(11):
            if random.random()<.93:boite((-5.45+a*.84,-4.7+b*.86,.0),(.80,.82,.012+.01*random.random()),CAR[random.choice((0,0,0,1,1,2))],random.uniform(-.012,.012))
    chat((1.0,2.3,.03));
    for x,y in((-5.7,3.7),(-.72,3.7),(-.72,-.95)):q=Vector((x,y,1.75));barre(q,q+Vector((0,0,.55)),.012,BO,4);tourne([(.02,0),(.13,.06),(.15,.28),(.06,.38),(.01,.44)],OR,q,8)
    tourne([(.9,0),(1.0,.45),(.88,.46),(.85,.25),(0,.25)],BLA,(2.3,-.6,0),24);tourne([(.0,.36),(.86,.36)],TUR,(2.3,-.6,0),24);tourne([(.12,.2),(.08,.7),(.30,.85),(.05,.9)],BLA,(2.3,-.6,0),16)
def voisin2(): # maison plus haute a droite avec coupole de faience et tour a vent
    put(argile(9.5,10,16,MU[0],17,.8,.15,.5,.45,.10,.4),(0,0,-16));put(argile(5.4,6,3.4,MU[3],23,.6,.1),(1.8,1.8,-.05));coupole((1.8,1.8,3.4),2.25,TUR,.7)
    for u,k in((-1.3,3),(1.2,1)):o=cote(W_[k],0,u,.9,5.4,6,3.4,.1);o.location+=Vector((1.8,1.8,0))
    for u,k in((-1.4,2),(1.4,4)):o=cote(W_[k],3,u,.9,5.4,6,3.4,.1);o.location+=Vector((1.8,1.8,0))
    echelle((-1.9,.8,0),(-.8,1.0,3.9));tapis((-2.6,-2.6,0),2.2,3.2,.2,ET[5],ET[4]);coussins((-2.5,-2.4,0.06),1.0)
    for k,(x,y,s) in enumerate(((-4.0,-4.2,1.2),(-3.1,-4.35,.9),(3.9,-4.2,1.35),(3.0,-4.3,1.0),(-4.1,2.8,1.1))):pot((x,y,0),s,(0,2,2,1,1)[k],k%2)
    for k in range(3):jarre((.2+k*.7,-1.8,0),.85)
OCC=[]
put(groupe(voisin),(-10.5,25,17.6),(0,0,.13));OCC.append((-10.5,25,9))
put(groupe(voisin2),(21.5,31,16.4),(0,0,-.16));OCC.append((21.5,31,8))
# ---------- maisons
random.seed(31)
libre=lambda x,y,r:all((x-a)**2+(y-b)**2>(r+c_)**2 for a,b,c_ in OCC)
def pose(i,x,y,rz):
    me,w,d,H_=MA[i];z=min(hf(x+a,y+b) for a in(-3,3) for b in(-3,3));z=min(z,CAMZ+2-H_ if y<60 else 1e9);put(me,(x,y,z),(0,0,rz),random.uniform(.93,1.08));OCC.append((x,y,max(w,d)*.50));return z
der=[None]*3
for sd in(-1,1): # deux rangs le long de la rue
    y=43.
    while y<330:
        i=random.randrange(20)
        while i in der:i=random.randrange(20)
        der=der[1:]+[i];me,w,d,H_=MA[i];x=xs(y+w/2)+sd*(4.9+d/2);pose(i,x,y+w/2,(-math.pi/2 if sd<0 else math.pi/2)*-1-math.atan((xs(y+4)-xs(y-4))/8)*1);y+=w*1.0+random.uniform(-.2,.5)
n=0
for _ in range(9000):
    y=38+400*random.random()**.7;x=random.uniform(-1,1)*(y*.75+18);i=random.randrange(20);w=max(MA[i][1:3])
    if abs(x-xs(min(y,330)))<14 or not libre(x,y,w*.40) or (y>330 and abs(x-75)<150-(y-330)*.2 and y>360):continue
    if y<60 and abs(x)>34:pass
    pose(i,x,y,random.randrange(4)*math.pi/2+random.uniform(-.22,.22));n+=1
print('maisons posees',len(OCC),n)
# ---------- rue du marche : toiles et etals
random.seed(12);y=36.;k=0;dm=None
while y<250:
    l=random.uniform(3.6,6.2);a,b_=y,y+l;za,zb=hf(xs(a),a)+random.uniform(4.6,6.6),hf(xs(b_),b_)+random.uniform(4.6,6.6);w=4.9
    m=random.choice([q for q in ET if q!=dm]);dm=m
    if random.random()<.80:toile((xs(a)-w,a+random.uniform(-.5,.5),za),(xs(a)+w,a+random.uniform(-.5,.5),za+random.uniform(-.8,.8)),(xs(b_)+w,b_,zb+random.uniform(-.5,.5)),(xs(b_)-w,b_,zb),m,random.uniform(.6,1.2),16,k*3.3,.09)
    y+=l+random.choice((.1,.3,.5,1.8));k+=1
FRU=[base('fr%d'%i,c_,.6) for i,c_ in enumerate(((.75,.28,.03),(.55,.04,.03),(.62,.45,.05),(.14,.28,.05),(.40,.13,.04),(.70,.60,.42)))]
def etal(i):
    random.seed(i)
    def f():
        boite((0,0,.75),(2.6,1.3,.1),BO)
        for x in(-1.2,1.2):
            for yy in(-.55,.55):barre((x,yy,0),(x,yy,2.3 if yy>0 else 2.0),.05,BO,5)
        toile((-1.5,-.9,2.0),(1.5,-.9,2.0),(1.5,.8,2.4),(-1.5,.8,2.4),ET[(i*3+4)%10],.15,8,i)
        for a in range(5):
            for b in range(2):x=-1.05+a*.52;yy=-.3+b*.6;tourne([(.22,0),(.25,.14)],BO,(x,yy,.85),10);tourne([(.23,.13),(.12,.28),(.01,.38)],FRU[random.randrange(6)],(x,yy,.85),10)
        for a in range(3):tourne([(.3,0),(.36,.35),(.33,.36)],BO,(-1.1+a*.9,-1.1,0),12);tourne([(.32,.3),(.15,.45),(.01,.5)],FRU[random.randrange(6)],(-1.1+a*.9,-1.1,0),12)
    return groupe(f)
EA_=[etal(i) for i in range(7)];random.seed(9)
for y in np.arange(32,200,3.6):
    for sd in(-1,1):
        if random.random()<.8:x=xs(y)+sd*3.3;put(random.choice(EA_),(x,y,hf(x,y)),(0,0,sd*math.pi/2))
PAV=bruite('pav',(.36,.24,.15),(.60,.45,.30),1.2,.9,.5,.04);random.seed(19)
for k in range(2600): # paves inegaux de la rue
    y=26+62*random.random();x=xs(y)+random.uniform(-4.9,4.9);put(DAL[k%6] if 0 else boite((0,0,-9),(.62,.44,.05),PAV).data,(x,y,hf(x,y)+.0),(0,0,random.uniform(-.2,.2)),random.uniform(.8,1.2)) if k<1700 else None
for k in range(90): # jarres, paniers, tapis roules le long des etals
    y=27+80*random.random();sd=random.choice((-1,1));x=xs(y)+sd*random.uniform(1.5,2.2);p=(x,y,hf(x,y))
    if k%3==0:jarre(p,random.uniform(.6,.95))
    elif k%3==1:tourne([(.3,0),(.36,.35),(.33,.36)],BO,p,12);tourne([(.32,.3),(.15,.45),(.01,.5)],FRU[k%6],p,12)
    else:barre((x,y,p[2]+.15),(x+.2,y+1.3,p[2]+.17),.16,ET[k%10],10)
# ---------- palmiers et verdure entre les maisons
PA_=[groupe(lambda i=i:palmier(60+i,8.5+i*1.1,TRO,PAL,26,3.6)) for i in range(5)];random.seed(44);np_=0
for _ in range(5000):
    y=42+390*random.random()**.8;x=random.uniform(-1,1)*(y*.72+14)
    if abs(x-xs(min(y,330)))<5 or not all((x-a)**2+(y-b)**2>(c_*.86+.6)**2 for a,b,c_ in OCC):continue
    if noise.noise(Vector((x/38,y/38,7)))<-.05 and y<300:continue
    z=hf(x,y);put(random.choice(PA_),(x,y,z-.2),(0,0,random.uniform(0,6.3)),random.uniform(.8,1.35));np_+=1
    if random.random()<.6:put(random.choice(BUI),(x+1.5,y-1,z-.3),(0,0,1),random.uniform(.5,1.))
    if np_>520:break
for x,y,s in((29,43,1.2),(-21.5,38,1.2),(1.2,37.5,.95)):put(PA_[1],(x,y,hf(x,y)-1.5),(0,0,x),s)
for x,y,h,w in((-38,95,30,5.5),(47,120,34,6),(-75,190,40,7),(-24,215,30,6),(118,215,44,8),(-130,300,52,9),(8,300,34,6.5),(-60,330,44,8)):tourvent((x,y,hf(x,y)-2),w,h,MU[int(x)%3],int(y)%7) # grandes tours a vent
for x,y,r,h in((-52,132,5,17),(70,158,6,20),(-98,238,7,24)):pigeonnier((x,y,hf(x,y)),r,h)
# ---------- montagne de jardins suspendus
JX,JY=78,520;Z0=2.;CH=[];ZM=bruite('zig',(.42,.25,.145),(.68,.46,.29),.10,.95,.7,.5,(1,1,2.2),.3,.72)
random.seed(77);HT=[24,23,22,20,18,17];z=Z0;W=250;D=150;nv=0;GF=[feuil('flA',(.07,.15,.025),(.24,.33,.06),.5),feuil('flB',(.05,.13,.04),(.17,.28,.08),.5),FEU[2],feuil('flC',(.45,.20,.03),(.75,.42,.08),.5)];GA=[couronne(7,6,3000,1.15,GF[i%2]) for i in range(5)]+[couronne(5,4,2200,1.,GF[2]),couronne(5,4,2200,1.,GF[3])]
AR=[g_(lambda f_=f_:baie(5.2,10.5,f_,BLA,.9,.8)) for f_ in(NOI,LUM)]
for t,h in enumerate(HT):
    ox,oy=JX+t*3.5,JY+t*7
    put(argile(W,D,h,ZM,t*3+1,2.2,3.0,3.,3.2,.9,2.2),(ox,oy,z-.5))
    yf=oy-D/2;nb=int(W/11)
    for k in range(nb+1): # contreforts et arcs
        x=ox-W/2+2+k*(W-4)/nb;put(argile(2.8,3.4,h+1.2,ZM,k,0,.9,.6,2.,.25),(x,yf-.6,z-.5))
        if k<nb:put(AR[1 if random.random()<.16 else 0],(x+(W-4)/nb/2,yf-.25+.15*0,z+1.5+(h-20)*.2),(0,0,0),(1,3.6,h/23.*1.12))
    for sx in(-1,1):
        for k in range(int(D/12)):put(AR[0],(ox+sx*(W/2+.1),yf+8+k*12,z+2),(0,0,sx*math.pi/2),(1,3,h/23.))
    zt=z+h
    for k in range(int(W/3.0)): # jardins en bord de terrasse, retombees
        x=ox-W/2+4+random.random()*(W-8);yy=yf+random.uniform(3.5,11);r=random.random()
        if r<.30:put(random.choice(PA_),(x,yy,zt-.5),(0,0,random.uniform(0,6)),random.uniform(1.0,1.7))
        elif r<.86:put(random.choice(GA),(x,yy,zt-.6),(0,0,random.uniform(0,6)),(random.uniform(.5,1.1),)*2+(random.uniform(.6,1.5),))
        if random.random()<.55:
            g=random.choice(GA);l=random.uniform(4,h*.75);put(g,(x,yf+.3,zt+.8),(0,0,0),(random.uniform(.3,.7),.28,-l/6.));put(g,(x,yf-.2,zt+1.),(0,0,1),(.6,.4,.3))
    for sx in(-1,1):
        for k in range(12):put(random.choice(GA),(ox+sx*(W/2-random.uniform(4,9)),yf+random.random()*D,zt-.6),(0,0,random.uniform(0,6)),random.uniform(.6,1.2))
    if t in(1,2,3,4):CH.append((px((ox+(-W*.27,W*.20,-W*.10,W*.30)[t-1],yf-2.5,zt+.8)),px((ox+(-W*.27,W*.20,-W*.10,W*.30)[t-1],yf-4,z+1)),t))
    z=zt-.5;W-=40;D-=20
tx,ty=JX+21,JY+42 # temple du sommet
put(argile(34,22,13,MU[3],5,1.4,1.,1.5,2.,.3,1.),(tx,ty,z))
for k in range(6):put(AR[k%2],(tx-13.5+k*5.4,ty-11.1,z+.3),(0,0,0),(.72,2,.92))
tourne([(10.5,13),(10.6,18),(10,18.6)]+[(10.2*math.cos(a)**.85,18.5+12.5*math.sin(a)) for a in np.linspace(0,1.54,18)],TUR,(tx,ty,z),48);tourne([(.5,0),(1.1,1.4),(.4,2.6),(.8,3.6),(.05,7)],OR,(tx,ty,z+30.6),12)
for sx in(-1,1):tourvent((tx+sx*21,ty+2,z-1),6,26,MU[3],1)
print('sommet',px((tx,ty,z+31)),'base',px((JX,JY-75,2)))
# ---------- desert et mesas
ME=roc_mat('mesa',(.34,.13,.07),(.64,.33,.18),.020,(.60,.42,.27),1.0,.3,.9,6,None,None,4.5)
def mesa(x,y,rx,ry,h,sd):
    def hz(a):return 0
    n=300;M=90;V=[];F=[]
    for j in range(M):
        u=j/(M-1)
        for k in range(n):
            a=2*math.pi*k/n;c_,s_=math.cos(a),math.sin(a);q=Vector((c_*2.2+sd,s_*2.2,0));r=1+.34*noise.noise(q)+.13*(1-abs(noise.noise(q*3.3))*2)+.05*noise.noise(q*11+Vector((0,0,u*3)))
            if u<.35:v=u/.35;rr=r*(1.55-.45*v**.6);z=h*.38*v**1.3
            else:v=(u-.35)/.65;rr=r*(1.08-.10*v-.035*noise.noise(Vector((v*7,sd,k*.004)))*2-.05*(int(v*5)/5));z=h*(.38+.62*min(1,v*1.12))
            if u>.96:rr*=.80 if j==M-1 else .93
            V.append((x+c_*rx*rr,y+s_*ry*rr,z-8))
    for j in range(M-1):F+=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for k in range(n)]
    F.append(tuple((M-1)*n+k for k in range(n)));put(mk(V,F,ME,True))
for a in((-900,2100,190,170,330,1.3),(-560,2500,120,110,300,4.1),(-330,2300,46,44,235,5.5),(-205,2900,270,200,215,7.7),(470,3000,130,110,300,3.3),(760,2700,250,200,235,9.2),(1290,2500,150,140,390,2.9),(1560,2500,90,80,300,6.7),(-1500,2600,260,200,420,8.8),(-620,5200,900,400,330,6.1),(1300,5600,1000,400,300,4.7)):mesa(*a)
SA=bruite('sable',(.50,.33,.20),(.68,.48,.31),.01,.95,.6,2);grille(lambda x,y:1+9*noise.noise(Vector((x/240,y/170,1)))+3*noise.noise(Vector((x/60,y/45,3)))-6*(y<640),SA,-6000,6000,560,9000,260,260)
for _ in range(260): # palmeraie au pied des jardins et dans la plaine
    x=random.uniform(-330,420);y=random.uniform(440,900);put(random.choice(PA_),(x,y,hf(x,y)*(y<500)+1),(0,0,random.uniform(0,6)),random.uniform(1.1,1.9))
FUM=[(px((x,y,hf(x,y)+z)),y) for x,y,z in((-29,62,9),(38,84,9),(-58,150,9),(66,176,9),(-12,128,9),(-110,260,8),(150,300,8))];json.dump([CH,FUM],open('s14/chutes.json','w'))
soleil((.80,.27,-.40),5.2,(1,.70,.40),.012)
if W0!=['geo']:rendre('s14',W0)
masque('s14','masque',{'et':(1,0,0),'fl':(0,1,0)})
