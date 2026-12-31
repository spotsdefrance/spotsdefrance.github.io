# monorail, dirigeable et navette de s15 (images detourees)
import sys
sys.argv=['x','1','32','v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
def cadre(w,h,ech):cam.type='ORTHO';cam.ortho_scale=ech;R.resolution_x=w;R.resolution_y=h;co.location=(0,-60,0);cam.shift_y=0
def sort(n):
    R.filepath=f'/home/claude/m5/s15/b/{n}.exr';bpy.ops.render.render(write_still=True)
    for o in [o for o in sc.collection.objects if o.type=='MESH']:bpy.data.objects.remove(o)
soleil((.84,.40,-.44),3.6,(1,.93,.82),.008);bg.inputs[0].default_value=(.36,.52,.95,1);bg.inputs[1].default_value=.42
BL=base('bl',(.74,.73,.71),.35);F1=base('f1',(.9,.6,.3),.3,(1,.62,.28),2.2);GR=base('gr',(.08,.09,.11),.4);OG=base('og',(.70,.25,.05),.4);T_=base('tq',(.05,.34,.38),.4);PH=base('ph',(1,.9,.7),.3,(1,.85,.6),12)
cadre(1200,120,60) # 20 px/m
def corps(L_,r,ez,m,z=0,nx=80,nr=24,p=6,mm=None,bande=None):
    V=[];F=[];mi=[]
    for i in range(nx+1):
        u=i/nx*2-1;q=max(.02,(1-abs(u)**p))**.5
        for k in range(nr):a=2*math.pi*k/nr;V.append((u*L_/2,r*q*math.cos(a),z+r*ez*q*math.sin(a)))
    for i in range(nx):
        for k in range(nr):F.append((i*nr+k,(i+1)*nr+k,(i+1)*nr+(k+1)%nr,i*nr+(k+1)%nr));mi.append(1 if bande and bande(i/nx,k/nr) else 0)
    me=mk(V,F,m,True)
    if mm:me.materials.append(mm);me.polygons.foreach_set('material_index',mi)
    put(me)
corps(56,1.5,1.05,BL,0,160,32,26);
for k in range(5):boite((-22.4+k*11.2+5.6*0,0,-1.7),(.3,3.1,3.4),GR)
for k in range(5):
    for q in range(6):boite((-22.4+k*11.2+(q-2.5)*1.45-0+0,-1.50,-.15),(1.15,.1,.85),F1) if abs(-22.4+k*11.2+(q-2.5)*1.45)<26 else None
boite((0,-1.47,-.75),(51,.1,.16),T_);boite((0,0,-1.95),(48,1.6,.5),GR)
for s in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.22,location=(s*27.2,-.9,-.5));bpy.context.object.data.materials.append(PH)
sort('mono')
cadre(480,300,24) # petit dirigeable de promenade
corps(20,3.1,1.,BL,1.2,90,40,2.3,OG,lambda u,k:int(k*10)%5==0)
for a in(.35,2.79,-.9,math.pi+.9):
    y,z=3*math.cos(a),3*math.sin(a);put(mk([(-9.2,y*.12,1.2+z*.12),(-6.2,y*.45,1.2+z*.45),(-7.6,y*.95,1.2+z*.95),(-10.2,y*.9,1.2+z*.9)],[(0,1,2,3)],OG))
corps(6.4,1.0,.8,BL,-2.9,40,24,6)
for k in range(5):boite((-2+k*1.0,-1.0,-3.0),(.7,.12,.6),F1)
for x in(-1.8,1.8):barre((x,0,-2.2),(x*1.2,0,-1.4),.07,GR)
tourne([(0,-.2),(.22,0),(0,.2)],PH,(3.4,-.2,-3.1),10)
sort('diri')
cadre(120,200,1.2*10) # navette : trait de lumiere
V=[]
tourne([(.0,1.6),(.35,.9),(.45,0),(.35,-.6),(0,-.6)],BL,(0,0,1),16)
tourne([(.30,-.6),(.22,-1.6),(.05,-3.6),(0,-5)],base('fl',(1,.8,.5),.5,(1,.66,.34),5),(0,0,1),12)
sort('nav')
