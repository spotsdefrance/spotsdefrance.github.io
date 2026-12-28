import sys
SPP,NF=sys.argv[1],int(sys.argv[2]);LI=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(NF)
sys.argv=['x','1',SPP,'d'];exec(open('lib.src').read())
import os;os.makedirs('s5/b',exist_ok=True);R.resolution_x=1240;R.resolution_y=760;cam.angle=math.radians(29);co.location=(17,-47,15);co.rotation_euler=(Vector((1.2,0,1.0))-co.location).to_track_quat('-Z','Y').to_euler();bg.inputs[0].default_value=(.50,.62,.85,1);bg.inputs[1].default_value=.75
random.seed(5)
PE=roc_mat('peau',(.10,.13,.10),(.30,.36,.25),2.4,(.22,.30,.17),.55,.3,.8,.12);SH=roc_mat('ecaille',(.10,.065,.035),(.33,.23,.12),1.6,(.085,.17,.045),.30,.25,1,.18);VE=bruite('plastron',(.36,.31,.20),(.56,.50,.34),1.2,.8,.4,.06)
MUR=bruite('mur',(.42,.36,.28),(.68,.60,.48),3,.9,.4,.03);TO=[bruite('t%d'%i,a,b_,6,.75,.6,.03) for i,(a,b_) in enumerate((((.22,.05,.03),(.46,.14,.07)),((.05,.14,.17),(.11,.30,.33)),((.28,.15,.04),(.52,.32,.10))))];LU=base('lu',(1,.7,.35),.5,(1,.58,.20),3.5);BO=bruite('bois',(.06,.035,.02),(.22,.14,.08),5,.8,.5,.02)
A,B_,Hh=7.2,5.6,4.0
def ecu(x,y): # motif d'ecailles : grandes plaques hexagonales
    best=[9,9]
    for i in range(-4,5):
        for j in range(-3,4):
            cx=(i+.5*(j%2))*2.35;cy=j*1.95;d=math.hypot(x-cx,(y-cy)*1.05)
            if d<best[0]:best=[d,best[0]]
            elif d<best[1]:best[1]=d
    return best[1]-best[0]
def dome(x,y):
    q=(x/A)**2+(y/B_)**2
    if q>=1:return 0
    e=ecu(x,y);return Hh*(1-q)**.62*(1+.05*noise.noise(Vector((x*.4,y*.4,2))))+.34*min(1,e*1.6)*(1-q)**.3-.12+.16*noise.fractal(Vector((x*.8,y*.8,1)),1,2,4)*(1-q)
V=[];F=[];nr,na=120,300
for i in range(nr+1):
    q=(i/nr)**.8
    for k in range(na):a=2*math.pi*k/na;x,y=q*A*math.cos(a),q*B_*math.sin(a);V.append((x,y,dome(x*.9995,y*.9995)))
for i in range(1,26):
    t=i/25
    for k in range(na):a=2*math.pi*k/na;f=1+.085*math.sin(t*math.pi)-.30*t**2;V.append((A*f*math.cos(a)*(1+.012*math.cos(a*26)),B_*f*math.sin(a)*(1+.012*math.cos(a*26)),-.12-1.25*t**1.2+.10*math.cos(a*26)*(1-t)))
n1=nr+26
for i in range(n1-1):F+=[(i*na+k,(i+1)*na+k,(i+1)*na+(k+1)%na,i*na+(k+1)%na) for k in range(na)]
F.append(tuple((n1-1)*na+k for k in range(na))[::-1]);put(mk(V,F,SH,True));put(mk([(v[0]*.94,v[1]*.94,v[2]-.28) for v in V[(n1-9)*na:]],[f for f in [(i*na+k,(i+1)*na+k,(i+1)*na+(k+1)%na,i*na+(k+1)%na) for i in range(8) for k in range(na)]]+[tuple(8*na+k for k in range(na))[::-1]],VE,True))
def cube(sx,sy,sz):return [(x*sx/2,y*sy/2,z*sz) for z in(0,1) for y in(-1,1) for x in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
pris=[]
def libre(x,y,r):
    if any(math.hypot(x-a,y-b)<r+c_ for a,b,c_ in pris):return False
    pris.append((x,y,r));return True
def maison(x,y,s,rz,k,et=1):
    z=dome(x,y)-.12;h=.85*et;v,f=cube(1.15,.9,h+.5);put(mk(v,f,MUR),(x,y,z-.3),(0,0,rz),s);V=[(-.72,-.6,0),(.72,-.6,0),(.72,.6,0),(-.72,.6,0),(-.62,0,.72),(.62,0,.72)];put(mk(V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)],TO[k]),(x,y,z+(h+.17)*s),(0,0,rz),s);M=Matrix.Rotation(rz,3,'Z')
    for e in range(et):
        for sd in(-1,1):
            for q in(-.3,.3):v,f=cube(.17,.03,.24);p=M@Vector((q,sd*.452,.32+.85*e))*s;put(mk(v,f,LU),(x+p.x,y+p.y,z+p.z),(0,0,rz),s)
        for q in(0,):v,f=cube(.03,.17,.24);p=M@Vector((.577,q,.32+.85*e))*s;put(mk(v,f,LU),(x+p.x,y+p.y,z+p.z),(0,0,rz),s)
    v,f=cube(.14,.14,.55);p=M@Vector((.32,.12,h+.42))*s;put(mk(v,f,MUR),(x+p.x,y+p.y,z+p.z),(0,0,rz),s)
def rev(prof,m,loc,n=32):
    V=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in prof for k in range(n)];put(mk(V,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)],m),loc)
z=dome(-.3,.3)-.2;pris.append((-.3,.3,1.0));rev([(.62,-.3),(.55,.2),(.48,2.5),(.62,2.62),(.62,2.85),(.5,2.85)],MUR,(-.3,.3,z));rev([(.78,2.8),(.45,3.45),(.16,4.2),(.01,4.75)],TO[1],(-.3,.3,z)) # tour
for a in(-2.3,-1.4,-.5):
    for h in(.9,1.8):v,f=cube(.16,.05,.3);put(mk(v,f,LU),(-.3+math.cos(a)*.52,.3+math.sin(a)*.52,z+h),(0,0,a+math.pi/2))
mx,my=3.7,-.6;pris.append((mx,my,1.0));z=dome(mx,my)-.15;rev([(.55,-.3),(.50,.1),(.36,1.45),(.40,1.5)],MUR,(mx,my,z));rev([(.48,1.45),(.28,1.85),(.01,2.1)],TO[0],(mx,my,z));MOU=(mx+.05,my-.45,z+1.55)
for _ in range(900):
    a=random.uniform(0,6.283);q=math.sqrt(random.random())*.72;x,y=q*A*math.cos(a),q*B_*math.sin(a);s=random.uniform(.52,.82)
    if len(pris)<27 and libre(x,y,.62*s+.15):maison(x,y,s,random.uniform(-.6,.6)+(0 if random.random()<.6 else 1.57),random.randrange(3),random.choice((1,1,2)))
FV=[feuil('f0',(.035,.10,.02),(.13,.25,.04)),feuil('f1',(.05,.12,.03),(.20,.27,.05)),feuil('f2',(.42,.12,.16),(.75,.32,.36))];CO=[couronne(.55,.62,900,.13,FV[i%2]) for i in range(4)]+[couronne(.6,.6,900,.12,FV[2])]
for _ in range(1500):
    a=random.uniform(0,6.283);q=math.sqrt(random.random())*.95;x,y=q*A*math.cos(a),q*B_*math.sin(a);r=random.uniform(.18,.34)
    if libre(x,y,r):z=dome(x,y);s=r*random.uniform(1.9,2.9);tube([Vector((x,y,z-.1)),Vector((x+.03,y,z+.55*s))],[.06*s,.04*s],BO,6);put(random.choice(CO+CO[:4]),(x,y,z+.38*s),(0,0,random.uniform(0,6)),s)
soleil((-.62,.42,-.42),4.6,(1,.80,.58),.02);soleil((.5,.5,.6),.9,(.55,.75,1),.3)
def nage(root,s,L_,w,dx,sw,ph,av,m=PE): # nageoire en lame
    V=[];F=[];nu,nv=34,18
    for sd in(1,-1):
        for i in range(nu+1):
            u=i/nu;an=(.50 if av else .22)*math.sin(ph)*(.4+.6*u)+(.38 if av else .2)*math.sin(ph-1.3*u-.6)*u-.10;cx=root+Vector((dx*u-sw*u**1.8*L_,s*L_*u*math.cos(an*.8),L_*.62*math.sin(an)*u**1.05))
            wd=w*(1-u**2.6)**.65*(1+.35*math.sin(u*2.6))*.62+.03;tw=.45*math.cos(ph-1.1*u)*u*(1 if av else .4)
            for j in range(nv+1):v=j/nv-.42;th=.20*w*math.sin(math.pi*min(1,j/nv*.96+.02))**.8*(1-u*.72);p=cx+Vector((-v*wd*1.6*math.cos(tw),0,v*wd*1.6*math.sin(tw)))+Vector((0,0,sd*th));V.append(tuple(p))
    n0=(nu+1)*(nv+1)
    for q in(0,1):F+=[((q*n0+i*(nv+1)+j),(q*n0+i*(nv+1)+j+1),(q*n0+(i+1)*(nv+1)+j+1),(q*n0+(i+1)*(nv+1)+j)) for i in range(nu) for j in range(nv)]
    return put(mk(V,F,m,True))
mob=[];t0=time.time();NOIR=base('oeil',(.01,.008,.006),.08)
for i in LI:
    for o in mob:bpy.data.objects.remove(o)
    ph=2*math.pi*i/NF;mob=[]
    for s in(1,-1):mob+=[nage(Vector((4.6,s*3.7,-.75)),s,7.6,2.3,.6,.62,ph,True),nage(Vector((-5.0,s*3.0,-.8)),s,3.0,1.7,-.8,.75,ph+2.2,False)]
    hy=.35*math.sin(ph*1);hz=.22*math.sin(ph+.8);C=lis([(5.6,0,-.7),(7.2,.05*hy,-.45+.3*hz),(8.6,.3*hy,.05+.7*hz),(9.7,.6*hy,.35+hz),(10.7,.8*hy,.25+hz),(11.35,.9*hy,.0+hz)],8);mob.append(tube(C,interp([1.55,1.25,1.02,1.12,.80,.22],len(C)),PE,40,.05));h=C[25]
    for s in(1,-1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=h+Vector((.55,s*.84,.30)),segments=24,ring_count=16);o=bpy.context.object;o.data.materials.append(NOIR);mob.append(o);mob.append(tube([h+Vector((.15,s*.82,.40)),h+Vector((.50,s*.90,.60)),h+Vector((.92,s*.72,.50))],[.05,.12,.04],PE,10))
    mob.append(tube(lis([(-6.3,0,-.8),(-7.6,.2*math.sin(ph+3),-.95),(-8.9,.5*math.sin(ph+2),-1.05)],6),interp([.55,.30,.04],13),PE,16))
    for k in range(4): # moulin : 2 tours par cycle
        a=ph*2/1+k*math.pi/2;d=Vector((math.cos(a),0,math.sin(a)));u=Vector((-math.sin(a),0,math.cos(a)));p=Vector(MOU);v=[p+d*.12-u*.02,p+d*1.05-u*.02,p+d*1.05+u*.22,p+d*.2+u*.22];mob.append(put(mk(v,[(0,1,2,3)],VE)))
    R.filepath=f'/home/claude/m5/s5/b/w{i:03d}.exr';bpy.ops.render.render(write_still=True)
print('tortue',round(time.time()-t0,1))
