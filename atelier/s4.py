import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read())
cam.shift_y=.17;cam.angle=math.radians(72);co.location=(0,0,5.2);bg.inputs[0].default_value=(.06,.10,.26,1);bg.inputs[1].default_value=.32;c.max_bounces=5
random.seed(21)
TI=[bruite('tige%d'%i,a,b_,.8,.75,.6,.06,(1,1,.25)) for i,(a,b_) in enumerate((((.16,.13,.15),(.44,.38,.36)),((.10,.12,.17),(.30,.36,.42))))]
def chap(nm,c1,c2,em,es): # dessus tachete ; dessous lumineux
    m=bruite(nm,c1,c2,.5,.45,.5,.08);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];vo=N(m,'ShaderNodeTexVoronoi',Scale=.55);tc=[n for n in nt.nodes if n.type=='TEX_COORD'][0];L.new(tc.outputs['Object'],vo.inputs['Vector']);k=N(m,'ShaderNodeMapRange');k.inputs['From Min'].default_value=.34;k.inputs['From Max'].default_value=.27;L.new(vo.outputs['Distance'],k.inputs[0]);q=N(m,'ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=es*.55;L.new(k.outputs[0],q.inputs[0]);b.inputs['Emission Color'].default_value=(*em,1);L.new(q.outputs[0],b.inputs['Emission Strength']);b.inputs['Coat Weight'].default_value=.4;return m
def lam(nm,em,es):
    m=base(nm,tuple(.25+.4*v for v in em),.7);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];at=N(m,'ShaderNodeAttribute');at.attribute_name='t';k=N(m,'ShaderNodeMapRange');k.inputs['To Min'].default_value=es;k.inputs['To Max'].default_value=es*.22;L.new(at.outputs['Fac'],k.inputs[0]);b.inputs['Emission Color'].default_value=(*em,1);L.new(k.outputs[0],b.inputs['Emission Strength']);return m
COL=[((.05,.10,.30),(.10,.26,.55),(.10,.62,1)),((.22,.05,.26),(.46,.13,.44),(.85,.22,1)),((.03,.20,.18),(.08,.42,.36),(.10,1,.70)),((.34,.09,.05),(.62,.24,.09),(1,.42,.12))]
CH=[chap('ch%d'%i,a,b_,e,.55) for i,(a,b_,e) in enumerate(COL)];LAm=[lam('la%d'%i,e,.40) for i,(a,b_,e) in enumerate(COL)]
def champi(x,y,z,h,R_,k,seed,forme=0,lean=0,n=160,lum=True,det=True):
    rnd=random.Random(seed);lx,ly=lean if isinstance(lean,tuple) else (lean,0);T_=lambda t:Vector((x+lx*t**1.7+.05*h*math.sin(t*3+seed),y+ly*t**1.7,z+h*t));r0=R_*.17+h*.018
    M=70;P=[T_(t) for t in np.linspace(-.04,1.0,M)];V=[];F=[]
    for i,p in enumerate(P):
        t=i/(M-1);rr=r0*(1.55*math.exp(-t*7)+.72+.22*t**5)
        for q in range(48):a=2*math.pi*q/48;g=1+.05*math.cos(a*14+3*t)+.10*noise.noise(Vector((math.cos(a),math.sin(a),t*4+seed)));V.append(tuple(p+Vector((math.cos(a)*rr*g,math.sin(a)*rr*g,0))))
    for i in range(M-1):F+=[(i*48+q,i*48+(q+1)%48,(i+1)*48+(q+1)%48,(i+1)*48+q) for q in range(48)]
    put(mk(V,F,TI[k%2],True));top=T_(1);H_=R_*(.52 if forme==0 else .95 if forme==1 else .26);tl=Vector((lx,ly,0))*.02
    rot=(rnd.uniform(-.10,.10)-ly*.012,rnd.uniform(-.10,.10)+lx*.012,0)
    V=[];F=[];K=46
    for i in range(K+1):
        t=i/K;a=t*math.pi*.5;r=R_*math.sin(a)**(1 if forme!=1 else .85);zz=H_*math.cos(a)**(1.05 if forme==0 else 1.25 if forme==1 else .8)
        if t>.9:zz-=(t-.9)*R_*.55;r=R_*(1-.0*(t-.9))
        for q in range(n):
            an=2*math.pi*q/n;w=1+.05*noise.noise(Vector((math.cos(an)*1.5,math.sin(an)*1.5,seed)))*t+.022*t**6*math.sin(an*17+seed);V.append((r*w*math.cos(an),r*w*math.sin(an),zz+.07*R_*t*noise.noise(Vector((math.cos(an)*1.3,math.sin(an)*1.3,seed+4)))))
    for i in range(K):F+=[(i*n+q,(i+1)*n+q,(i+1)*n+(q+1)%n,i*n+(q+1)%n) for q in range(n)]
    put(mk(V,F,CH[k],True),top,rot)
    rim=V[-n:];V2=[];F2=[];A2=[];ng=n*2 # lamelles
    for i in range(12):
        t=i/11
        for q in range(ng):
            a=rim[(q//2)%n];b_=rim[((q+1)//2)%n];px_,py_,pz_=((a[j]+b_[j])/2 for j in range(3));s=1-t*(1-r0*.9/R_);V2.append((px_*s*.985,py_*s*.985,pz_*(1-t)+(-.02*R_+.10*R_*math.sin(t*math.pi))*1+t*(.02*R_)-(.045*R_*(q%2)*math.sin(math.pi*min(1,t*1.1+.05)))));A2.append(t)
    for i in range(11):F2+=[(i*ng+q,i*ng+(q+1)%ng,(i+1)*ng+(q+1)%ng,(i+1)*ng+q) for q in range(ng)]
    me=mk(V2,F2,LAm[k]);at=me.attributes.new('t','FLOAT','POINT');at.data.foreach_set('value',A2);put(me,top,rot)
    if lum:e=COL[k][2];point(top+Vector((0,-R_*.25,-R_*.42)),(R_**2)*13,e,R_*.35)
    return top
def riv(x,y):return math.exp(-((x+5*math.sin(y*.055))/(2.6+y*.055))**2)*min(1,max(0,(y-7)/9))
def hs(x,y):return -1.9*riv(x,y)+1.3*noise.noise(Vector((x/14,y/14,1)))+.35*noise.noise(Vector((x/3.5,y/3.5,2)))+max(0,abs(x+3*math.sin(y*.06))-5)*.10+max(0,y-90)*.05
MO=bruite('mousse',(.012,.035,.028),(.05,.10,.06),1.8,.95,.8,.12);V=[];F=[];nx,ny=460,460
for j in range(ny):
    y=3*(110)**(j/(ny-1))
    for i in range(nx):x=(i/(nx-1)-.5)*2*(y*.95+12);V.append((x,y,hs(x,y)))
for j in range(ny-1):F+=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for i in range(nx-1)]
put(mk(V,F,MO,True))
# geants
G=[(-25,42,24,11,0,0,(4,0)),(29,50,32,13.5,1,0,(-5,0)),(-44,64,42,17,2,1,(5,0)),(50,84,46,18,0,0,(-4,0)),(-19,92,36,14,1,1,(3,0)),(17,112,46,18,2,0,(-2,0)),(-66,104,60,24,0,0,(6,0)),(74,118,64,26,1,0,(-6,0)),(-34,146,68,26,3,0,(0,0)),(44,150,62,22,0,1,(0,0)),(108,170,84,32,2,0,(0,0)),(-112,165,86,34,1,0,(0,0)),(2,205,86,33,0,0,(0,0)),(68,225,96,34,1,1,(0,0)),(-74,240,100,38,2,0,(0,0))]
for i,(x,y,h,R_,k,f_,l) in enumerate(G):champi(x,y,hs(x,y)-.5,h,R_,k,i*3.7+1,f_,l,n=220 if y<70 else 120)
for i in range(26):
    y=random.uniform(230,330);x=random.uniform(-.8,.8)*y;champi(x,y,hs(x,y)-3,random.uniform(50,115),random.uniform(18,40),random.randrange(4),i*1.9+60,random.randrange(2),0,n=60,lum=i%3==0)
# moyens et petits : copies de quelques modeles
put0=put;MOD={}
def modele(k,f_,v):
    global put
    rec=[]
    def cap(me,loc=(0,0,0),rot=(0,0,0),s=1):rec.append((me,Matrix.LocRotScale(Vector(loc),Euler(rot),Vector((1,1,1)))))
    put=cap;champi(0,0,0,3.0,1.15 if f_==0 else .85,k,k*7+f_*3+v*1.7,f_,(random.uniform(-.5,.5),0),n=52,lum=False);put=put0;return rec
for k in range(4):
    for f_ in(0,1):
        for v in(0,1):MOD[k,f_,v]=modele(k,f_,v)
def pose(x,y,h,k,f_,rz,tilt=0,lum=False):
    if hs(x,y)<-.8:return
    M=Matrix.LocRotScale(Vector((x,y,hs(x,y)-.03*h)),Euler((0,tilt,rz)),Vector((h/3,)*3))
    for me,m0 in MOD[k,f_,random.randrange(2)]:
        o=bpy.data.objects.new('o',me);o.matrix_world=M@m0;sc.collection.objects.link(o)
    if lum:point((x,y,hs(x,y)+h*.86),(h*.36)**2*14,COL[k][2],h*.12)
for i in range(46):
    y=random.uniform(9,60);s=random.choice((-1,1));x=s*(random.uniform(4.5,9)+y*random.uniform(.1,.62));cx=random.randrange(4)
    for q in range(random.randint(2,6)):xx=x+random.gauss(0,1.3);pose(xx,y+random.gauss(0,1.1),random.uniform(.8,5.2)*(.6+y/45),cx,random.choice((0,0,1)),random.uniform(0,6.28),random.uniform(-.12,.12),q==0 and i%2==0)
for i in range(420):
    y=random.uniform(4.5,32);x=random.choice((-1,1))*(random.uniform(1.6,6)+y*random.uniform(0,.55));pose(x,y,random.uniform(.15,.8),random.randrange(4),random.choice((0,1,1)),random.uniform(0,6.28),random.uniform(-.2,.2))
# fougeres, herbes, lianes lumineuses
FV=[feuil('f0',(.015,.06,.05),(.05,.16,.10)),feuil('f1',(.02,.05,.08),(.07,.13,.18)),feuil('f2',(.02,.10,.09),(.05,.25,.2),.42,(.05,.9,.7),.05)]
def fougere(n,l,m):
    V=[];F=[]
    for q in range(n):
        a=6.283*q/n+random.uniform(-.2,.2);d=Vector((math.cos(a),math.sin(a),0));e=random.uniform(.7,1.25);ll=l*random.uniform(.7,1.15);s=Vector((-d.y,d.x,0))
        for i in range(2,26):
            t=i/26;p=d*ll*t*(1-.15*t)+Vector((0,0,ll*(e*t-1.05*t*t)));w=ll*.22*math.sin(math.pi*min(1,t*.9+.12))**.8
            for g in(1,-1):feuille(V,F,p,(s*g+d*.45+Vector((0,0,-.18))).normalized(),Vector((0,0,1)),w,ll*.018+.008)
    return mk(V,F,m)
FO=[fougere(13,1.4,FV[i%3]) for i in range(6)]
def herbe(m):
    V=[];F=[]
    for _ in range(90):
        a=random.uniform(0,6.28);p=Vector((random.gauss(0,.3),random.gauss(0,.3),0));l=random.uniform(.25,.8);d=Vector((math.cos(a)*.3,math.sin(a)*.3,1)).normalized();s=Vector((-math.sin(a),math.cos(a),0));b=len(V)
        for j in range(5):t=j/4;q=p+d*l*t+Vector((math.cos(a),math.sin(a),-.5))*l*.35*t*t;w=.014*(1-t)+.001;V+=[tuple(q-s*w),tuple(q+s*w)]
        F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(4)]
    return mk(V,F,m)
HE=[herbe(FV[i%3]) for i in range(4)]
for i in range(5200):
    y=3.5*(20)**random.random();x=random.uniform(-1,1)*(y*.8+4);ch=hs(x,y)<-.85
    if ch:continue
    put(random.choice(FO) if random.random()<.24 else random.choice(HE),(x,y,hs(x,y)-.03),(0,0,random.uniform(0,6.28)),random.uniform(.6,1.5)*(1+y/60))
# etang au milieu
EA=base('eau',(.004,.012,.02),.05);nb=N(EA,'ShaderNodeTexNoise',Scale=1.6,Detail=3);bp=N(EA,'ShaderNodeBump',Strength=.10,Distance=.05);EA.node_tree.links.new(nb.outputs[0],bp.inputs['Height']);EA.node_tree.links.new(bp.outputs[0],EA.node_tree.nodes['Principled BSDF'].inputs['Normal']);put(mk([(-60,8,-.95),(60,8,-.95),(60,130,-.95),(-60,130,-.95)],[(0,1,2,3)],EA))
soleil((.35,.55,-.75),.55,(.45,.62,1),.05)
rendre('s4',W0)
