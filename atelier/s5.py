import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read())
cam.shift_y=-.02;cam.angle=math.radians(70);co.location=(0,0,0);bg.inputs[0].default_value=(.42,.58,.92,1);bg.inputs[1].default_value=.8
RO=roc_mat('ro',(.12,.085,.065),(.46,.35,.26),.09,(.07,.15,.035),.44,.22,1,1.2,None,None,.35)
random.seed(31)
def ilot(x,y,z,R_,H_,seed,n=220): # rocher flottant : dessus plat herbeux, dessous en pointe
    P=[];Q=[];M=240
    for i in range(M):
        t=i/(M-1);P.append(Vector((x+R_*.25*noise.noise(Vector((t*2,seed,0)))*(1-t),y,z-H_*(1-t))));Q.append(R_*(t**.75*.95+.02)*(1+.18*noise.noise(Vector((t*5,seed,3))))*(1 if t<.965 else math.sqrt(max(.02,1-((t-.965)/.035)**2*.96))))
    roche(P,Q,RO,seed,1.1,.05,n,.9)
IL=[(-30,52,-4,8.5,17,1.3),(36,62,9,9.5,22,2.7),(-62,105,22,14,34,3.9),(74,125,-10,17,38,5.1),(8,160,38,15,36,6.3),(-110,190,-4,26,56,7.7),(130,220,46,24,56,8.4),(-34,270,-14,28,58,9.6),(60,320,4,30,66,10.8),(-150,340,70,30,72,12.1),(210,400,20,42,86,13.3)]
for a in IL:ilot(*a,n=300 if a[1]<80 else 200)
for i in range(16):y=random.uniform(500,1300);ilot(random.uniform(-.75,.75)*y,y,random.uniform(-.06,.20)*y,random.uniform(24,60),random.uniform(60,130),40+i*1.7,100)
def arche(a,b_,h,r0,seed,M=300):
    a,b_=Vector(a),Vector(b_);P=[];Q=[]
    for i in range(M):t=i/(M-1);p=a.lerp(b_,t);p.z+=h*(1-abs(2*t-1)**2.6);p+=Vector((noise.noise(Vector((t*3,seed,1))),noise.noise(Vector((t*3,seed,5))),noise.noise(Vector((t*3,seed,9)))))*r0*.7;P.append(p);Q.append(r0*(.5+.5*abs(2*t-1)**1.6))
    cu=[0.]
    for i in range(1,M):cu.append(cu[-1]+(P[i]-P[i-1]).length)
    u_=np.linspace(0,cu[-1],M);roche([Vector([float(np.interp(v,cu,[p[k] for p in P])) for k in range(3)]) for v in u_],[float(v) for v in np.interp(u_,cu,Q)],RO,seed,1.0,.05,200,1.0)
arche((-70,300,-20),(24,335,-14),64,15,21.)
FV=[feuil('f0',(.035,.10,.02),(.14,.27,.04)),feuil('f1',(.05,.12,.03),(.22,.29,.05)),feuil('f2',(.45,.13,.18),(.80,.36,.40))];CO=[couronne(2.4,2.0,1700,.40,FV[i%2]) for i in range(4)]+[couronne(2.4,2.0,1700,.40,FV[2]) for i in range(2)];BO=bruite('bois',(.05,.03,.02),(.18,.12,.07),2,.9,.6,.03)
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();nb=0
TR=mk(*(lambda n:([(.16*(1-.4*z)*math.cos(a*6.283/n),.16*(1-.4*z)*math.sin(a*6.283/n),z*2.2) for z in(0,1) for a in range(n)],[(a,(a+1)%n,n+(a+1)%n,n+a) for a in range(n)]))(8),BO)
for x,y,z,R_,H_,sd in IL:
    for _ in range(int(60*(1 if y<130 else .8))):
        a=random.uniform(0,6.283);q=math.sqrt(random.random())*.93;xx,yy=x+math.cos(a)*q*R_,y+math.sin(a)*q*R_;ok,loc,nn,*_z=sc.ray_cast(dg,Vector((xx,yy,z+R_)),Vector((0,0,-1)))
        if ok and nn.z>.5:s=random.uniform(.55,1.25)*(R_/9)**.35;rz=random.uniform(0,6);put(TR,loc-Vector((0,0,.2)),(0,0,rz),s);put(random.choice(CO+CO[:4]),loc+Vector((0,0,1.6*s)),(0,0,rz),s);nb+=1
LI=feuil('li',(.03,.09,.02),(.10,.22,.05)) # lianes pendantes
for x,y,z,R_,H_,sd in IL[:5]:
    for _ in range(16):
        a=random.uniform(3.3,6.1);p=Vector((x+math.cos(a)*R_*.98,y+math.sin(a)*R_*.98,z-.6));ll=random.uniform(3,9)*(R_/9)**.5;V=[];F=[]
        for i in range(int(ll*14)):feuille(V,F,p+Vector((random.gauss(0,.09),random.gauss(0,.09),-ll*random.random())),(rv()+Vector((0,0,-1.2))).normalized(),rv(),random.uniform(.16,.34),.06)
        put(mk(V,F,LI))
soleil((-.72,.46,-.34),5.2,(1,.80,.56),.015);soleil((.6,.4,-.5),.6,(.55,.72,1),.2)
def bord(i,da):x,y,z,R_,H_,sd=IL[i];return px((x+R_*.96*math.sin(da),y-R_*.96*math.cos(da),z-.3))
json.dump([bord(0,.35),bord(1,-.35),bord(2,.3),bord(3,-.5),bord(4,-.2)],open('s5_pts.json','w'));print('arbres',nb);rendre('s5',W0)
