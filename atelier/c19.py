# heron blanc de s19 (images detourees)
import sys,os
sys.argv=['x','1','16','v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
cam.type='ORTHO';cam.ortho_scale=2.1;R.resolution_x=240;R.resolution_y=160;co.location=(0,-60,-16);co.rotation_euler=(math.radians(105),0,0);os.makedirs('s19/b',exist_ok=True)
soleil((-.55,-.45,-.62),1.9,(1,.93,.78),.25);bg.inputs[0].default_value=(.66,.74,.72,1);bg.inputs[1].default_value=.8
CO=base('co',(.86,.86,.82),.8);CL=base('cl',(.88,.88,.85),.8);NO=base('no',(.10,.10,.10),.7)
for i in range(24):
    ob0=set(sc.collection.objects);ph=2*math.pi*i/24;fl=math.sin(ph);pl=math.sin(ph-.9);dz=-.03*fl
    P=[Vector((x,0,dz+.02*math.sin(x*4))) for x in np.linspace(-.42,.32,12)];tube(P,interp([.02,.07,.12,.135,.12,.07],12),CL,12);tube(lis([(.26,0,dz+.02),(.40,0,dz-.05),(.50,0,dz+.03),(.46,0,dz+.12),(.58,0,dz+.12)],4),interp([.06,.045,.035,.03,.035],17),CL,8);barre((.60,0,dz+.12),(.80,0,dz+.09),.014,NO,5);[barre((-.38,s_*.03,dz-.01),(-.92,s_*.03,dz-.03),.012,NO,5) for s_ in(-1,1)]
    put(mk([(-.34,-.05,dz),(-.34,.05,dz),(-.56,.08,dz),(-.56,-.08,dz)],[(0,1,2,3)],CL))
    for sg in(-1,1):
        a1=.12+.50*fl;a2=a1-.28+.42*pl;Q=[Vector((.12,sg*.07,dz+.05))];Q.append(Q[0]+Vector((.05,sg*math.cos(a1)*.48,math.sin(a1)*.48)));Q.append(Q[1]+Vector((-.10,sg*math.cos(a2)*.50,math.sin(a2)*.50)));Q.append(Q[2]+Vector((-.14,sg*math.cos(a2-.1)*.22,math.sin(a2-.1)*.22)));V=[]
        for q,w in zip(Q,(.30,.27,.17,.03)):V+=[tuple(q),tuple(q-Vector((w*.5,0,-.012))),tuple(q-Vector((w,0,.004)))]
        for k in range(3):put(mk(V,[(k*3+j,k*3+j+1,k*3+4+j,k*3+3+j) for j in range(2)],CO,True))
    R.filepath=f'/home/claude/m5/s19/b/w{i:02d}.exr';bpy.ops.render.render(write_still=True)
    for o in [o for o in sc.collection.objects if o not in ob0]:bpy.data.objects.remove(o)
