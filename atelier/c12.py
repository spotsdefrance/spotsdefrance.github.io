# voilier et mouette de s12 (images detourees)
import sys
sys.argv=['x','1','32','v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
def cadre(w,h,ech):cam.type='ORTHO';cam.ortho_scale=ech;R.resolution_x=w;R.resolution_y=h;co.location=(0,-60,0);cam.shift_y=0
import os;os.makedirs('s12/b',exist_ok=True)
def sort(n):R.filepath=f'/home/claude/m5/s12/b/{n}.exr';bpy.ops.render.render(write_still=True)
soleil((.62,.60,-.60),4.7,(1,.84,.64),.012);bg.inputs[0].default_value=(.36,.58,1,1);bg.inputs[1].default_value=.62
BO=bruite('bois',(.10,.055,.03),(.27,.17,.10),1.6,.8,.6,.05);CO=base('co',(.05,.25,.42),.45);BL=base('bl',(.75,.74,.70),.6);VO=feuil('vo',(.80,.70,.52),(.80,.70,.52),.45);RG=feuil('rg',(.66,.24,.12),(.66,.24,.12),.45)
cadre(400,300,14) # 14 m de large, ligne de flottaison en bas
Z0=-5.25;V=[];n=28;L_=5.6
for k in range(n+1):
    u=k/n*2-1;w=1.5*(1-abs(u)**2.4)**.8+.02;z=.75+.9*abs(u)**3;V+=[(u*L_,-w,Z0+z),(u*L_*.95,-w*.7,Z0-.4),(u*L_*.95,w*.7,Z0-.4),(u*L_,w,Z0+z)]
put(mk(V,[(a*4+j,(a+1)*4+j,(a+1)*4+j+1,a*4+j+1) for a in range(n) for j in range(3)],CO,True));tube([Vector(v) for v in V[0::4]],[.10]*(n+1),BL,6);tube([Vector(v) for v in V[3::4]],[.10]*(n+1),BL,6)
def voile(A,B,C,m,ven=.8,rayes=None):
    A,B,C=map(Vector,(A,B,C));V=[];F=[];N_=16
    for i in range(N_+1):
        for j in range(N_+1):
            a=i/N_;b=j/N_;p=A.lerp(B,a).lerp(C,b);V.append(p+Vector((0,-ven*math.sin(math.pi*a)**.8*math.sin(math.pi*min(1,b*1.02+.02))**.8,0)))
    for i in range(N_):
        for j in range(N_):F.append((i*(N_+1)+j,i*(N_+1)+j+1,(i+1)*(N_+1)+j+1,(i+1)*(N_+1)+j))
    me=mk(V,F,m,True)
    if rayes:
        me.materials.append(rayes)
        for q,pp in enumerate(me.polygons):pp.material_index=int((q//N_)%5==4)
    put(me)
for x,h in((1.2,8.6),(-3.0,6.2)):barre((x,0,Z0+.2),(x,0,Z0+h),.09,BO,8)
voile((3.6,-.1,Z0+1.5),(-2.4,-.1,Z0+1.7),(-.6,-.1,Z0+10.0),VO,.9,RG);barre((4.0,0,Z0+1.0),(-.8,0,Z0+10.1),.08,BO,6)
voile((-1.9,-.1,Z0+1.7),(-5.3,-.1,Z0+1.8),(-3.9,-.1,Z0+7.4),VO,.6,RG);barre((-1.6,0,Z0+1.3),(-4.1,0,Z0+7.5),.06,BO,6)
sort('voilier')
for o in [o for o in sc.collection.objects if o.type=='MESH']:bpy.data.objects.remove(o)
cadre(240,160,2.0);c.samples=16
PL=base('pl',(.86,.86,.86),.8);GR=base('gr',(.40,.44,.48),.8);NO=base('no',(.03,.03,.035),.8);BE=base('be',(.8,.4,.05),.6)
co.location=(0,-60,9);co.rotation_euler=(math.radians(82),0,0)
for i in range(24):
    ob0=set(sc.collection.objects);ph=2*math.pi*i/24;fl=math.sin(ph);pl=math.sin(ph-.9)
    P=[Vector((x,0,.02*math.sin(x*5)-.03*fl)) for x in np.linspace(-.36,.40,14)];tube(P,interp([.012,.035,.075,.095,.095,.075,.055,.052,.03,.006],14),PL,12);tube([P[-1]-Vector((.02,0,0)),P[-1]+Vector((.07,0,-.02))],[.016,.004],BE,6)
    put(mk([(-.30,-.03,0),(-.30,.03,0),(-.50,.075,.0),(-.50,-.075,.0)],[(0,1,2,3)],PL))
    for sg in(-1,1):
        a1=.10+.55*fl;a2=a1-.35+.45*pl;Q=[Vector((.10,sg*.05,.03))];Q.append(Q[0]+Vector((.05,sg*math.cos(a1)*.36,math.sin(a1)*.36)));Q.append(Q[1]+Vector((-.10,sg*math.cos(a2)*.42,math.sin(a2)*.42)));Q.append(Q[2]+Vector((-.13,sg*math.cos(a2-.1)*.20,math.sin(a2-.1)*.20)));cw=(.21,.20,.13,.02);V=[]
        for q,w in zip(Q,cw):V+=[tuple(q),tuple(q-Vector((w*.5,0,-.012))),tuple(q-Vector((w,0,.004)))]
        for k in range(3):put(mk(V,[(k*3+j,k*3+j+1,k*3+4+j,k*3+3+j) for j in range(2)],(GR,GR,NO)[k] if 0 else (PL,PL,NO)[k],True))
    sort(f'w{i:02d}')
    for o in [o for o in sc.collection.objects if o not in ob0]:bpy.data.objects.remove(o)
