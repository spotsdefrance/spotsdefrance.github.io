# petit train et cabine de telepherique de s13 (images detourees)
import sys
sys.argv=['x','1','32','v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
def cadre(w,h,ech):cam.type='ORTHO';cam.ortho_scale=ech;R.resolution_x=w;R.resolution_y=h;co.location=(0,-60,0);cam.shift_y=0
import os;os.makedirs('s13/b',exist_ok=True)
def sort(n):R.filepath=f'/home/claude/m5/s13/b/{n}.exr';bpy.ops.render.render(write_still=True)
soleil((-.80,.20,-.52),1.55,(.55,.68,1),.02);bg.inputs[0].default_value=(.13,.20,.46,1);bg.inputs[1].default_value=.62
RO=base('ro',(.22,.025,.02),.4);CRE=base('cre',(.42,.36,.27),.5);FER=base('fer',(.02,.02,.024),.5);F1=base('f1',(.9,.6,.3),.3,(1,.52,.18),2.6);N2=base('n',(.80,.84,.92),.8);PH=base('ph',(1,.9,.7),.3,(1,.78,.45),14)
cadre(1440,160,72);Z=-3.0 # 20 px/m ; rails a Z
def wagon(x,l,loco=False):
    boite((x,0,Z+.9),(l,2.7,1.15),RO);boite((x,0,Z+2.05),(l,2.7,1.05),CRE);boite((x,0,Z+3.1),(l+.1,2.8,.35),RO);boite((x,0,Z+3.45),(l-.2,2.5,.22),N2);boite((x,0,Z+.55),(l-1,2.2,.4),FER)
    n=int((l-1.6)/1.35)
    for k in range(n):boite((x-l/2+1.2+k*(l-2.4)/(n-1),-1.38,Z+2.1),(.92,.08,.88),F1)
    for s in(-1,1):
        for q in(-.75,.75):o=tourne([(.01,-.1),(.45,-.1),(.45,.1),(.01,.1)],FER,(x+s*(l/2-2)+q,-1.2,Z+.45),16);o.rotation_euler=(math.pi/2,0,0)
    if loco:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.28,location=(x+l/2+.05,-.7,Z+1.5));bpy.context.object.data.materials.append(PH);barre((x,0,Z+3.6),(x+1.1,0,Z+4.7),.05,FER);barre((x+1.1,0,Z+4.7),(x+.2,0,Z+5.5),.05,FER)
for k in range(4):wagon(-26+k*15.2,14.5)
wagon(32.2-.9,10.5,True);[boite((-18.4+k*15.2,0,Z+1),(.9,2.,1.6),FER) for k in range(4)]
sort('train')
for o in [o for o in sc.collection.objects if o.type=='MESH']:bpy.data.objects.remove(o)
cadre(200,300,7.5) # accroche au cable en haut de l'image, au centre
barre((0,0,3.7),(0,0,.4),.07,FER);barre((-.6,0,3.62),(.6,0,3.62),.10,FER)
boite((0,0,-3.),(3.9,2.4,1.25),RO);boite((0,0,-1.75),(3.7,2.3,1.35),F1);boite((0,0,-.4),(4.1,2.6,.35),RO);boite((0,0,-.05),(3.8,2.3,.22),N2)
for x in(-1.85,-.62,.62,1.85):boite((x,-1.17,-1.75),(.13,.1,1.35),RO)
boite((0,-1.2,-3.15),(4.0,.1,.12),CRE);sort('cabine')
