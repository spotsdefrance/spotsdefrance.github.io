"""s29.py image [image…] : images 3D de l'astuce 29 (pince à linge qui tient le clou). Mêmes outils et variables K, SPP que s3d.py. Reprise possible.
Plans : ouv (marteau, pince, clou, gant), serre (le clou arrive, la pince se ferme), loin (doigts loin du marteau), retire (pince ouverte et enlevée), fini (clou enfoncé), fend (planche qui se fend), pointe (marteau sur la pointe)
Noms : ouv_K, loin_K, fini_K, pointe_K = K-ième image de l'animation des coups ; serre_0…1, retire_0…1, fend_0…1 ; *_vide = décor seul"""
import sys,os,math,bpy
from mathutils import Vector,Matrix
from s3d import *
from s27 import vide,boule
from s28 import maille,bois,pince,marteau,zone,boite,enfants
r=math.radians; sm=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
def dirv(a): return Vector((math.cos(r(a)),math.sin(r(a)),0))
def clou(h,L=3.0,haut=True,xy=(0,0)):
    """clou vertical, tête à la hauteur h (haut=True) ; sinon posé sur la tête, pointe en l'air"""
    G=vide('G'); a=mat('clou',(.70,.71,.74),1,.24,noise=7); put(cyl(0,0,-L/2-.02,.092,L-.24),a,G); bpy.ops.mesh.primitive_cone_add(radius1=0.004,radius2=.092,depth=.26,location=(0,0,-L+.01+.0)); put(bpy.context.object,a,G); put(cyl(0,0,-.045,.27,.09),a,G,.025,3)
    [put(cyl(0,0,-.17-.07*k,.099,.022),a,G) for k in range(4)]
    G.location=(*xy,h) if haut else (*xy,0.0); G.rotation_euler=(0,0 if haut else math.pi,0); return G
def pin(o_,ang,rec=0,z=.08):   # la pince serre l'axe vertical (0,0) ; queue dans la direction ang ; rec = recul
    P=pince(o_); v=dirv(ang); P.location=v*(1.72+rec)+Vector((0,0,z)); P.rotation_euler=(0,0,r(ang)); return P
def frappe(h,a,ang,xy=(0,0)):   # marteau : face posée à la hauteur h quand a=0, levé de a degrés ; manche dans la direction ang
    M=marteau(); u=dirv(ang); zl=Vector((0,0,-1)).cross(-u); B=Matrix(((0,-u.x,zl.x,0),(0,-u.y,zl.y,0),(-1,0,zl.z,0),(0,0,0,1)))
    T=Matrix.Translation(Vector((*xy,h))-(B@Vector((1.73,0,0)))); p=Vector((*xy,0))+u*10+Vector((0,0,h+1.2)); ax=Vector((0,0,1)).cross(u)
    M.matrix_world=Matrix.Translation(p)@Matrix.Rotation(r(a),4,ax)@Matrix.Translation(-p)@T@B; return M
def gant(ap,ang,x0=.95):
    """main gantée : index et majeur posés sur la queue de la pince (direction ap), les autres sur le bois ; la main vient de la direction ang"""
    u=dirv(ang); w=dirv(ap); Z=Vector((0,0,1)); L=[]
    def ch(P,R):
        for (p,a),(q,b) in zip(zip(P,R),list(zip(P,R))[1:]):
            n=max(2,int((q-p).length/(.25*min(a,b)))); L.extend([(p.lerp(q,k/n),a+(b-a)*k/n) for k in range(n+1)])
    K=w*(1.72+x0+1.25)+u*3.3+Z*1.75
    for j in range(4):
        t=w*(1.72+x0+.86*j)+u*(.10,-.12,.05,.35)[j]+Z*(.72,.72,.10,.08)[j]; k=K+w*(-1.2+.80*j)+Z*(0,.10,.05,-.1)[j]; ch([t+Z*.36,t+u*.45+Z*.74,t.lerp(k,.52)+Z*.80,k],[.33,.35,.375,.44])
    ch([w*(1.72+x0-1.15)+u*1.75+Z*.42,w*(1.72+x0-1.05)+u*2.6+Z*.75,K-w*1.1+u*1.7-Z*.5],[.35,.41,.6])
    for j in range(4): q=K+w*(-1.2+.80*j); ch([q,q.lerp(K,.12)+u*1.6+Z*.1,q.lerp(K,.32)+u*3.0+Z*.05],[.46,.60,.66])
    c0=K+u*3.6
    V=[];F=[]
    import bmesh
    bm=bmesh.new()
    for p,a in L: bmesh.ops.create_icosphere(bm,subdivisions=2,radius=a,matrix=Matrix.Translation(p))
    me=bpy.data.meshes.new('g'); bm.to_mesh(me); o=bpy.data.objects.new('gant',me); bpy.context.collection.objects.link(o); G=vide('GA'); o.parent=G
    x=o.modifiers.new('r','REMESH'); x.mode='VOXEL'; x.voxel_size=.045; y=o.modifiers.new('s','SMOOTH'); y.factor=.5; y.iterations=5; applique(o)
    m=mat('cuir',(.86,.30,.03),0,.62); N=m.node_tree.nodes; Lk=m.node_tree.links; b=N['Principled BSDF']; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=9; t.inputs['Detail'].default_value=10; q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=.35; q.inputs['Distance'].default_value=.05; Lk.new(t.outputs['Fac'],q.inputs['Height']); Lk.new(q.outputs['Normal'],b.inputs['Normal']); put(o,m)
    c=c0; d=cyl(*c,1.55,1.3,v=64); d.scale=(1,1,1); d.rotation_euler=u.to_track_quat('Z','Y').to_euler(); d.scale=(.72,1.02,1); put(d,mat('poig',(.03,.05,.09),0,.75),G,.18,5); return G
def planche(c1=(.10,.038,.014),c2=(.20,.085,.032),lx=40,ly=9,x=0,y=0): return put(cube(x,y,-.6,lx,ly,1.2),bois('pla',c1,c2,.42,(.30,2.2,2.2),.22),None,.07,4)
def decor(col,z=-6): fond(col,False); put(cube(0,45,0,160,.2,100),mat('mur',col,0,.8)); put(cube(0,10,z,160,90,.2),mat('sol',[c*.8 for c in col],0,.7))
def lums(e=1): lum((-7,-8,13),(0,0,1),2000*e,4.5,(1,.94,.86)); lum((10,-7,8),(0,0,1),900*e,4,(.84,.92,1)); lum((3,11,11),(0,0,1),1300*e,4); lum((-3,20,8),(0,45,4),4500,12)
KL=[(-7,-8,13),(10,-7,8)]
# coups de marteau : liste (hauteur de la tête du clou, angle du marteau) pour chaque image de film
def coups(hs,A=17,des=6,mon=8,bas=1):
    L=[]
    for h0,h1 in zip(hs,hs[1:]):
        L+=[(h0,A*(1-(k/des)**2)) for k in range(des)]+[(h1,0)]*bas+[(h1,A*sm(k/mon)) for k in range(1,mon+1)]
    return L
ANIM=dict(ouv=coups([2.80,2.50,2.20,1.90],16.5),loin=coups([2.62,2.18,1.75],16.5),fini=coups([1.75,.85,.06],18),pointe=coups([2.94,2.90],14,7,8,1))
def scene(n):
    a,z=n.split('_'); vd=z=='vide'; i=0 if vd else float(z); reset(); s=bpy.context.scene; s.cycles.adaptive_threshold=.02; D=[]
    if a in('ouv','loin'):
        h,g=ANIM[a][int(i)]; decor((.95,.52,.03) if a=='ouv' else (.02,.30,.33)); planche(); ap=-28 if a=='ouv' else -4
        pin(3.1,ap); gant(ap,-78 if a=='ouv' else -62); lums()
        if not vd: D=[clou(h),frappe(h,g,158 if a=='ouv' else 172)]
        if a=='ouv': cam((-1.2,-16.5,10.2),(1.2,-.40,.95),52)
        else: cam((-2.5,-18.5,7.0),(1.35,0,.85),52)
    if a=='serre':
        decor((.95,.52,.03)); planche(); lums(); cam((-3.2,-14.5,10.5),(1.15,-.35,.75),54)
        if not vd: k=sm(i/.55); q=sm((i-.62)/.22); D=[clou(2.95+4.2*(1-k)),pin(11-7.9*q,-24)]
    if a in('retire','fini'):
        decor((.02,.30,.33)); planche(); lums(); cam((-2.2,-17.5,8.6),(.45,0,1.25),52)
        if a=='retire' and not vd: q=sm(i/.28); u=max(0,(i-.25)/.75); D=[clou(1.75),pin(3.1+7.9*q,-20,9*u*u)]
        if a=='fini' and not vd: h,g=ANIM[a][int(i)]; D=[clou(h),frappe(h,g,150)]
    if a=='fend':
        decor((.42,.05,.06)); b=planche((.62,.37,.16),(.80,.54,.27),16,6.2,-6.6,0); lums()   # bout de la planche à x=1.4
        w=.02+.34*sm(i); c=[(1.6,0,1.0),(.9,.05,.95),(.45,-.05,.85),(0,.03,.75),(-.6,-.06,.55),(-1.3,.05,.38),(-2.1,-.05,.2),(-1.3-1.7*i-.3,.03,0)] if not vd else None
        if c:
            c=[p for p in c if p[0]>-1.3-1.7*i]+[(-1.6-1.7*i,.03,0)]; m=len(c); V=[(x,y+s_*w*q*(1+.25*math.sin(x*9)),z_) for z_ in(-2,.5) for s_ in(1,-1) for x,y,q in c]; F=[]
            I=lambda t,s_,k:t*2*m+s_*m+k
            for k in range(m-1): F+=[(I(1,0,k),I(1,0,k+1),I(1,1,k+1),I(1,1,k)),(I(0,0,k),I(0,1,k),I(0,1,k+1),I(0,0,k+1)),(I(0,0,k),I(0,0,k+1),I(1,0,k+1),I(1,0,k)),(I(0,1,k),I(1,1,k),I(1,1,k+1),I(0,1,k+1))]
            F+=[(I(0,0,0),I(1,0,0),I(1,1,0),I(0,1,0))]; o=maille(V,F,None); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); trou(b,o); b.modifiers.move(len(b.modifiers)-1,0)
            clou(1.7-.55*i)
        cam((6.2,-13.0,9.2),(-.35,0,.15),52)
        rendu(n); return
    if a=='pointe':
        decor((.42,.05,.06)); planche((.62,.37,.16),(.80,.54,.27)); lums(); pin(3.1,-24); cl=clou(0,haut=False); cam((-2.0,-13.5,6.6),(.55,0,1.75),54)
        if not vd: h,g=ANIM[a][int(i)]; D=[frappe(h+.07,g,158)]
    bpy.context.view_layer.update()
    if vd or '-e' in os.environ.get('ENTIER',''): rendu(n)
    else: zone(n,boite([o for d in D for o in enfants(d)],KL),a+'_vide')
if __name__=='__main__':
    os.makedirs('im',exist_ok=True)
    for n in sys.argv[1:]:
        if not os.path.exists(f'im/{n}.jpg'): scene(n)
