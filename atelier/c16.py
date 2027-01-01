# oies sauvages de s16 (images detourees)
import sys,os
sys.argv=['x','1','16','v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
cam.type='ORTHO';cam.ortho_scale=2.1;R.resolution_x=240;R.resolution_y=160;co.location=(0,-60,-16);co.rotation_euler=(math.radians(105),0,0);os.makedirs('s16/b',exist_ok=True)
soleil((.50,.70,-.42),4.4,(1,.80,.55),.02);bg.inputs[0].default_value=(.5,.6,.8,1);bg.inputs[1].default_value=.6
CO=base('co',(.26,.20,.15),.8);CL=base('cl',(.52,.46,.38),.8);NO=base('no',(.05,.045,.045),.7)
for i in range(24):
    ob0=set(sc.collection.objects);ph=2*math.pi*i/24;fl=math.sin(ph);pl=math.sin(ph-.9);dz=-.03*fl
    P=[Vector((x,0,dz+.02*math.sin(x*4))) for x in np.linspace(-.42,.32,12)];tube(P,interp([.02,.07,.12,.135,.12,.07],12),CL,12);P=[Vector((.28,0,dz+.02)),Vector((.45,0,dz+.05)),Vector((.62,0,dz+.055)),Vector((.72,0,dz+.05)),Vector((.80,0,dz+.03))];tube(P,[.065,.038,.032,.045,.012],NO,8)
    put(mk([(-.34,-.05,dz),(-.34,.05,dz),(-.56,.08,dz),(-.56,-.08,dz)],[(0,1,2,3)],NO))
    for sg in(-1,1):
        a1=.12+.50*fl;a2=a1-.28+.42*pl;Q=[Vector((.12,sg*.07,dz+.05))];Q.append(Q[0]+Vector((.05,sg*math.cos(a1)*.48,math.sin(a1)*.48)));Q.append(Q[1]+Vector((-.10,sg*math.cos(a2)*.50,math.sin(a2)*.50)));Q.append(Q[2]+Vector((-.14,sg*math.cos(a2-.1)*.22,math.sin(a2-.1)*.22)));V=[]
        for q,w in zip(Q,(.30,.27,.17,.03)):V+=[tuple(q),tuple(q-Vector((w*.5,0,-.012))),tuple(q-Vector((w,0,.004)))]
        for k in range(3):put(mk(V,[(k*3+j,k*3+j+1,k*3+4+j,k*3+3+j) for j in range(2)],NO if k==2 else CO,True))
    R.filepath=f'/home/claude/m5/s16/b/w{i:02d}.exr';bpy.ops.render.render(write_still=True)
    for o in [o for o in sc.collection.objects if o not in ob0]:bpy.data.objects.remove(o)
