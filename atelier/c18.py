# flamants de s18 : 48 images (debout, tete a l'eau, releve) avec reflet, puis 24 images de vol
import sys,os
sys.argv=['x','1','16','v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
os.makedirs('s18/b',exist_ok=True);cam.type='ORTHO'
ROS=base('ros',(.90,.40,.38),.7);ROC_=base('roc_',(.86,.22,.18),.7);NOB=base('nob',(.03,.025,.03),.6);SBL=base('sbl',(.9,.8,.76),.6)
def sph(p,s,m,seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
exec(open('flamant.src').read());ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
soleil((.86,-.16,-.30),4.6,(1,.60,.40),.02);bg.inputs[0].default_value=(.85,.62,.62,1);bg.inputs[1].default_value=.55
def vide(k):
    for o in [o for o in sc.collection.objects if o not in k]:bpy.data.objects.remove(o)
import cv2
from voir import r as lire
cam.ortho_scale=3.2;R.resolution_x=160;R.resolution_y=256;co.location=(0,-60,0) # 80 px par metre, eau au milieu
K=set(sc.collection.objects);im=cv2.IMREAD_UNCHANGED
import OpenEXR
for i in range(48):
    u=i/48;p=ss(.18,.34,u)*(1-ss(.72,.88,u));pk=.06*math.sin(u*2*math.pi*9)*p;o=put(groupe(lambda:flamant(min(1,max(0,p-.05-pk)),0,0,.02)),(0,0,0),(0,0,.25+.10*math.sin(2*math.pi*u)))
    R.filepath=f'/home/claude/m5/s18/b/f{i:02d}.exr';bpy.ops.render.render(write_still=True);vide(K)
    a=lire(R.filepath).astype('f4');h=a[:128].copy();m=h[::-1]*np.linspace(.62,.12,128)[:,None,None]*np.array([.95,.9,.95,1.]);m=cv2.GaussianBlur(m.astype('f4'),(0,0),sigmaX=1.2,sigmaY=2.);a[128:]=m;a[:128]=h
    OpenEXR.File({'type':OpenEXR.scanlineimage,'compression':OpenEXR.ZIP_COMPRESSION},{'RGBA':a.astype('f4')}).write(R.filepath)
cam.ortho_scale=2.6;R.resolution_x=280;R.resolution_y=160;co.location=(0,-60,-14);co.rotation_euler=(math.radians(103),0,0)
for i in range(24):
    ph=2*math.pi*i/24;fl=math.sin(ph);pl=math.sin(ph-.9);dz=-.03*fl
    P=[Vector((x,0,dz)) for x in np.linspace(-.28,.26,10)];tube(P,interp([.02,.08,.12,.125,.10,.05],10),ROS,12);tube(lis([(.24,0,dz+.01),(.5,0,dz-.02),(.78,0,dz+.01),(.98,0,dz)],4),interp([.05,.032,.028,.035],13),ROS,8);tube([Vector((.97,0,dz)),Vector((1.06,0,dz-.02)),Vector((1.10,0,dz-.06))],[.035,.026,.008],NOB,7)
    for s in(-1,1):barre((-.24,s*.04,dz),(-1.02,s*.03,dz+.01),.013,ROC_,5)
    for sg in(-1,1):
        a1=.10+.50*fl;a2=a1-.25+.42*pl;Q=[Vector((.12,sg*.07,dz+.05))];Q.append(Q[0]+Vector((.04,sg*math.cos(a1)*.42,math.sin(a1)*.42)));Q.append(Q[1]+Vector((-.08,sg*math.cos(a2)*.44,math.sin(a2)*.44)));Q.append(Q[2]+Vector((-.10,sg*math.cos(a2-.1)*.18,math.sin(a2-.1)*.18)));V=[]
        for q,wd in zip(Q,(.30,.28,.19,.03)):V+=[tuple(q),tuple(q-Vector((wd*.45,0,-.012))),tuple(q-Vector((wd,0,.004)))]
        for k in range(3):
            for j in range(2):put(mk(V,[(k*3+j,k*3+j+1,k*3+4+j,k*3+3+j)],NOB if k==2 or j==1 else ROC_,True))
    R.filepath=f'/home/claude/m5/s18/b/w{i:02d}.exr';bpy.ops.render.render(write_still=True);vide(K)
