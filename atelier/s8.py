import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read());exec(open('lib2.src').read())
cam.shift_y=.06;cam.angle=math.radians(72);co.location=(0,0,30);bg.inputs[0].default_value=(.10,.17,.34,1);bg.inputs[1].default_value=.42
EC=roc_mat('ecorce',(.030,.022,.016),(.17,.115,.075),.9,(.055,.12,.030),.62,.25,1,.5,None,None,.14);BO=bruite('bois',(.05,.028,.014),(.22,.13,.07),2.2,.8,.6,.05,(1,6,1));CH=bruite('chaume',(.10,.065,.030),(.34,.23,.11),4,.95,.9,.06);MU=bruite('mur',(.28,.20,.12),(.46,.35,.22),2,.9,.4,.03)
LU=base('lu',(1,.6,.25),.5,(1,.50,.14),1.9);LA=base('la',(1,.6,.25),.5,(1,.46,.11),6)
FE=[feuil('f0',(.020,.060,.018),(.075,.17,.040)),feuil('f1',(.015,.05,.028),(.05,.14,.06))]
COU=[couronne(9,5,5200,1.0,FE[i%2]) for i in range(5)]
def tronc(x,y,r,sd,z1=170,n=300,M=380,pen=0):
    P=[];Q=[]
    for i in range(M):
        t=i/(M-1);z=-14+(z1+14)*t;P.append(Vector((x+pen*t+r*.7*noise.noise(Vector((t*2.4,sd,0))),y+r*.5*noise.noise(Vector((t*2.4,sd,5))),z)));Q.append(r*(.72+.95*math.exp(-(z+14)/(r*2.0))+.10*noise.noise(Vector((t*9,sd,2)))))
    V=[];F=[]
    for i,p in enumerate(P):
        for k in range(n):
            a=2*math.pi*k/n;tw=a+.0045*p.z*(1 if sd%2>1 else -1);f=1-abs(noise.noise(Vector((math.cos(tw)*2.6,math.sin(tw)*2.6,sd+p.z/90))))*2;g=1-abs(noise.noise(Vector((math.cos(tw)*9,math.sin(tw)*9,sd+p.z/30))))*2;b_=math.exp(-(p.z+14)/(r*2.2));rr=Q[i]*(1+(.13+.55*b_)*f+.045*g+.03*noise.fractal(Vector((math.cos(a)*6,math.sin(a)*6,p.z/3)),1,2,4));V.append((p.x+math.cos(a)*rr,p.y+math.sin(a)*rr,p.z))
    for i in range(M-1):F+=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for k in range(n)]
    put(mk(V,F,EC,True));return lambda z:(P[min(M-1,max(0,int((z+14)/(z1+14)*(M-1))))],Q[min(M-1,max(0,int((z+14)/(z1+14)*(M-1))))]*1.02)
def branche(p,d,l,r,n=26,f=.9,det=60):
    P=[Vector(p)];d=Vector(d).normalized()
    for i in range(n):d=(d+rv()*.09+Vector((0,0,.012))).normalized();P.append(P[-1]+d*l/n)
    tube(P,[r*(1-.8*i/n) for i in range(n+1)],EC,14,.25)
    for i in range(int(n*.4),n+1,3):
        if random.random()<f:put(random.choice(COU),P[i]+Vector((random.uniform(-3,3),random.uniform(-3,3),random.uniform(-1,2))),(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,6)),random.uniform(.55,1.05))
def tour_(prof,m,p,n=48,s=1,sm=True):
    V=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in prof for k in range(n)];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)];return put(mk(V,F,m,sm),p,(0,0,0),s)
def bt(a,b_,r,m=BO):
    a,b_=Vector(a),Vector(b_);d=(b_-a);l=d.length;d.normalize();u=d.orthogonal().normalized();v=d.cross(u);put(mk([tuple(q+(u*math.cos(k*1.047)+v*math.sin(k*1.047))*r) for q in(a,b_) for k in range(6)],[(k,(k+1)%6,6+(k+1)%6,6+k) for k in range(6)],m))
lant=[]
def lanterne(p,s=.32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=s,location=p,segments=12,ring_count=8);bpy.context.object.scale=(1,1,1.25);bpy.context.object.data.materials.append(LA);lant.append(Vector(p))
def plateforme(T,z,R_,hutte=None,s=1.,nl=7):
    p,r=T(z);p=Vector((p.x,p.y,z));tour_([(r*.7,-.45),(R_,-.45),(R_,0),(r*.7,0)],BO,p,56,1,False);n=int(R_*3.2);W_=[p+Vector((math.cos(2*math.pi*k/n)*(R_-.2),math.sin(2*math.pi*k/n)*(R_-.2),0)) for k in range(n)]
    for k in range(n):
        bt(W_[k],W_[k]+Vector((0,0,1.25)),.075);bt(W_[k]+Vector((0,0,1.2)),W_[(k+1)%n]+Vector((0,0,1.2)),.06);bt(W_[k]+Vector((0,0,.65)),W_[(k+1)%n]+Vector((0,0,.65)),.035)
        if k%2==0:bt(W_[k]-Vector((0,0,.4)),p+(W_[k]-p)*(r*.95/R_)-Vector((0,0,R_*.75)),.15)
    for k in range(nl):
        a=-math.pi/2+(k-nl/2+.5)*.62;q=p+Vector((math.cos(a)*(R_-.2),math.sin(a)*(R_-.2),2.6));bt(q-Vector((0,0,2.6)),q+Vector((0,0,.35)),.06);lanterne(q)
    if hutte:
        for a,h,rr in hutte:
            q=p+Vector((math.cos(a)*(r+rr*.55),math.sin(a)*(r+rr*.55),0));tour_([(rr,0),(rr*1.03,h*.5),(rr,h)],MU,q);tour_([(rr*1.45,h-.35),(rr*1.2,h+.45),(rr*.75,h+1.6*rr*.7),(rr*.28,h+2.5*rr*.7),(.03,h+3.3*rr*.7)],CH,q)
            for da in(-.95,-.1,.75):
                w=-math.pi/2+da+(.25 if q.x<0 else -.25);u=Vector((math.cos(w),math.sin(w),0));t=Vector((-u.y,u.x,0));c_=q+u*(rr*1.035)+Vector((0,0,h*.56));ww,hh=(.34*rr*.6,.42*rr*.7)
                if da==-.1:c_.z=q.z+h*.36;hh=h*.36
                N_=12;put(mk([tuple(c_+t*ww*math.cos(2*math.pi*k/N_)+Vector((0,0,hh*math.sin(2*math.pi*k/N_)))) for k in range(N_)],[tuple(range(N_))],LU))
            point(q+Vector((0,-rr-1.6,h*.6)),120*rr,(1,.48,.16),.5)
    return p
def pont(a,b_,fl,larg=.9):
    a,b_=Vector(a),Vector(b_);n=int((b_-a).length/.55);d=(b_-a).normalized();t=Vector((-d.y,d.x,0)).normalized();P=[a.lerp(b_,i/n)-Vector((0,0,fl*4*(i/n)*(1-i/n))) for i in range(n+1)]
    V=[];F=[]
    for p in P[:-1]:
        b0=len(V);q=p+Vector((0,0,random.uniform(-.03,.03)))
        for z in(-.06,.06):V+=[tuple(q+t*e*larg+d*f+Vector((0,0,z))) for e,f in((-1,-.2),(1,-.2),(1,.2),(-1,.2))]
        F+=[(b0,b0+3,b0+2,b0+1),(b0+4,b0+5,b0+6,b0+7)]+[(b0+k,b0+(k+1)%4,b0+4+(k+1)%4,b0+4+k) for k in range(4)]
    put(mk(V,F,BO))
    for e in(-1,1):
        tube([p+t*e*larg+Vector((0,0,1.15)) for p in P],[.055]*len(P),BO,6);tube([p+t*e*larg for p in P],[.07]*len(P),BO,6)
        for i in range(0,n+1,3):bt(P[i]+t*e*larg,P[i]+t*e*larg+Vector((0,0,1.15)),.028)
    for i in range(5,n-3,9):lanterne(P[i]+t*-larg+Vector((0,0,1.55)),.2)
random.seed(14)
T1=tronc(-33,58,8.5,1.3,150,420,520,-3);T2=tronc(37,72,10,2.6,170,420,520,5);T3=tronc(3,128,11,4.4,180,340,420);T4=tronc(-66,150,12,5.7,190);T5=tronc(76,170,13,7.1,200);T6=tronc(-22,215,11,8.3,200);T7=tronc(40,240,13,9.9,210)
for x,y,r in((-110,235,14),(120,260,15),(-60,320,15),(8,340,14),(90,370,16),(-150,380,18),(180,400,18),(-20,450,17),(60,480,18),(-95,470,18),(150,520,20),(-210,540,22),(20,600,20),(-60,640,22),(110,660,22)):tronc(x,y,r,x*.13+20,470,110,160)
p1=plateforme(T1,24,14.5,[(-.35,3.6,3.3),(-1.5,2.9,2.5)],nl=8);p2=plateforme(T2,33,16,[(math.pi+.35,3.8,3.5),(-1.65,3.2,2.8)],nl=8);p3=plateforme(T3,27,18,[(-1.2,4.2,3.9),(-2.2,3.4,3.0)],nl=9)
plateforme(T1,44,12.5,[(-.7,3,2.6)],nl=6);plateforme(T2,55,14,[(-2.2,3.2,2.9)],nl=6);plateforme(T3,52,16,[(-1.6,3.8,3.4)],nl=7);p4=plateforme(T4,40,19,[(-.9,4.2,3.8),(-1.9,3.6,3.2)],nl=8);p5=plateforme(T5,46,20,[(-1.9,4.4,4.0),(-1.0,3.6,3.2)],nl=8);p6=plateforme(T6,44,18,[(-1.4,4.4,4.0)],nl=7);p7=plateforme(T7,36,20,[(-1.7,4.6,4.2)],nl=8);plateforme(T4,72,17,[(-1.2,4,3.6)],nl=6);plateforme(T5,82,18,[(-1.7,4,3.6)],nl=6)
def bord(p,q,R_):d=(q-p);d.z=0;return p+d.normalized()*(R_-.3)
pont(bord(p1,p3,14.5),bord(p3,p1,18),5);pont(bord(p2,p3,16),bord(p3,p2,18),4.5);pont(bord(p3,p6,18),bord(p6,p3,18),5);pont(bord(p4,p6,19),bord(p6,p4,18),5);pont(bord(p5,p7,20),bord(p7,p5,20),5);pont(bord(p1,p4,14.5),bord(p4,p1,19),6)
for T,k,zs in((T1,7,(62,120)),(T2,8,(70,130)),(T3,9,(74,140)),(T4,8,(92,150)),(T5,8,(98,160)),(T6,7,(80,150)),(T7,7,(80,150))):
    for i in range(k):
        z=random.uniform(*zs);p,r=T(z);a=random.uniform(0,6.283);d=Vector((math.cos(a),math.sin(a),random.uniform(.05,.5)));branche(Vector((p.x,p.y,z))+d*r*.7,d,random.uniform(22,42),r*.22)
for _ in range(120): # sous-bois au fond du gouffre
    y=random.uniform(60,420);put(random.choice(COU),(random.uniform(-.8,.8)*y,y,random.uniform(-12,-2)),(0,0,random.uniform(0,6)),random.uniform(.9,2.2))
# lianes
for _ in range(70):
    T=random.choice((T1,T2,T3));z=random.uniform(50,100);p,r=T(z);a=random.uniform(3.4,6.0);q=Vector((p.x+math.cos(a)*r*1.7,p.y+math.sin(a)*r*1.7,z));l=random.uniform(8,34);tube([q+Vector((.5*math.sin(t*5),0,-l*t)) for t in np.linspace(0,1,14)],[.07]*14,FE[0],5)
random.seed(3);random.shuffle(lant)
for q in lant[:60]:point(q+Vector((0,-.5,0)),60+q.y*1.1,(1,.46,.14),.35)
soleil((.45,.62,-.62),1.7,(.42,.60,1),.05)
print('lanternes',len(lant));rendre('s8',W0)
