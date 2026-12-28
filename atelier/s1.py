import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read())
cam.shift_y=.035;cam.angle=math.radians(73);co.location=(0,0,0);bg.inputs[0].default_value=(.36,.42,.66,1);bg.inputs[1].default_value=.6
RO=roc_mat('ro',(.055,.045,.045),(.30,.225,.18),.10,(.075,.10,.035),.52,.22,1,1.2,None,None,.35)
RN=roc_mat('rn',(.075,.065,.07),(.32,.26,.23),.03,(.80,.82,.88),.42,.25,1,4,90,190,.35)
def pic(x,y,z0,z1,r0,seed,lean=(0,0),pw=1.25,m=RO,n=300,M=330,det=1.0):
    P=[];Q=[]
    for i in range(M):
        t=i/(M-1);P.append(Vector((x+lean[0]*t**1.6+r0*.35*noise.noise(Vector((t*2.2,seed,0))),y+lean[1]*t**1.6+r0*.35*noise.noise(Vector((t*2.2,seed,7))),z0+(z1-z0)*t)));Q.append(r0*((1-t)**pw*.92+.012)*(1+.22*noise.noise(Vector((t*6,seed,3)))))
    roche(P,Q,m,seed,det,.05,n,1.0);return P,Q
def arche(a,b_,h,r0,seed,m=RO,n=240,M=300,rm=.55):
    a,b_=Vector(a),Vector(b_);P=[];Q=[]
    for i in range(M):
        t=i/(M-1);p=a.lerp(b_,t);p.z+=h*(1-abs(2*t-1)**(2.3 if h<100 else 5.5));p+=Vector((noise.noise(Vector((t*3,seed,1))),noise.noise(Vector((t*3,seed,5))),noise.noise(Vector((t*3,seed,9)))))*r0*.7;P.append(p);Q.append(r0*(rm+(1-rm)*abs(2*t-1)**1.6)*(1+.25*noise.noise(Vector((t*7,seed,2)))))
    cu=[0.]
    for i in range(1,M):cu.append(cu[-1]+(P[i]-P[i-1]).length)
    u_=np.linspace(0,cu[-1],M);P=[Vector([float(np.interp(v,cu,[p[k] for p in P])) for k in range(3)]) for v in u_];Q=[float(v) for v in np.interp(u_,cu,Q)]
    roche(P,Q,m,seed,1.0,.05,n,1.0);return P,Q
# premiers plans
A1,_=pic(-46,88,-95,46,25,1.2,(9,0),1.15,n=380,M=480)
A2,_=pic(-30,112,-95,18,17,2.7,(-3,4),1.1)
B1,_=pic(56,104,-100,62,27,4.4,(-13,0),1.2,n=380,M=480)
B2,_=pic(78,92,-95,30,20,5.1,(4,0),1.1)
AR,ARQ=arche((-34,118,-85),(52,122,-80),107,13.5,6.3,M=420,n=320,rm=.46)
pic(-34,70,-95,-7,12,8.3,(2,0),1.0);pic(-22,64,-95,-22,8,9.1,(-2,0),1.0)
# plans moyens
for i,(x,y,z,r,l) in enumerate(((-120,230,95,34,(18,0)),(-72,260,42,24,(-8,0)),(118,250,112,38,(-26,0)),(168,235,60,30,(6,0)),(-2,330,58,26,(10,0)),(38,350,96,30,(-12,0)),(-190,330,130,44,(16,0)),(205,380,140,46,(-30,0)))):pic(x,y,-120,z,r,10+i*1.7,l,1.2,n=200,M=240)
arche((-112,240,-30),(-30,300,-40),78,15,31.,n=200,M=240);arche((44,345,10),(130,262,0),52,13,33.,n=200,M=240)
random.seed(4)
for i in range(46):
    y=random.uniform(480,1900);x=random.uniform(-.75,.75)*y;pic(x,y,-160,random.uniform(20,150)*(.6+y/1500),random.uniform(34,75)*(.6+y/1400),50+i*1.3,(random.uniform(-.35,.35)*60,0),random.uniform(1.0,1.5),RN,130,130)
# nids
BOI=bruite('bois',(.045,.030,.018),(.20,.14,.085),3,.9,.6,.03);OEU=[base('o1',(.42,.16,.06),.35,(1,.32,.06),.55),base('o2',(.12,.26,.30),.35,(.15,.6,.8),.35),base('o3',(.50,.40,.24),.4,(1,.5,.15),.35)]
def nid(p,r_,n=520,oeufs=4):
    p=Vector(p);V=[];F=[]
    for i in range(n):
        a=random.uniform(0,6.283);h=random.random();rr=r_*(1+.22*h)*random.uniform(.88,1.1);q=p+Vector((math.cos(a)*rr,math.sin(a)*rr,h*r_*.42));d=(Vector((-math.sin(a),math.cos(a),random.uniform(-.35,.45)))+Vector((math.cos(a),math.sin(a),0))*random.uniform(-.2,.45)).normalized();l=r_*random.uniform(.5,1.15);w_=r_*random.uniform(.016,.040);u=d.orthogonal().normalized();v=d.cross(u);b_=len(V)
        for e,k in((-1,.7),(1,.35)):V+=[tuple(q+d*l*e*.5+(u*math.cos(t)+v*math.sin(t))*w_*k) for t in(0,2.1,4.2)]
        F+=[(b_+j,b_+(j+1)%3,b_+3+(j+1)%3,b_+3+j) for j in range(3)]
    put(mk(V,F,BOI));V,F=tour2([(0,.02),(.9,.05),(1.02,.2),(1.0,.0),(.7,-.5),(0,-.6)]);put(mk(V,F,BOI),p,s=r_)
    for i in range(oeufs):
        a=i*6.283/oeufs+random.random();bpy.ops.mesh.primitive_uv_sphere_add(radius=r_*.20,location=p+Vector((math.cos(a)*r_*.40,math.sin(a)*r_*.34,r_*.28)),rotation=(random.uniform(-.4,.4),random.uniform(-.4,.4),0),segments=40,ring_count=24);o=bpy.context.object;o.scale=(1,1,1.4);o.data.materials.append(OEU[i%3]);bpy.ops.object.shade_smooth()
def tour2(prof,n=40):
    V=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in prof for k in range(n)];return V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
def sol(x,y,zt=300):
    ok,loc,nn,*_=sc.ray_cast(dg,Vector((x,y,zt)),Vector((0,0,-1)));return loc if ok else None
# corniches portant les nids : dalles sur les parois
def corniche(x,y,z,r_,seed):
    roche([(x,y,z-r_*1.9),(x+r_*.1,y,z-r_*1.1),(x,y,z-r_*.45),(x,y,z-.1*r_),(x,y,z)],[1,1,1,1,1],RO,seed) if 0 else roche([Vector((x+(1-t)*r_*.5*(1 if x<0 else -1)*-1,y+(1-t)*2,z-r_*1.9*(1-t))) for t in np.linspace(0,1,60)],[r_*(.35+.95*t**.7) if t<.97 else r_*.9 for t in np.linspace(0,1,60)],RO,seed,1.2,.08,160,.6)
N=[]
corniche(-24,82,4,8.5,71.);nid((-24,82,4.6),7.2,760,5);N.append((-24,82,6.4))
k=min(range(len(AR)),key=lambda i:abs(AR[i].x-12));p=AR[k];q=sol(p.x,p.y);nid(q+Vector((0,-1,-.6)),6.0,620,4);N.append(tuple(q+Vector((0,-1,1.2))))
corniche(35,92,-14,6.5,73.);nid((35,92,-13.5),5.4,560,4);N.append((35,92,-12))
for x,y in((38-11,350),(-4+8,330)):
    q=sol(x,y)
    if q:nid(q,8,240,3)
# buissons et arbres accroches
FV=[feuil('f0',(.04,.075,.018),(.16,.19,.04)),feuil('f1',(.10,.055,.015),(.30,.15,.03))];CO=[couronne(2.4,1.7,1500,.42,FV[i%2]) for i in range(4)]
random.seed(9);nb=0
for _ in range(2600):
    x=random.uniform(-80,95);y=random.uniform(70,150);ok,loc,nn,*_z=sc.ray_cast(dg,Vector((x,y,200)),Vector((0,0,-1)))
    if ok and nn.z>.55 and loc.z>-60 and all((loc-Vector(n_)).length>11 for n_ in N):put(random.choice(CO),loc+Vector((0,0,-.3)),(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,6)),random.uniform(.35,1.0));nb+=1
soleil((-.80,.34,-.30),6.0,(1,.56,.28),.015);soleil((.55,.5,-.6),.5,(.5,.6,1),.2)
json.dump({'nids':[px(n_) for n_ in N]},open('s1_pts.json','w'));print('buissons',nb,N)
rendre('s1',W0)
