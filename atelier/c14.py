# voilier et mouette de s14 (images detourees)
import sys
sys.argv=['x','1','32','v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
def cadre(w,h,ech):cam.type='ORTHO';cam.ortho_scale=ech;R.resolution_x=w;R.resolution_y=h;co.location=(0,-60,0);cam.shift_y=0
import os;os.makedirs('s14/b',exist_ok=True)
def sort(n):R.filepath=f'/home/claude/m5/s14/b/{n}.exr';bpy.ops.render.render(write_still=True)
soleil((.80,.27,-.40),5.2,(1,.70,.40),.012);bg.inputs[0].default_value=(.36,.58,1,1);bg.inputs[1].default_value=.62
def cerf(n,A,B):
    P=[(0,0,2.3),(1.35,0,.9),(0,0,-1.9),(-1.35,0,.9)];cc=(0,-.25,.9)
    for i in range(4):put(mk([P[i],P[(i+1)%4],cc],[(0,1,2)],(A,B)[i%2]))
    for a,b in((0,2),(1,3)):barre(P[a],P[b],.03,BO,5)
    Q=[Vector((.35*math.sin(t*7)*t,0,-1.9-3.0*t)) for t in np.linspace(0,1,24)];tube(Q,[.018]*24,BO,4)
    for j in(5,10,15,20,23):
        q=Q[j]
        for sg in(-1,1):put(mk([tuple(q),tuple(q+Vector((sg*.34,-.02,.13))),tuple(q+Vector((sg*.34,.02,-.13)))],[(0,1,2)],B if j%2 else A))
    sort(n)
    for o in [o for o in sc.collection.objects if o.type=='MESH']:bpy.data.objects.remove(o)
BO=base('bo',(.10,.05,.03));cadre(300,520,7.8);cam.shift_y=-.13
cerf('k0',etoffe('a',(.72,.06,.04)),etoffe('b',(.88,.52,.08)));cerf('k1',etoffe('c',(.05,.36,.38)),etoffe('d',(.86,.76,.56)))
cam.shift_y=0;cadre(240,160,2.0);c.samples=16
PL=base('pl',(.55,.52,.50),.8);GR=base('gr',(.34,.33,.34),.8);NO=base('no',(.16,.15,.16),.8);BE=base('be',(.5,.25,.12),.6)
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
