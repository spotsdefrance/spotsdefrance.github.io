import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
import json
T0=time.time()
# Ville-jardin dans un cratere lunaire : terrasses plantees en amphitheatre, tours, parc et etang, coupole, sol gris au soleil rasant
CAMZ=47.;SH=-.078;cam.shift_y=SH;cam.angle=math.radians(66);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.36,.52,.95,1);bg.inputs[1].default_value=.34
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
CX,CY=0.,285.;RR=[118,143,167,191,216,240,272,293];HZ=[6.5*k for k in range(8)]
def rk(k,th):return RR[k]+(0 if k>=5 else (3.2*math.sin(3*th+k*1.7)+2.0*math.sin(7*th+k*.9)))*(1 if k<4 else .6)
def pol(r,th,z=0.):return Vector((CX+r*math.cos(th),CY+r*math.sin(th),z))
# ---------- matieres
BL=teinte(bruite('bl',(.62,.62,.63),(.80,.79,.77),.35,.55,.12,.02,(1,1,.4)),.49,.51,.9,1.06);BC=bruite('bc',(.62,.55,.46),(.74,.67,.57),.6,.6,.2,.02);GRI=base('gri',(.10,.105,.12),.45);VER=base('ver',(.045,.085,.115),.10)
L1=base('l1',(.9,.6,.3),.4,(1,.54,.20),1.5);L2=base('l2',(.9,.8,.6),.4,(1,.72,.42),1.05);L3=base('l3',(.9,.5,.2),.4,(1,.44,.14),.9);LAM=base('lam',(1,.8,.5),.4,(1,.62,.28),7);CYA=base('cya',(.2,.7,.8),.2,(.10,.62,.75),1.1)
GAZ=bruite('gazon',(.040,.080,.022),(.115,.165,.050),.9,.95,.9,.12);DAL=bruite('dalle',(.40,.38,.35),(.58,.55,.50),.8,.8,.3,.03);BO=bruite('bois',(.20,.105,.05),(.38,.22,.11),1.6,.6,.3,.02,(1,6,1));TRO=bruite('tro',(.06,.04,.03),(.16,.11,.08),3,.9,.8,.05)
FE=[feuil('flv0',(.030,.095,.020),(.13,.24,.045)),feuil('flv1',(.022,.075,.035),(.075,.18,.07)),feuil('flv2',(.08,.13,.02),(.24,.28,.05)),feuil('flr',(.36,.05,.10),(.70,.22,.30)),feuil('flo',(.42,.16,.02),(.70,.36,.06)),feuil('flb',(.62,.55,.50),(.85,.80,.76)),feuil('flm',(.17,.06,.26),(.40,.22,.55))]
def buisson(R_,H_,n,l,m):return couronne(R_,H_,n,l,m)
BU=[buisson(1.,.9,700,.28,FE[i%3]) for i in range(5)]+[buisson(1.,.8,700,.24,FE[i]) for i in(3,4,5,6)]
BUM=[buisson(1.,.9,185,.46,FE[i%3]) for i in range(5)]+[buisson(1.,.8,185,.40,FE[i]) for i in(3,4,5,6)]
COU=[couronne(2.6,2.3,2600,.42,FE[i]) for i in(0,1,2,0,1)]+[couronne(2.4,2.0,2400,.36,FE[3]),couronne(2.4,2.0,2400,.36,FE[4])]
def arbre(i,h,m):
    random.seed(40+i)
    def f():
        P=[Vector((.25*math.sin(t*3+i),.2*math.sin(t*4),h*.62*t)) for t in np.linspace(0,1,8)];tube(P,[.17*h/6*(1-.45*t) for t in np.linspace(0,1,8)],TRO,9)
        for k in range(5):
            a=k*1.257+random.uniform(-.3,.3);q=P[-2]+Vector((math.cos(a)*h*.22,math.sin(a)*h*.22,h*random.uniform(.10,.24)));tube([P[-3],P[-2].lerp(q,.5)+Vector((0,0,-.1)),q],[.09,.07,.04],TRO,6);put(m,q-Vector((0,0,.5)),(0,0,k),h/6*random.uniform(.55,.72))
        put(m,P[-1]+Vector((0,0,h*.13)),(0,0,2),h/6*.75)
    return groupe(f)
AR=[arbre(i,h,COU[i]) for i,h in enumerate((7,6,6.5,8.5,5.5,4.6,4.8))]
def cypres(i):
    random.seed(i);V=[];F=[]
    for _ in range(3600):
        u=random.random()**.9;z=.4+8*u;r=(1-u)**.7*min(1,u*7+.4)*.95;a=random.uniform(0,6.283);d=Vector((math.cos(a),math.sin(a),1.1)).normalized();feuille(V,F,Vector((math.cos(a)*r*random.uniform(.75,1.),math.sin(a)*r*random.uniform(.75,1.),z)),(d+rv()*.35).normalized(),Vector((0,0,1)),.42,.11)
    return mk(V,F,FE[1])
CY_=[cypres(i) for i in range(2)]
# ---------- facades : modules de 2 niveaux, tournes vers -y
def module(i,w=8.2,h=6.5):
    random.seed(200+i)
    def f():
        for z in(0,h/2):
            boite((0,1.,z),(w,4.4,.32),BL);nb=random.choice((3,4));sty=random.random()
            if z>0:
                for q in range(17):boite((-w/2+.25+q*(w-.5)/16,-1.12,z+.3),(.035,.035,.75),GRI) if sty<.5 else None
                if sty>=.5:boite((0,-1.12,z+.3),(w-.1,.05,.75),VER)
                boite((0,-1.12,z+1.05),(w,.10,.07),BL)
            for q in range(nb):
                x=-w/2+(q+.5)*w/nb;ww=w/nb-.22;m=random.choice((L1,L2,L3,VER,VER,VER,VER,VER,VER));boite((x,.62,z+.32),(ww,.08,h/2-.45),m);boite((x+ww/2+.1,.52,z+.32),(.14,.3,h/2-.4),BL)
                if m is not VER:
                    if random.random()<.5:boite((x-ww*.3,.55,z+.32),(ww*.3,.05,h/2-.45),BC)
                    if random.random()<.45:put(BUM[random.randrange(5)],(x+ww*.2,.45,z+.8),(0,0,q),(.32,.12,.6))
                    boite((x,.55,z+.32+(h/2)*.42),(ww,.05,.05),BL)
            if random.random()<.75: # bacs plantes
                n=random.randrange(2,5);c0=random.uniform(-w*.3,w*.3)
                for q in range(n):x=c0+(q-n/2)*.9;x=max(-w/2+.5,min(w/2-.5,x));put(BUM[random.randrange(9)],(x,-1.0,z+.75),(0,0,q),(.62,.5,.6));put(BUM[random.randrange(3)],(x,-1.25,z+.65),(0,0,q),(.5,.16,-random.uniform(.6,1.8)))
        boite((0,.8,h-.12),(w,4.6,.34),BL)
    return groupe(f)
MO=[module(i) for i in range(18)]
def escalier(w=8.2,h=6.5): # montee entre deux terrasses, bordee de verdure
    def f():
        boite((0,2.6,0),(w,1.6,h),BC)
        for k in range(26):boite((0,-4+k*.24+0,0),(2.8,.26,h*(k+1)/26),DAL)
        for s in(-1,1):
            boite((s*1.7,-1,0),(.3,6.4,h*.5),BL)
            for k in range(9):put(BU[(k*3)%9],(s*random.uniform(2.3,3.6),1.6-k*.6,h*(1-k/10)-.6),(0,0,k),random.uniform(.8,1.3))
    return groupe(f)
ESC=escalier()
random.seed(9)
for k in range(1,8): # anneaux : facade au rayon rk(k), de HZ[k-1] a HZ[k]
    th=0;
    while th<2*math.pi-.012:
        r=rk(k,th);da=8.2/r;t=th+da/2;p=pol(rk(k,t),t)
        front=(p.y<30 and abs(p.x)<70 and k>=6)
        if not front:
            m=ESC if random.random()<.05 else random.choice(MO);dr=(rk(k,t+.01)-rk(k,t-.01))/.02/r;put(m,(p.x,p.y,HZ[k-1]),(0,0,t-math.pi/2+math.pi-math.pi-math.atan(dr)),(1.012,1,1))
        th+=da
def anneau(a,b_,z,m,n=720): # couronne plate entre deux rayons fonctions de th
    V=[];F=[]
    for i in range(n):t=2*math.pi*i/n;V+=[tuple(pol(a(t),t,z)),tuple(pol(b_(t),t,z))]
    F=[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1)[::-1] for i in range(n)];o=put(mk(V,F,m));return o
for k in range(0,7):
    a=(lambda t,k=k:rk(k,t));b_=(lambda t,k=k:rk(k+1,t));z=HZ[k]
    anneau(lambda t:a(t)-1.2,lambda t:b_(t)+2,z+.20,GAZ)
    anneau(lambda t:a(t)*.0+b_(t)-3.4,b_,z+.26,DAL);anneau(lambda t:a(t)+7.4+1.8*math.sin(t*9+k),lambda t:a(t)+9.4+1.8*math.sin(t*9+k),z+.25,DAL)
    if k: # muret-jardiniere au bord
        V=[];F=[];n=720
        for i in range(n):
            t=2*math.pi*i/n
            for q,zz in((-1.25,-.2),(-1.25,.95),(-.1,.95),(-.1,.1)):V.append(tuple(pol(a(t)+q,t,z+zz)))
        put(mk(V,[(i*4+j,((i+1)%n)*4+j,((i+1)%n)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],BL))
def vis(p):return p.y>6 and abs(p.x)<(p.y+12)*.72
random.seed(3);LP=[]
def lampe(p,h=.9,lum=True):p=Vector(p);tourne([(.07,0),(.07,h),(.15,h+.02),(.15,h+.06)],GRI,p,8);tourne([(.13,h+.06),(.13,h+.26),(.02,h+.28)],LAM,p,8,1,False);LP.append(p+Vector((0,0,h+.35))) if lum else 0
def pavillon(i,r=4.2): # petite maison ronde, hublots allumes, toit plante
    random.seed(60+i)
    def f():
        pr=[(r*.97,0),(r,1.),(r*.985,2.2),(r*.90,3.1),(r*.72,3.8)];tourne(pr,BL,n=48);tourne([(r*.72,3.8),(r*.80,4.02),(r*.70,4.10),(r*.66,3.9),(0,3.95)],BL,n=48)
        for k in range(16):a=k*.392;q=random.uniform(.1,.55)*r;put(BU[random.randrange(9)],(math.cos(a)*q,math.sin(a)*q,3.85),(0,0,a),random.uniform(.7,1.1))
        for k in range(8):
            a=k*math.pi/4+.1;n_=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));R1=.62
            if k%4==0: # porte
                M_=[tuple(n_*(r*1.012)+t*x+Vector((0,0,z))) for x,z in arc_pts(1.3,2.35)];put(mk(M_,[tuple(range(len(M_)))],L3));tube([Vector(q)+n_*.03 for q in M_],[.09]*len(M_),BO,6);barre(n_*(r*1.02)+Vector((0,0,.0)),n_*(r*1.02)+Vector((0,0,2.3)),.04,BO,5);barre(n_*(r*1.02)-t*.65+Vector((0,0,1.35)),n_*(r*1.02)+t*.65+Vector((0,0,1.35)),.035,BO,5);boite(n_*(r+.7)+Vector((0,0,.02)),(1.8,1.6,.12),DAL,a);continue
            c_=n_*(r*1.0+.03)+Vector((0,0,1.55));put(mk([tuple(c_+t*R1*math.cos(q)+Vector((0,0,R1*math.sin(q)))) for q in np.linspace(0,6.283,25)[:-1]],[tuple(range(24))],random.choice((L1,L2,L1,VER))))
            tube([c_+n_*.03+t*R1*math.cos(q)+Vector((0,0,R1*math.sin(q))) for q in np.linspace(0,6.283,25)],[.075]*25,BL,6)
    return groupe(f)
PV=[pavillon(i,r) for i,r in enumerate((4.2,3.6,4.6))]
def serre(r=3.6): # serre a facettes
    def f():
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r);o=bpy.context.object;me=o.data
        E=[(me.vertices[e.vertices[0]].co.copy(),me.vertices[e.vertices[1]].co.copy()) for e in me.edges];bpy.data.objects.remove(o)
        for a,b_ in E:
            if min(a.z,b_.z)>-.4:barre(a,b_,.055,BL,5)
        tourne([(r*1.0,-.3),(r*1.03,.35),(r*.95,.36)],BL,n=30)
        for k in range(26):a=k*2.4;q=r*.8*math.sqrt(k/26);put(BU[k%9],(math.cos(a)*q,math.sin(a)*q,.2),(0,0,a),random.uniform(.6,1.));
        put(AR[4],(0,0,0),(0,0,0),.52)
    return groupe(f)
SE=serre()
def transat(m):
    def f():
        for s in(-1,1):barre((s*.32,-.9,.32),(s*.32,.35,.32),.03,BO,5);barre((s*.32,.35,.32),(s*.32,.95,.95),.03,BO,5);barre((s*.32,-.8,0),(s*.32,-.8,.32),.03,BO,5);barre((s*.32,.4,0),(s*.32,.4,.32),.03,BO,5)
        put(mk([(-.32,-.9,.34),(.32,-.9,.34),(.32,.35,.30),(-.32,.35,.30),(.32,.95,.97),(-.32,.95,.97)],[(0,1,2,3),(3,2,4,5)],m))
    return groupe(f)
TO=[etoffe('to0',(.70,.30,.06)),etoffe('to1',(.05,.30,.34)),etoffe('to2',(.78,.70,.58))];TA=[transat(m) for m in TO]
def table(p):
    p=Vector(p);tourne([(.32,0),(.05,.06),(.05,.70),(.75,.72),(.75,.77),(0,.78)],BL,p,24)
    for k in range(4):a=k*1.571+.5;q=p+Vector((math.cos(a)*1.15,math.sin(a)*1.15,0));tourne([(.20,0),(.05,.05),(.05,.40),(.26,.43),(.27,.50),(0,.51)],TO[k%3],q,14)
    tourne([(.09,.78),(.11,.95),(.03,1.0)],LAM,p,10);tourne([(.16,.78),(.18,.86),(0,.84)],TO[0],p+Vector((.38,.1,0)),12)
def lunette(p,rz=0.): # telescope sur trepied, tourne vers la planete
    p=Vector(p);h=p+Vector((0,0,1.45))
    for k in range(3):a=k*2.094+.4;barre(h,p+Vector((math.cos(a)*.6,math.sin(a)*.6,0)),.035,BO,6)
    d=Vector((.30,1,.42)).normalized();barre(h-d*.85,h+d*.95,.13,BL,16);barre(h+d*.9,h+d*1.25,.17,GRI,16);barre(h-d*1.1,h-d*.8,.06,GRI,10);barre(h+Vector((-.17,-.4,.0)),h+Vector((-.17,.25,.26)),.035,GRI,8)
# ---------- jardins des terrasses
OCC=[]
libre=lambda x,y,r:all((x-a)**2+(y-b)**2>(r+c_)**2 for a,b,c_ in OCC)
def garnit(k,n):
    for _ in range(n):
        t=random.uniform(0,2*math.pi);a,b_=rk(k,t),rk(k+1,t);u=random.random();r=a+1.2+u*(b_-a-6.);p=pol(r,t,HZ[k]+.2)
        if not vis(p) or (k==5 and p.y<52 and abs(p.x)<44) or (k==6 and p.y<48):continue
        path=abs(r-(a+8.4+1.8*math.sin(t*9+k)));q=random.random();d=p.y
        if q<.045 and libre(p.x,p.y,5.5) and b_-a>18:put(PV[random.randrange(3)],p,(0,0,t+math.pi/2+random.uniform(-.6,.6)));OCC.append((p.x,p.y,5.5))
        elif q<.058 and libre(p.x,p.y,4.5):put(SE,p,(0,0,q*99));OCC.append((p.x,p.y,4.5))
        elif path<1.4 or not libre(p.x,p.y,1.2):
            if path<1.4 and q>.9:lampe(p,.9,d<170)
        elif q<.36:put(AR[random.randrange(7)] if random.random()<.6 else AR[random.randrange(4)],p,(0,0,random.uniform(0,6)),random.uniform(.7,1.15));OCC.append((p.x,p.y,1.3))
        elif q<.46:put(random.choice(CY_),p,(0,0,q*50),random.uniform(.6,1.));OCC.append((p.x,p.y,.7))
        elif q<.94:put(BU[random.randrange(9)],p,(0,0,q*70),random.uniform(.7,1.7))
        else:put(random.choice(TA),p,(0,0,t+math.pi/2+random.uniform(-.5,.5)))
for k,n in((1,900),(2,1000),(3,1100),(4,1500),(5,1700),(6,900)):garnit(k,n)
for k in range(1,7): # verdure des murets, retombees
    a=0
    while a<2*math.pi:
        a+=random.uniform(.5,2.4)/RR[k];p=pol(rk(k,a)-.65,a,HZ[k]+.85)
        if not vis(p) or random.random()<.22:continue
        put(BU[random.randrange(9) if random.random()<.45 else random.randrange(3)],p,(0,0,a*30),(random.uniform(.6,1.1),random.uniform(.5,.8),random.uniform(.5,.9)))
        if random.random()<.55:q=pol(rk(k,a)-1.3,a,HZ[k]+.9);put(BU[random.randrange(3)],q,(0,0,a+math.pi/2),(random.uniform(.6,1.2),.28,-random.uniform(1.2,3.6)))
for _ in range(900): # couronnement : arbres et pavillons sur le dernier toit
    t=random.uniform(0,6.283);r=random.uniform(294,301);p=pol(r,t,HZ[7]+.1);q=random.random()
    if not vis(p) or p.y<70 or noise.noise(Vector((t*9,1,1)))<-.15:continue
    put(PV[_%3] if q<.03 else AR[random.randrange(7)] if q<.55 else random.choice(CY_) if q<.70 else BU[random.randrange(9)],p,(0,0,t+1.57),random.uniform(.7,1.4))
def lierre(x,y,r_):
    st=random.getstate();random.seed(5)
    for q in range(5):
        a=(-2.55,-1.05,-.72,-2.2,-.35)[q];h=random.uniform(1.4,3.3)
        for k in range(int(h*7)):z=k/7;aa=a+.16*noise.noise(Vector((z*.9,q*3,1)))+random.uniform(-.05,.05)*(1+z*.6);s=random.uniform(.20,.38);put(BU[random.choice((0,1,2,1,3 if q%2 else 7))],(x+math.cos(aa)*r_*.99,y+math.sin(aa)*r_*.99,HZ[5]+.2+z),(random.uniform(-.4,.4),0,k),(s,s*.8,s))
    o=put(groupe(lambda:(boite((0,0,.42),(1.9,.5,.08),BO),boite((-.75,0,0),(.09,.42,.42),BO),boite((.75,0,0),(.09,.42,.42),BO),boite((0,.24,.55),(1.9,.06,.42),BO))),(x+3.6,y-3.9,HZ[5]+.2),(0,0,.75));random.setstate(st)
# ---------- premier plan : le jardin des voisins, juste en dessous
Z5=HZ[5]+.2;random.seed(14)
put(PV[2],(-18.6,38.6,Z5),(0,0,.30),.95);lierre(-18.6,38.6,4.6*.95);put(SE,(24.5,41,Z5),(0,0,.4),1.1);point((24.5,41,Z5+2.4),260,(1,.62,.30),.6)
DEK=[boite((0,0,-50),(.34,7.,.10),BO).data];
for k in range(30):put(DEK[0],(-5.3+k*.37,36.8+.0,Z5+.02),(0,0,0))
lunette((-3.6,38.2,Z5+.1));table((.6,36.6,Z5+.1));put(TA[0],(3.9,38.0,Z5+.1),(0,0,.35+math.pi));put(TA[1],(5.0,36.9,Z5+.1),(0,0,.5+math.pi))
def bassin(p,rx,ry): # bassin a contour souple, lueur douce
    p=Vector(p);n=60;f_=lambda q,s:(math.cos(q)*rx*(1+.16*math.sin(2*q+.6))*s,math.sin(q)*ry*(1+.12*math.sin(3*q))*s);V=[];
    for s,z in((1.13,0),(1.12,.22),(1.0,.22),(1.0,.10)):V+=[tuple(p+Vector((*f_(2*math.pi*k/n,s),z))) for k in range(n)]
    put(mk(V,[(a*n+k,a*n+(k+1)%n,(a+1)*n+(k+1)%n,(a+1)*n+k) for a in range(3) for k in range(n)],DAL));put(mk(V[3*n:],[tuple(range(n))],EAUB))
    for k in range(16):a=k*.393+.1;x,y=f_(a,1.13+.10*random.random());put(BU[random.choice((0,1,2,8,7,3))],p+Vector((x,y,0)),(0,0,a),random.uniform(.45,.85)) if math.sin(a)>-.75 else None
    for k in range(9):a=random.uniform(0,6.28);x,y=f_(a,random.uniform(.3,.85));o=tourne([(0,.012),(random.uniform(.16,.3),.012)],FE[1],p+Vector((x,y,.10)),12);tourne([(.03,.02),(.10,.10),(.02,.12)],FE[3+2*(k%2)],p+Vector((x,y,.10)),7) if k%3==0 else None
EAUB=bruite('eaub',(.010,.10,.12),(.02,.17,.19),.8,.05,.10,.02);bassin((13.6,38.5,Z5),4.6,3.0)
for x,y,i,s in((-9.4,42.2,5,1.05),(20.0,34.5,6,1.1),(-28.5,41.5,3,.95),(31.5,37,0,1.),(9.0,43.4,1,.62),(-13.2,33.2,2,.7),(36,44,5,1.0)):put(AR[i],(x,y,Z5),(0,0,x),s)
def touffe(sd):
    random.seed(sd);V=[];F=[]
    for _ in range(46):
        a=random.uniform(0,6.283);q=random.random()*.26;p=Vector((math.cos(a)*q,math.sin(a)*q,0));h=random.uniform(.12,.30);l=Vector((random.gauss(0,.09),random.gauss(0,.09),h));s=Vector((math.sin(a*3),math.cos(a*3),0))*.013;b=len(V);V+=[tuple(p-s),tuple(p+s),tuple(p+l*.6+s*.7),tuple(p+l),tuple(p+l*.6-s*.7)];F.append((b,b+1,b+2,b+3,b+4))
    return mk(V,F,HE)
HE=feuil('flh',(.05,.10,.022),(.16,.22,.055),.4);TF=[touffe(i) for i in range(5)];random.seed(41)
def occupe(x,y,m=0.):return (abs(x-.1)<5.9+m and 33.2-m<y<40.5+m) or math.hypot(x+18.6,y-38.6)<4.9+m or math.hypot((x-13.6)/(5.5+m),(y-38.5)/(3.7+m))<1 or math.hypot(x-24.5,y-41)<4.2+m
for _ in range(9000): # herbe haute par endroits
    x=random.uniform(-34,36);y=random.uniform(30.5,44.4)
    if occupe(x,y) or random.random()>.42+1.3*noise.noise(Vector((x/3.,y/2.2,6))):continue
    if 37.0-.0*x<y<38.6 and -13<x<-5:continue
    put(TF[_%5],(x,y,Z5),(0,0,_),random.uniform(.6,1.25))
zones=((-13.2,41.5,4.6,1.3,(3,7,3,5)),(-9.5,35.0,2.6,1.4,(8,8,7,8)),(-1.,42.6,7.5,.9,(6,5,6,7)),(8.4,41.8,2.2,1.6,(8,7,8)),(8.2,34.4,1.6,1.5,(5,5,6)),(17.2,34.6,3.6,1.2,(7,3,7,5)),(27.5,35.6,4.5,1.4,(8,3,8)),(-24.5,33.2,3.5,1.6,(6,6,5)),(-1.5,32.2,5.2,.55,(7,8,7,3)),(32,42.4,5,1.3,(6,3,7)),(-13.5,34.2,1.5,1.,(5,6)))
for zx,zy,rx,ry,cs in zones: # massifs composes
    for k in range(int(20+rx*ry*7)):
        a=random.uniform(0,6.283);q=math.sqrt(random.random());x,y=zx+rx*q*math.cos(a),zy+ry*q*math.sin(a)
        if occupe(x,y,-.1) and not 40.4<y:continue
        i_=cs[int((noise.noise(Vector((x/1.7,y/1.3,zx)))*.9+.5)*len(cs))%len(cs)] if random.random()<.62 else random.randrange(3)
        s=random.uniform(.26,.58);put(BU[i_],(x,y,Z5-.04),(0,0,k),(s,s,s*random.uniform(.8,1.5)))
for k in range(26): # pas japonais
    u=k/25;x=-6.4-7.4*u;y=37.6+.8*math.sin(u*3.1);put(boite((0,0,-60),(.52,.80,.05),DAL).data,(x,y,Z5+.02),(0,0,random.uniform(-.3,.3)),random.uniform(.8,1.1)) if k%2==0 else None
for k in range(12):x=6.6+k*.32;y=37.0+.25*math.sin(k*.6);put(boite((0,0,-60),(.52,.80,.05),DAL).data,(x,y,Z5+.02),(0,0,random.uniform(-.3,.3)),.9) if k%2==0 and x<8.4 else None
for x,y in((-6.3,33.6),(-6.2,40.4),(6.6,34.2),(6.5,40.6),(-12.6,38.6),(18.6,41.6),(-26,36),(30,33.5)):lampe((x,y,Z5),1.0)
P=[Vector((-6.2,40.4,Z5+3.1)),Vector((6.5,40.6,Z5+3.1))]
for q in P:barre(q-Vector((0,0,3.1)),q,.05,BO,6)
G=[P[0].lerp(P[1],t)-Vector((0,0,3.2*t*(1-t))) for t in np.linspace(0,1,27)];tube(G,[.014]*27,GRI,4)
for q in G[2:-1:2]:tourne([(.02,0),(.085,-.07),(.085,-.15),(.01,-.22)],LAM,q,8)
point((0,37.5,Z5+2.4),130,(1,.58,.25),.8)
# ---------- parc central : pelouse, etang, chemins
def pdist(x,y):return ((x-18)/46)**2+((y-250)/30)**2+.35*noise.noise(Vector((x/22,y/22,5)))
def chemin(x,y):
    q=x+22*math.sin(y/38.)+30;r=y-262-26*math.sin(x/45.+1);e=abs(math.sqrt(max(0,pdist(x,y)))-1.32)*30;return min(abs(q),abs(r),e)
def hp(x,y):e=pdist(x,y);return (2.2*noise.noise(Vector((x/38,y/38,2)))+1.2)*ss(1.2,2.6,e)-1.6*(1-ss(.85,1.25,e))+.15
PM=base('parc',(.1,.2,.05),.95);nt=PM.node_tree;at=N(PM,'ShaderNodeVertexColor');at.layer_name='c';no=N(PM,'ShaderNodeTexNoise',Scale=.5,Detail=8);g=N(PM,'ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],no.inputs['Vector']);hs=N(PM,'ShaderNodeHueSaturation');mr=N(PM,'ShaderNodeMapRange');mr.inputs['To Min'].default_value=.5;mr.inputs['To Max'].default_value=1.5;nt.links.new(no.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],hs.inputs[2]);nt.links.new(at.outputs[0],hs.inputs[4]);nt.links.new(hs.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
o=grille(hp,PM,-125,125,CY-125,CY+125,320,320);C=[]
for v in o.data.vertices:
    x,y,_=v.co;d=chemin(x,y);e=pdist(x,y);C.append((.44,.40,.33,1) if d<1.7 else (.36,.31,.22,1) if e<1.16 else (.055,.13,.028,1))
ca=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.array(C,'f4').ravel())
EAU=bruite('eau',(.008,.055,.070),(.015,.085,.10),.05,.04,.04,.05);put(mk([tuple(pol(RR[0]-3,2*math.pi*k/64,-.35)) for k in range(64)],[tuple(range(64))],EAU))
random.seed(22)
for _ in range(1500):
    t,r=random.uniform(0,6.283),112*math.sqrt(random.random());p=pol(r,t);e=pdist(p.x,p.y);d=chemin(p.x,p.y)
    if e<1.25 or d<2.6 or abs(p.y-215)<4 or noise.noise(Vector((p.x/19,p.y/19,8)))<-.12:continue
    p.z=hp(p.x,p.y);q=random.random();put(AR[random.randrange(7)] if q<.55 else random.choice(CY_) if q<.68 else BU[random.randrange(9)],p,(0,0,q*60),random.uniform(.9,1.6))
for _ in range(700):
    t,r=random.uniform(0,6.283),110*math.sqrt(random.random());p=pol(r,t)
    if 1.8<chemin(p.x,p.y)<2.4 and pdist(p.x,p.y)>1.25 and libre(p.x,p.y,6):p.z=hp(p.x,p.y);lampe(p,2.8,True);OCC.append((p.x,p.y,6))
# kiosque sur l'etang
def kiosque():
    tourne([(6,-1),(6,.5),(5.6,.5),(0,.5)],BL,n=40);tourne([(6.4,4.6),(6.6,4.9),(4,6.2),(1.4,7.0),(.1,8.2)],BL,n=40);tourne([(1.6,.5),(1.6,.9),(0,.9)],L2,n=24)
    for k in range(10):a=k*.628;barre((5.5*math.cos(a),5.5*math.sin(a),.5),(5.5*math.cos(a),5.5*math.sin(a),4.7),.13,BL,8)
    for k in range(20):boite((0,-6-k*1.,.25),(2.2,.95,.12),BO)
put(groupe(kiosque),(12,243,0),(0,0,-.3),1.15);point((12,243,4),700,(1,.6,.28),1.)
# ---------- tours
def tour(x,y,h,r0,sd,tw=.02,el=.72,forme=0):
    random.seed(sd);n=44;he=3.6;nf=int(h/he);JT=[]
    def f():
        VS=[];FS=[];VG=[];FG=[];mg=[];VM=[]
        for i in range(nf+1):
            u=i/nf;r=r0*((1+.22*math.sin(u*5.2+sd))*(1-.42*u**2.2) if forme==0 else (1.25-.75*u+.38*math.sin(u*math.pi)**2*u) if forme==1 else (.72+.55*math.sin(math.pi*min(1,u*1.05))**1.3));a0=tw*i*5;z=i*he
            def pt(k,s,zz):a=2*math.pi*k/n;px_,py_=math.cos(a)*r*s,math.sin(a)*r*s*el;return (px_*math.cos(a0)-py_*math.sin(a0),px_*math.sin(a0)+py_*math.cos(a0),zz)
            b=len(VS)
            for s,zz in((.90,z-.02),(1.05,z+.02),(1.06,z+.32),(1.055,z+.95),(1.03,z+.95),(1.025,z+.34),(.80,z+.34)):VS+=[pt(k,s,zz) for k in range(n)]
            FS+=[(b+q*n+k,b+q*n+(k+1)%n,b+(q+1)*n+(k+1)%n,b+(q+1)*n+k) for q in range(6) for k in range(n)]
            if i<nf:
                b=len(VG);VG+=[pt(k,.90,z+.3) for k in range(n)]+[pt(k,.90,z+he) for k in range(n)];FG+=[(b+k,b+(k+1)%n,b+n+(k+1)%n,b+n+k) for k in range(n)]
                c0=random.random()
                for k in range(n):mg.append(random.choice((1,2,3,1)) if noise.noise(Vector((k*.42,i*.8,sd*3.3)))*1.2+.35*random.uniform(-1,1)>.42 else 0)
            if i and random.random()<.62: # etages plantes
                k0=random.randrange(n)
                for q in range(random.randrange(4,14)):p=pt((k0+q)%n,1.03,z+.7);JT.append((p,random.choice((0,1,2,0,1,2,3,4,8))))
        put(mk(VS,FS,BL,False));me=mk(VG,FG,VER);[me.materials.append(m) for m in(L1,L2,L3)];me.polygons.foreach_set('material_index',mg);put(me)
        for p,m in JT:put(BUM[m],p,(0,0,p[0]),(1.25,1.25,1.1));put(BUM[m%3],Vector(p)*1.0+Vector((p[0]*.02,p[1]*.02,.1)),(0,0,p[1]),(.8,.8,-random.uniform(.9,2.4)))
        r=r0*(.6 if forme==0 else .5 if forme==1 else .72)
        for k in range(12):a=k*2.4;q=r*.75*math.sqrt(k/12);put(COU[k%5],(math.cos(a)*q,math.sin(a)*q*el,nf*he+.3),(0,0,a),random.uniform(.6,1.)) if k<7 else None
        barre((0,0,nf*he),(0,0,nf*he+h*.16),.16,BL,8);tourne([(0,0),(.35,.35),(0,.7)],LAM,(0,0,nf*he+h*.16),8)
    put(groupe(f),(x,y,-1));print('tour',px((x,y,h)),px((x,y,0)))
tour(-64,268,101,13.5,3,.016,.74,1);tour(-27,322,80,11.5,8,.0,.85,2);tour(-112,335,66,12,5,.012,.8,0);tour(66,338,74,11,12,.014,.8,0);tour(112,300,50,10.5,17,.0,.9,2);tour(22,372,60,10,21,.01,.8,1)
def passer(a,b_,fl=2.): # passerelle couverte entre tours
    a,b_=Vector(a),Vector(b_);P=[a.lerp(b_,t)+Vector((0,0,fl*4*t*(1-t))) for t in np.linspace(0,1,20)];tube(P,[1.35]*20,BL,14);d=(b_-a).normalized();t=Vector((0,-1,0))
    tube([p+t*1.05+Vector((0,0,.25)) for p in P],[.48]*20,L2,8)
passer((-64,268,57),(-27,322,53));passer((-64,268,36),(-112,335,40),1.5)
# immeubles ronds sur les gradins des cotes et du fond
random.seed(55);n=0
for _ in range(900):
    k=random.choice((2,3,4,5,6));t=random.uniform(0,6.283);r=(rk(k,t)+rk(k+1,t))/2;p=pol(r,t)
    if p.y<95 or not vis(p) or not libre(p.x,p.y,10) or n>30:continue
    OCC.append((p.x,p.y,26));n+=1;h=random.uniform(13,30);rr=random.uniform(5.5,7.5);z0=HZ[k];co_=sc.collection.objects[-1];tour(p.x,p.y,h,rr,100+n,random.choice((0,.012)),random.uniform(.75,1),random.choice((0,1,2)));sc.collection.objects[-1].location.z=z0
# ---------- monorail
YM,ZM=205.,17.;boite((0,YM,ZM-1.1),(470,1.3,1.0),BL)
for x in range(-220,221,34):tourne([(1.3,-20),(.7,-6),(.6,-2),(1.8,-.6),(1.8,0)],BL,(x+4,YM,ZM-1.),14)
# ---------- cratere, collines et montagnes grises
REG=bruite('regolithe',(.17,.165,.16),(.38,.37,.35),.05,.97,1.,2.6);nt=REG.node_tree;g=N(REG,'ShaderNodeNewGeometry');[nt.links.new(g.outputs['Position'],n_.inputs[0]) for n_ in nt.nodes if n_.type=='MAPPING']
random.seed(6);CRA=[(random.uniform(-2600,2600),random.uniform(300,5200),14*(1/random.random())**.62) for _ in range(1100)];CRA=[(a,b,min(r,260)) for a,b,r in CRA]
CG={}
for q in CRA:
    for i in range(int((q[0]-q[2]*1.7)//200),int((q[0]+q[2]*1.7)//200)+1):
        for j in range(int((q[1]-q[2]*1.7)//200),int((q[1]+q[2]*1.7)//200)+1):CG.setdefault((i,j),[]).append(q)
def hl(x,y):
    r=math.hypot(x-CX,y-CY);t=math.atan2(y-CY,x-CX);rim=66+30*noise.noise(Vector((math.cos(t)*1.9,math.sin(t)*1.9,4)))+17*noise.noise(Vector((math.cos(t)*6,math.sin(t)*6,1)))-(22 if x<0 else -16)*ss(60,300,abs(x))
    if r<296:return 36
    if r<440:u=(r-296)/144;z=44+rim*ss(0,1,u)**.8*(1+.16*noise.noise(Vector((t*14,u*3,2))))-3*abs(noise.noise(Vector((t*40,u*2,2))))*10*u*(1-u)
    else:z=(44+rim)*(1-ss(440,900,r))+8*ss(440,900,r)
    k=ss(420,900,r);z+=k*(16*noise.noise(Vector((x/210,y/210,1)))+5*noise.noise(Vector((x/50,y/50,2))))
    if y>1500:z+=ss(1500,3800,y)*(330*max(0,.16+noise.noise(Vector((x/1150,y/1500,7)))+.42*noise.noise(Vector((x/420,y/500,9)))+.14*noise.noise(Vector((x/130,y/150,5)))))
    if r>400:
        for a,b,q in CG.get((int(x//200),int(y//200)),()):
            d=math.hypot(x-a,y-b)/q
            if d<1.7:z+=q*(.20*(min(1,d)**2.2-1)+.10*math.exp(-((d-1)/.22)**2))*min(1,(r-400)/80)
    return z+1.2*noise.noise(Vector((x/14,y/14,3)))
V=[];F=[];nt_=900;RG=[292+148*(j/70) for j in range(71)]+[440+480*(j/40)**1.3 for j in range(1,41)]
for i in range(nt_):
    for r in RG:t=2*math.pi*i/nt_;x,y=CX+r*math.cos(t),CY+r*math.sin(t);V.append((x,y,hl(x,y)))
M=len(RG);put(mk(V,[(i*M+j,i*M+j+1,((i+1)%nt_)*M+j+1,((i+1)%nt_)*M+j) for i in range(nt_) for j in range(M-1)],REG,True))
def lointain():
    V=[];nx,ny=640,420
    for j in range(ny):
        y=1080+7200*(j/(ny-1))**1.9
        for i in range(nx):x=(i/(nx-1)-.5)*2*(y*.80+200);V.append((x,y,hl(x,y)-(6 if j==0 else 0)))
    put(mk(V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],REG,True))
lointain()
ROCS=[]
for k in range(5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;me=o.data
    for v in me.vertices:v.co*=1+.5*noise.noise(v.co*1.3+Vector((k*5,0,0)))+.12*noise.noise(v.co*4)
    me.materials.append(REG);ROCS.append(me);bpy.data.objects.remove(o)
for k in range(700): # rochers du rebord
    t=random.uniform(0,6.283);r=random.uniform(330,470);p=pol(r,t);p.z=hl(p.x,p.y)
    if not vis(p):continue
    s=random.uniform(.8,3.4)*(1+2*(random.random()<.06));put(ROCS[k%5],p,(k,k*2,k*3),(s,s*random.uniform(.7,1.2),s*.7))
# ---------- coupole : ossature fine, seulement au loin
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=445,location=(0,0,0));o=bpy.context.object;me=o.data;OR_=Vector((CX,CY,-20));VE=[];FA=[];OS=base('os',(.30,.33,.38),.35);NO_=[]
for e in me.edges:
    a,b_=(me.vertices[i].co+OR_ for i in e.vertices)
    if min(a.z,b_.z)<40 or min((a-co.location).length,(b_-co.location).length)<330 or a.y<200:continue
    barre(a,b_,.21,OS,4)
    if random.random()<.5:NO_.append(a)
bpy.data.objects.remove(o)
for q in NO_[::2]:tourne([(0,-.5),(.5,0),(0,.5)],base('nod',(.8,.9,1),.4,(.65,.82,1),2.5) if q is NO_[0] else bpy.data.materials['nod'],q,6)
# ---------- lumieres
LP=[q for q in LP if vis(q)];LP.sort(key=lambda q:q.length);print('t',round(time.time()-T0));print('lampes',len(LP))
for q in LP[:80]:point(q+Vector((0,-.1,.15)),(26 if q.y<60 else 60+q.y*.8),(1,.60,.27),.2)
for a,b_,c_ in OCC[:0]:pass
soleil((.86,.38,-.37),5.2,(1,.89,.74),.008);soleil((-.25,-.70,-.55),.28,(.45,.66,1),.3) # soleil rasant, clarte bleue de la planete
json.dump({'mono':[px((-235,YM,ZM+1.4)),px((235,YM,ZM+1.4))]},open('s15/pts.json','w'))
if W0!=['geo']:rendre('s15',W0)
masque('s15','masque',{'fl':(0,1,0),'eau':(0,0,1)})
