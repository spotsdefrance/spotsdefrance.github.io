# helice de moulin et nappe de cumulus (images detourees) pour s9
import sys
Q=sys.argv[1:];sys.argv=['x','1','24','v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
def cadre(w,h,ech):cam.type='ORTHO';cam.ortho_scale=ech;R.resolution_x=w;R.resolution_y=h;co.location=(0,-200,0);cam.shift_y=0
import os;os.makedirs('s9/b',exist_ok=True)
def sort(n):R.filepath=f'/home/claude/m5/s9/b/{n}.exr';bpy.ops.render.render(write_still=True)
soleil((.62,.45,-.50),4.6,(1,.86,.66),.01)
if 'helice' in Q:
    bg.inputs[0].default_value=(.42,.62,1,1);bg.inputs[1].default_value=.85
    BO=bruite('bois',(.12,.06,.028),(.28,.16,.08),1.6,.8,.6,.06);TO=feuil('toile',(.62,.52,.38),(.86,.78,.64),.35);RG=base('rg',(.60,.09,.05),.7)
    cadre(1100,1100,2*38*1100/1080)
    for k in range(4):
        a=k*math.pi/2;D=lambda x,y,z:Vector((math.cos(a)*x-math.sin(a)*z,y,math.sin(a)*x+math.cos(a)*z)) # x le long de l'aile
        barre(D(0,0,0),D(37.6,0,0),.50,BO,8);barre(D(6,0,5.2),D(37.2,0,4.4),.17,BO);barre(D(6,0,-1.5),D(37.2,0,-1.3),.15,BO)
        for x in np.linspace(6,37.2,18):barre(D(x,-.1,-1.5),D(x,-.1,5.2-(x-6)*.026),.13,BO)
        V=[D(x,.25+.25*math.sin(x*1.3)*(z>.5),z) for x in np.linspace(7,36.6,22) for z in(.2,1.8,3.4,4.9-(x-7)*.026)];n_=4
        put(mk(V,[(i*n_+j,i*n_+j+1,(i+1)*n_+j+1,(i+1)*n_+j) for i in range(21) for j in range(3)],TO,True))
        put(mk([D(33.6,-.1,.2),D(36.8,-.1,.2),D(36.8,-.1,4.2),D(33.6,-.1,4.3)],[(0,1,2,3)],RG))
    o=tourne([(2.5,-1),(2.6,.6),(1.8,1.8),(.02,2.3)],RG,(0,0,0),32);o.rotation_euler=(math.pi/2,0,0)
    sort('helice')
if 'nuages' in Q:
    bg.inputs[0].default_value=(.50,.68,1,1);bg.inputs[1].default_value=1.0;c.samples=24;c.max_bounces=8
    NU=base('nu',(.93,.93,.94),1);NU.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    cadre(1920,640,192);random.seed(12);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1);B_=bpy.context.object.data;bpy.data.objects.remove(bpy.context.object)
    def bouffe(p,r):
        me=B_.copy();sd=random.uniform(0,90);co_=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co_);co_=co_.reshape(-1,3);W_=[]
        for v in co_:
            q=Vector(v);n1=0;a_=.34;f=1.5
            for o_ in range(5):n1+=a_*(abs(noise.noise(q*f+Vector((sd,o_*3,0))))*2.6-.5);a_*=.46;f*=2.05
            W_.append(1+n1*.8)
        co_*=np.array(W_,'f4')[:,None];me.vertices.foreach_set('co',co_.ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.clear();me.materials.append(NU)
        for dx in(-192,0,192):
            if abs(p[0]+dx)<130:put(me,(p[0]+dx,p[1],p[2]),(0,0,0),r)
    for cx,cz,L_,H_ in((-74,-9,25,21),(-22,2,15,9),(24,-12,30,17),(70,8,13,8),(48,24,8,4),(-48,24,9,4)):
        for i in range(int(8+L_*.9)):
            u=random.uniform(-1,1);e=(1-u*u)**.7;r=(2.2+.30*H_*e*random.uniform(.5,1));z=cz-H_*.5+r*.55+random.random()**1.2*H_*e*.85;bouffe((cx+u*L_,random.uniform(-7,7),z),r)
    sort('nuages')
