import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read())
cam.shift_y=.10;cam.angle=math.radians(72);co.location=(0,0,9);bg.inputs[0].default_value=(.05,.24,.34,1);bg.inputs[1].default_value=.55
PI=roc_mat('marbre',(.10,.13,.12),(.40,.42,.36),.35,(.09,.19,.12),.42,.3,.8,.25);RO=roc_mat('ro',(.045,.055,.055),(.18,.19,.17),.12,(.06,.12,.08),.45,.3,1,1.);SA=bruite('sable',(.16,.17,.14),(.36,.35,.27),.5,.9,.5,.15)
random.seed(12)
def prof_(prof,n=48,can=0,m=PI,loc=(0,0,0),rot=(0,0,0),s=1):
    V=[(r*(1-(can*(.5+.5*math.cos(2*math.pi*k/n*20)) if can and .1<z<.9 else 0))*math.cos(2*math.pi*k/n),r*(1-(can*(.5+.5*math.cos(2*math.pi*k/n*20)) if can and .1<z<.9 else 0))*math.sin(2*math.pi*k/n),z) for r,z in prof for k in range(n)];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)];F+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+k for k in range(n))]
    return put(mk(V,F,m),loc,rot,s)
def boite(x,y,z,sx,sy,sz,rot=(0,0,0),m=PI,sub=3,rug=.12):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+sz/2));o=bpy.context.object
    for v in o.data.vertices:v.co=Vector((v.co.x*sx,v.co.y*sy,v.co.z*sz))
    o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=min(sx,sy,sz)*.07;b.segments=2;q=o.modifiers.new('s','SUBSURF');q.subdivision_type='SIMPLE';q.levels=q.render_levels=sub;tx=bpy.data.textures.get('r') or bpy.data.textures.new('r','CLOUDS');tx.noise_scale=.8;tx.noise_depth=4;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.texture_coords='GLOBAL';d.strength=rug;d.mid_level=.5;o.rotation_euler=rot;return o
def colonne(x,y,z,h,r,casse=1.0,rot=(0,0,0)):
    H=h*casse;prof=[(r*1.35,0),(r*1.35,h*.03),(r*1.15,h*.05),(r,h*.07)]+[(r*(1-.14*t),h*.07+(H-h*(.07 if casse<1 else .13))*t) for t in np.linspace(0,1,14)]
    if casse>=1:prof+=[(r*1.0,h*.955),(r*1.45,h*.975),(r*1.5,h)]
    n=80;V=[];F=[]
    for r_,z_ in prof:
        for k in range(n):
            a=2*math.pi*k/n;g=1-.055*(1+math.cos(a*20)) if h*.07<z_<h*.95 else 1;top=(random.uniform(-.5,.3)*r if casse<1 and z_>H-h*.05 else 0);V.append((r_*g*math.cos(a),r_*g*math.sin(a),z_+top))
    for i in range(len(prof)-1):F+=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for k in range(n)]
    F+=[tuple((len(prof)-1)*n+k for k in range(n))];put(mk(V,F,PI),(x,y,z),rot)
def hs(x,y):return 1.6*noise.noise(Vector((x/22,y/22,1)))+.35*noise.noise(Vector((x/5,y/5,2)))+max(0,abs(x)-26)*.13+max(0,(y-150))*.03
nx,ny=420,420;V=[];F=[]
for j in range(ny):
    y=6*(90)**(j/(ny-1))
    for i in range(nx):x=(i/(nx-1)-.5)*2*(y*.95+20);V.append((x,y,hs(x,y)+.07*math.sin(x*2.2+3*noise.noise(Vector((x/6,y/6,3)))+y*1.2)*max(0,1-y/60)))
for j in range(ny-1):F+=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for i in range(nx-1)]
put(mk(V,F,SA,True))
# allee de colonnes geantes vers le grand temple
for j in range(9):
    y=24+j*13
    for s in(-1,1):
        c_=1.0 if (j,s) not in((0,1),(2,-1),(3,1),(6,-1)) else random.uniform(.30,.62);x=s*15.5;colonne(x,y,hs(x,y)-.6,24,1.65,c_)
    if j in(1,4,5,7):boite(0 if False else 15.5,y+6.5,hs(15,y)+23.4,3.6,15.5,2.4)
    if j in(4,5):boite(-15.5,y+6.5,hs(-15,y)+23.4,3.6,15.5,2.4)
colonne(6.5,27,hs(6,27)+1.3,24,1.65,.55,(math.radians(86),math.radians(6),math.radians(62)));colonne(-6,46,hs(-6,46)+1.2,24,1.65,.42,(math.radians(88),0,math.radians(-38)))
for _ in range(70):
    x=random.uniform(-32,32);y=random.uniform(14,120);q=random.uniform(.4,2.0);boite(x,y,hs(x,y)-.3*q,q*random.uniform(.8,1.7),q,q*.8,(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,3)),PI,2,.1)
# temple a degres, coupole et statue gardienne
TY=165
for i in range(9):boite(0,TY+4-i*0,3+i*2.0,92-i*6.4,66-i*5.2,2.1,(0,0,0),PI,4,.25)
zt=21
for i in range(8):colonne(-21+i*6,TY-13,zt,27,1.75,1 if i not in(6,) else .5)
for i in range(8):colonne(-21+i*6,TY+4,zt,27,1.75)
boite(-3,TY-5,zt+27,49,24,4.2,(0,0,0),PI,4,.3)
prof_([(19,0),(19,5),(17.6,5.4)]+[(17.4*math.cos(a),5.4+17.4*math.sin(a)) for a in np.linspace(0,1.5,16)]+[(1.4,23.3),(1.2,27),(.1,31)],72,0,PI,(-3,TY+2,zt+31))
PO=base('porte',(.02,.05,.06),.6,(.10,.85,.95),2.6);v=[(-3.4,TY-6,zt),(3.4,TY-6,zt),(3.4,TY-6,zt+15),(-3.4,TY-6,zt+15)];put(mk(v,[(0,1,2,3)],PO));point((0,TY-10,zt+7),14000,(.15,.85,1),3)
for x,y,h,r in((-62,190,70,7),(58,205,86,8),(-104,235,60,9),(98,250,78,9),(30,290,95,10),(-40,300,104,10),(150,300,70,10)): # tours lointaines
    prof_([(r*1.2,0),(r,h*.1),(r*.86,h*.74),(r*1.15,h*.77),(r*1.15,h*.82)]+[(r*1.02*math.cos(a),h*.82+r*1.3*math.sin(a)) for a in np.linspace(0,1.5,10)]+[(.2,h*.82+r*2.1)],48,0,PI,(x,y,-2),(random.uniform(-.06,.06),random.uniform(-.09,.09),0))
    for i in range(16):
        a=-math.pi/2+random.uniform(-1.1,1.1);z=h*random.uniform(.15,.72);w=.9;q=Vector((x+math.cos(a)*r*.93,y+math.sin(a)*r*.93,z));bpy.ops.mesh.primitive_uv_sphere_add(radius=.75,location=q,segments=10,ring_count=6);bpy.context.object.scale=(1,1,1.7);bpy.context.object.data.materials.append(PO)
# rochers et arches sur les cotes
def pil(x,y,z1,r,sd):roche([Vector((x+r*.5*noise.noise(Vector((t*2,sd,0))),y,-6+(z1+6)*t)) for t in np.linspace(0,1,220)],[r*((1-t)**.8*.9+.1) for t in np.linspace(0,1,220)],RO,sd,1.1,.05,240)
for x,y,z,r in((-38,40,38,11),(-47,62,58,15),(42,36,30,10),(52,66,64,17),(-70,110,70,20),(76,120,84,22),(-120,170,90,30),(130,190,96,32)):pil(x,y,z,r,x*.13)
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
# coraux, algues, anemones lumineuses
def corail(seed,m):
    random.seed(seed);V=[];F=[]
    def br(p,d,l,r,n):
        q=p+d*l;u=d.orthogonal().normalized();v=d.cross(u);b=len(V)
        for c_,rr in((p,r),(q,r*.75)):V.extend(tuple(c_+(u*math.cos(k*1.047)+v*math.sin(k*1.047))*rr) for k in range(6))
        F.extend((b+k,b+(k+1)%6,b+6+(k+1)%6,b+6+k) for k in range(6));F.append(tuple(b+6+k for k in range(6)))
        if n>0:
            for _ in range(random.choice((2,3))):br(q,(d+rv(.35)*.75).normalized(),l*random.uniform(.7,.95),r*.76,n-1)
    for _ in range(4):br(Vector((random.uniform(-.15,.15),random.uniform(-.15,.15),0)),rv(1.6),.42,.075,5)
    return mk(V,F,m)
def eventail(seed,m):
    random.seed(seed);V=[];F=[]
    for i in range(130):
        a=random.gauss(0,.55);l=random.uniform(.6,1.5);p=Vector((0,random.uniform(-.05,.05),0))
        for k in range(7):
            q=p+Vector((math.sin(a)*l/7,random.uniform(-.02,.02),math.cos(a)*l/7));w=.014;b=len(V);V+=[tuple(p+Vector((-w,0,0))),tuple(p+Vector((w,0,0))),tuple(q+Vector((w,0,0))),tuple(q+Vector((-w,0,0)))];F.append((b,b+1,b+2,b+3));a+=random.gauss(0,.18);p=q
    return mk(V,F,m)
CM=[base('c0',(.42,.10,.13),.6,(1,.10,.22),.03),base('c1',(.45,.24,.09),.6,(1,.35,.05),.02),base('c2',(.22,.12,.34),.6,(.55,.15,1),.05),base('c3',(.05,.22,.24),.5,(.05,.8,.9),.12),base('c4',(.42,.38,.28),.7)]
CO=[corail(i,CM[i%5]) for i in range(10)]+[eventail(20+i,CM[i%3]) for i in range(5)]
AN=[]
for i in range(3): # anemones
    V=[];F=[];random.seed(50+i)
    for k in range(70):
        a=random.uniform(0,6.28);e=random.uniform(.2,1.1);p=Vector((0,0,0));d=Vector((math.cos(a)*e,math.sin(a)*e,1)).normalized();b=len(V)
        for j in range(7):
            w=.045*(1-j/9);u=d.orthogonal().normalized();v=d.cross(u);V+=[tuple(p+(u*math.cos(t)+v*math.sin(t))*w) for t in(0,2.1,4.2)];p=p+d*.13;d=(d+Vector((math.cos(a)*.05,math.sin(a)*.05,.07))).normalized()
        F+=[(b+j*3+q,b+j*3+(q+1)%3,b+j*3+3+(q+1)%3,b+j*3+3+q) for j in range(6) for q in range(3)]
    AN.append(mk(V,F,[base('a0',(.1,.5,.5),.4,(.05,.95,.8),.9),base('a1',(.5,.1,.5),.4,(1,.15,.75),.7),base('a2',(.2,.3,.7),.4,(.2,.45,1),.9)][i]))
ALG=feuil('alg',(.02,.09,.05),(.07,.20,.08));random.seed(77);nb=0
for _ in range(2500):
    y=10*(16)**random.random();x=random.uniform(-1,1)*(y*.75+12);ok,loc,nn,*_z=sc.ray_cast(dg,Vector((x,y,random.choice((90,90,30,16)))),Vector((0,0,-1)))
    if not ok or nn.z<.35 or (abs(x)<9 and y>20 and random.random()<.8) or loc.z>60:continue
    t=random.random();s=random.uniform(.5,1.6)*(1+y/110)
    put(random.choice(CO) if t<.86 else random.choice(AN),loc-Vector((0,0,.05)),(random.uniform(-.25,.25),random.uniform(-.25,.25),random.uniform(0,6.28)),s*(1.15 if t<.86 else .75));nb+=1
for _ in range(150): # laminaires
    y=random.uniform(13,75);x=random.choice((-1,1))*random.uniform(13,34);ok,loc,nn,*_z=sc.ray_cast(dg,Vector((x,y,11)),Vector((0,0,-1)))
    if not ok or loc.z>8:continue
    V=[];F=[]
    for k in range(6):
        h=random.uniform(4,13);p=loc+Vector((random.uniform(-.8,.8),random.uniform(-.8,.8),0));ph=random.uniform(0,6);b=len(V);n=22
        for j in range(n+1):t_=j/n;c_=p+Vector((math.sin(t_*4+ph)*.8*t_,math.cos(t_*3+ph)*.5*t_,h*t_));w=.24*math.sin(math.pi*min(1,t_*.95+.05))**.5*(1+.3*math.sin(j*2.1));V+=[c_+Vector((-w,0,0)),c_+Vector((w,.05,0))]
        F+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(n)]
    put(mk(V,F,ALG))
soleil((.28,.42,-1),2.6,(.45,.92,1),.06);soleil((-.5,-.3,-.7),.35,(.2,.6,.8),.3)
print('coraux',nb);rendre('s2',W0)
