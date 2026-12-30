"""s28.py image [image…] : images 3D de l'astuce 28 (mètre ruban accroché à une vis). Mêmes outils et variables K, SPP que s3d.py. Reprise possible.
Images : ouv_ANGLE et tour_ANGLE (cercle), fente_0…8, acc_0…1, plan_L (longueur), cray_ANGLE, haut_fond, haut_trait, haut_metre (vue de dessus), pince_0…1"""
import sys,os,math,bpy
from mathutils import Vector,Matrix
from s3d import *
from s27 import vide,boule
r=math.radians; ZT=.90; RC=3.7; YC=-.86   # hauteur du ruban, place du crayon le long du ruban
def maille(V,F,m,par=None,smooth=False):
    me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('m',me); bpy.context.collection.objects.link(o); return put(o,m,par,smooth=smooth)
def bois(n,c1,c2,ro=.5,ech=(.35,3.2,3.2),f=.25):
    m=mat(n,c1,0,ro); N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; g=N.new('ShaderNodeTexCoord'); q=N.new('ShaderNodeMapping'); q.inputs['Scale'].default_value=ech; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.4; t.inputs['Detail'].default_value=9; t.inputs['Distortion'].default_value=.6
    c=N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color=(*c1,1); c.color_ramp.elements[1].color=(*c2,1); c.color_ramp.elements[0].position=.36; c.color_ramp.elements[1].position=.66; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=f; u.inputs['Distance'].default_value=.04
    L.new(g.outputs['Object'],q.inputs['Vector']); L.new(q.outputs['Vector'],t.inputs['Vector']); L.new(t.outputs['Fac'],c.inputs['Fac']); L.new(c.outputs['Color'],b.inputs['Base Color']); L.new(t.outputs['Fac'],u.inputs['Height']); L.new(u.outputs['Normal'],b.inputs['Normal']); return m
bleu=lambda: bois('bleu',(.012,.075,.20),(.022,.115,.29),.42)
def vis(par=None):
    a=mat('aciv',(.74,.75,.77),1,.22,noise=7); put(cyl(0,0,.2,.115,.75),a,par); bpy.ops.mesh.primitive_cone_add(radius1=.12,radius2=.31,depth=.13,location=(0,0,.405)); put(bpy.context.object,a,par)
    h=cyl(0,0,.52,.33,.10); x1=cube(0,0,.56,.36,.07,.09); x2=cube(0,0,.56,.07,.36,.09); trou(h,x1); applique(h); trou(h,x2); applique(h); put(h,a,par,.018,3)
def metre(L,fente=True):
    """origine = pied de la vis ; ruban vers +x ; crochet du côté -x de la vis, le bord de la tête dépasse par la fente"""
    M=vide('M'); j=mat('jaune',(1.0,.50,.005),0,.30); no=mat('caou',(.02,.02,.022),0,.6); ac=mat('acier',(.62,.64,.67),1,.24,noise=6); nx=60; ny=12; zz=lambda y:ZT+.24*(y/.62)**2
    V=[(-.13+(L+.2)*p/nx,-.62+1.24*q/ny,zz(-.62+1.24*q/ny)) for p in range(nx+1) for q in range(ny+1)]; F=[(p*(ny+1)+q,(p+1)*(ny+1)+q,(p+1)*(ny+1)+q+1,p*(ny+1)+q+1) for p in range(nx) for q in range(ny)]
    o=maille(V,F,j,M,True); x=o.modifiers.new('s','SOLIDIFY'); x.thickness=.03; x.offset=-1
    V=[];F=[]
    for k in range(4,int(L/.16)):      # graduations : un seul maillage
        h=.50 if k%10==0 else .36 if k%5==0 else .22; w=.026 if k%5==0 else .017; X=k*.16
        for s in(1,-1):
            for q in range(5): y0=s*(.61-h*q/4); n=len(V); V+=[(X-w,y0,zz(y0)+.008),(X+w,y0,zz(y0)+.008)]; F+=[(n,n+1,n+3,n+2) if s<0 else (n+2,n+3,n+1,n)] if q<4 else []
    maille(V,F,no,M)
    fo=bpy.data.fonts.load(FONT)
    for k in range(10,int(L/.16)-2,10):
        c=bpy.data.curves.new('t','FONT'); c.body=str(k); c.font=fo; c.size=.40; c.align_x='CENTER'; c.align_y='CENTER'; t=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(t); c.materials.append(mat('rou',(.55,.01,.01),0,.5) if k%50==0 else no); t.location=(k*.16+.30,0,ZT+.032); t.parent=M
    B=vide('B'); B.parent=M; B.location=(L,0,0)
    put(cube(1.85,0,1.84,3.9,1.75,3.6),j,B,.55,8); put(cube(1.85,0,.47,4.02,1.9,.90),no,B,.22,6)
    for s in(1,-1): put(cyl(1.85,.88*s,1.95,1.2,.12,(math.pi/2,0,0)),no,B,.04,3); put(cyl(1.85,.94*s,1.95,.98,.10,(math.pi/2,0,0)),mat('disq%d'%s,(.80,.05,.02),0,.35),B,.04,3)
    put(cube(1.0,0,3.66,1.3,.8,.22),no,B,.09,4); put(cube(-.12,0,ZT+.05,.10,1.5,.5),no,B,.03,2)
    p=cube(-.19,0,.50,.09,1.16,.98)
    if fente:
        for f in(cube(-.19,0,.52,.6,.76,.20),cube(-.19,0,.22,.6,.17,.55)): trou(p,f); applique(p)
    put(p,ac,M,.018,3); V=[(-.23,-.58,.985),(-.23,.58,.985),(.55,.36,.985),(.95,.20,.985),(.95,-.20,.985),(.55,-.36,.985)]; V+=[(x,y,z+.05) for x,y,z in V]; put(maille(V,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],None),ac,M,.015,2)
    [boule(x,y,1.035,.085,.085,.05,ac,M) for x,y in((.28,-.2),(.28,.2),(.68,0))]; return M
def crayon(M):
    C=vide('C'); C.parent=M; C.location=(RC,YC,0); C.rotation_euler=(r(9),r(5),0); ro=mat('cr',(.82,.035,.02),0,.28); w=mat('bc',(.80,.55,.30),0,.6); bl=mat('mine',(.95,.95,.92),0,.5)
    def cone(a,b,z0,z1,m,v=48): bpy.ops.mesh.primitive_cone_add(radius1=a,radius2=b,depth=z1-z0,location=(0,0,(z0+z1)/2),vertices=v); put(bpy.context.object,m,C,smooth=v>6)
    cone(.012,.075,0,.22,bl); cone(.075,.235,.22,.75,w); cone(.24,.24,.75,5.0,ro,6); cone(.245,.245,5.0,5.45,mat('vir',(.75,.72,.62),1,.25)); cone(.23,.21,5.45,5.9,bl)
RT=math.hypot(RC,YC); DA=math.degrees(math.atan2(YC,RC))
def trait(a0,a1):   # ligne laissée par le crayon, angles du ruban en degrés
    n=max(2,int(abs(a1-a0)/1.5)); g=__import__('random').Random(3); V=[]
    for k in range(n+1): a=r(a0+(a1-a0)*k/n+DA); e=.078+.012*math.sin(k*1.7)+.007*math.sin(k*.61); V+=[((RT-e)*math.cos(a),(RT-e)*math.sin(a),.012),((RT+e)*math.cos(a),(RT+e)*math.sin(a),.012)]
    maille(V,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)],mat('craie',(.95,.95,.92),0,.8,emi=.25))
def plateau(m): put(cube(0,0,-.25,60,60,.5),m)
def luma(e=1): lum((-8,-6,14),(0,0,0),2300*e,5,(1,.93,.84)); lum((11,-4,9),(0,0,0),900*e,4,(.80,.90,1)); lum((0,13,9),(0,0,0),1100*e,4)
def lumm(): lum((-4,-6,7),(0,0,.5),420,2.5,(1,.94,.86)); lum((6,-4,5),(0,0,.5),260,2.5,(.82,.91,1)); lum((-1,6,5),(0,0,.5),320,2)
def pince(o_):
    """pince à linge couchée sur le côté, ouverture o_ en degrés"""
    P=vide('P'); w=bois('bp',(.62,.36,.15),(.80,.53,.27),.5,(1.2,6,6),.15); ac=mat('res',(.75,.76,.78),1,.2)
    prof=[(-2.0,.02),(-1.55,.0),(-1.42,.12),(-1.2,.16),(-.98,.12),(-.85,.0),(-.35,.0),(-.2,.13),(0,.16),(.2,.13),(.32,.04),(2.0,.36),(2.0,.56),(1.0,.52),(.0,.50),(-1.2,.46),(-1.85,.34),(-2.0,.24)]; n=len(prof)
    for s in(1,-1):
        H=vide('H'); H.parent=P; H.rotation_euler=(0,0,-s*r(o_)); V=[(x,s*y,z) for z in(.0,.62) for x,y in prof]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; F=[f[::-1] for f in F] if s>0 else F
        o=maille(V,F,None); put(o,w,H,.03,3)
    [ (bpy.ops.mesh.primitive_torus_add(location=(0,0,-.06+.088*k),major_radius=.19,minor_radius=.044),put(bpy.context.object,ac,P)) for k in range(10)]
    for s in(1,-1): courbe([(.0,s*.14,.66 if s>0 else -.02),(-.15,s*.30,.68),(-.42,s*.52,.66),(-.55,s*.56,.5),(-.55,s*.56,.12)],.046,ac,P)
    return P
def marteau():
    M=vide('mar'); ac=mat('acm',(.30,.31,.33),1,.30,noise=5); b=cube(0,0,0,1.6,.95,.95); put(b,ac,M,.08,4); put(cyl(1.15,0,0,.50,.9,(0,math.pi/2,0)),ac,M,.07,4); put(cyl(1.62,0,0,.56,.22,(0,math.pi/2,0)),mat('acb',(.75,.76,.78),1,.18),M,.05,3)
    V=[(-.75,y,z) for y,z in((-.46,-.46),(.46,-.46),(.46,.46),(-.46,.46))]+[(-2.1,y,z) for y,z in((-.46,-.07),(.46,-.07),(.46,.07),(-.46,.07))]; put(maille(V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],None),ac,M,.05,3)
    w=bois('man',(.50,.22,.07),(.70,.36,.13),.35,(6,.8,6),.1); h=cyl(0,-4.2,0,.33,9.6,(math.pi/2,0,0)); h.scale=(1,1,1.25); put(h,w,M,.08,4); g=cyl(0,-7.2,0,.40,3.6,(math.pi/2,0,0)); put(g,mat('gr',(.75,.05,.03),0,.45),M,.12,4); return M
DEB=dict(ouv=-330,tour=-150,cray=-250)                         # début du trait
BORNES=dict(ouv=(-238,-103),tour=(72,108),cray=(-91,-69))       # angles du ruban au début et à la fin du plan
def P2(p):   # point du décor -> pixel
    from bpy_extras.object_utils import world_to_camera_view as w; s=bpy.context.scene; q=w(s,s.camera,Vector(p)); return q.x,1-q.y
def boite(objs,lampes,mg=.035):   # zone de l'image touchée par des objets et leurs ombres
    bpy.context.view_layer.update(); L=[]
    for o in objs:
        for c in o.bound_box:
            p=o.matrix_world@Vector(c); L.append(P2(p)); h=max(0,p.z)
            for l in lampes: t=h/max(.1,l[2]-h); L.append(P2((p.x-(l[0]-p.x)*t,p.y-(l[1]-p.y)*t,0)))
    x=[a for a,_ in L]; y=[b for _,b in L]; return max(0,min(x)-mg),min(1,max(x)+mg),max(0,min(y)-mg*.6),min(1,max(y)+mg*.6)
def enfants(o): return [c for c in o.children_recursive if c.type in('MESH','CURVE','FONT')]
def secteur(a0,a1):   # portion du plateau balayée par le crayon
    n=40; return [P2((0,0,0))]+[P2((9*math.cos(r(a0+(a1-a0)*k/n+DA)),9*math.sin(r(a0+(a1-a0)*k/n+DA)),0)) for k in range(n+1)]
def zone(n,Z,b0,b1=None,poly=None):
    """rend seulement la zone Z et la pose sur l'image b0 (b1 à l'intérieur du polygone poly)"""
    import cv2,numpy as np
    s=bpy.context.scene.render; s.use_border=True; s.use_crop_to_border=False; s.border_min_x,s.border_max_x,s.border_min_y,s.border_max_y=Z[0],Z[1],1-Z[3],1-Z[2]; f=os.path.abspath(f'im/zone_{n}.png'); s.image_settings.file_format='PNG'; s.filepath=f; bpy.ops.render.render(write_still=True)
    A=cv2.imread(f'im/{b0}.jpg').astype('f4'); h,w=A.shape[:2]
    if b1:
        C=cv2.imread(f'im/{b1}.jpg').astype('f4'); m=np.zeros((h,w),'f4'); cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in poly])],1.); A=A*(1-m[...,None])+C*m[...,None]
    B=cv2.imread(f)[:,:,:3].astype('f4'); m=np.zeros((h,w),'f4'); g=int(w*.016); m[int(Z[2]*h)+g*(Z[2]>0):int(Z[3]*h)-g*(Z[3]<1),int(Z[0]*w)+g*(Z[0]>0):int(Z[1]*w)-g*(Z[1]<1)]=1; q=2*g-1; m=cv2.blur(m,(q,q))[...,None]; cv2.imwrite(f'im/{n}.jpg',A*(1-m)+B*m,[1,95]); os.remove(f)
KL=[(-8,-6,14),(11,-4,9)]; KM=[(-4,-6,7),(6,-4,5)]
def scene(n):
    a,z=n.split('_'); vd=z.startswith('vide'); i=0 if vd or z in('trait','metre','fond','fin') else float(z); reset(); s=bpy.context.scene; s.cycles.adaptive_threshold=.02
    if a in DEB:
        plateau(bleu()); vis(); a0,a1=BORNES[a]; trait(DEB[a],{'vide0':a0,'vide1':a1}.get(z,i))
        if not vd: M=metre(4.95); M.rotation_euler=(0,0,r(i)); crayon(M)
        if a=='ouv': luma(); cam((1.2,-17,19.5),(0,-2.9,.3),43)
        if a=='cray': luma(.85); c=r(-80+DA); cam((RT*math.cos(c)-3.2,RT*math.sin(c)-9.0,6.4),(RT*math.cos(c)+.25,RT*math.sin(c)+.1,.55),50,fs=5,foc=(RT*math.cos(c),RT*math.sin(c),.6))
        if a=='tour': lumm(); cam((-1.7,-7.6,4.4),(.0,.10,.42),58,fs=6,foc=(0,-.3,.6))
        fond((0,0,0),False); bpy.context.view_layer.update()
        if vd: rendu(n)
        else: zone(n,boite(enfants(M),KM if a=='tour' else KL),a+'_vide0',a+'_vide1',secteur(a0,i))
        return
    if a=='fente':
        fond((.10,.35,.30)); put(cube(0,0,-2.6,60,40,.2),mat('sol',(.10,.42,.36),0,.5)); M=metre(4.5); M.rotation_euler=(0,r(-4),r(18-14*i/8)); lum((-9,-7,8),(0,0,0),1100,4,(1,.93,.84)); lum((3,-9,3),(1,0,0),520,3.5,(.86,.93,1)); lum((2,6,8),(0,0,0),900,3); lum((-12,-1,-.3),(0,0,.4),240,3); cam((-8.6,-4.6,3.3),(.15,0,.32),88)
    if a=='acc':
        plateau(bleu()); vis(); lumm(); cam((-2.6,-7.4,3.7),(.0,-.05,.52),58); fond((0,0,0),False)
        if not vd:
            M=metre(6); d=min(1,i/.62); d=d*d*(3-2*d); g=max(0,(i-.62)/.38); g=g*g*(3-2*g); X=-.95+.95*g; M.location=(X*math.sin(r(8)),X*math.cos(r(8)),1.25*(1-d)); M.rotation_euler=(0,0,r(82)); zone(n,boite(enfants(M),KM),'acc_vide'); return
    if a=='plan':
        fond((.62,.26,.10),False); put(cube(0,40,0,120,.2,80),mat('mur',(.70,.24,.10),0,.7)); put(cube(0,10,-5.2,120,90,.2),mat('sol',(.34,.13,.07),0,.6)); w=bois('pl',(.60,.36,.17),(.80,.55,.31),.5,(3.0,.30,3.0),.2); put(cube(0,14,-.3,5.6,32,.6),w,None,.05,3); tr=bois('tr',(.25,.12,.05),(.36,.19,.09))
        for y in(3,24): put(cube(0,y,-1.0,8,.7,.8),tr,None,.05,2); [setattr(put(cube(q*3.2,y,-3.2,.5,.5,4.6),tr,None,.05,2),'rotation_euler',(0,r(-q*10),0)) for q in(1,-1)]
        vis(); lum((-10,0,16),(0,8,0),3000,5,(1,.93,.84)); lum((10,8,12),(0,12,0),2200,5,(.85,.92,1)); lum((-3,-8,8),(0,0,0),600,4); lum((0,30,14),(0,16,0),2500,5); cam((-3.6,-9.2,8.6),(.35,5.0,-1.2),36)
        if not vd:
            M=metre(24.6 if z=='fin' else i); M.rotation_euler=(0,0,r(90))
            if z!='fin': bpy.context.view_layer.update(); B=next(c for c in M.children if c.name.startswith('B')); zone(n,boite(enfants(B),[(-10,0,16),(10,8,12)],.03),'plan_vide','plan_fin',[P2(p) for p in((-2.7,-2,0),(2.7,-2,0),(2.7,i+1.2,0),(-2.7,i+1.2,0))]); return
    if a=='haut':
        m=bleu(); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.62; plateau(m); sol=bpy.context.object; lum((0,0,17),(0,0,0),2300,9,(1,.96,.90)); [lum((14*math.cos(k*math.pi/3),14*math.sin(k*math.pi/3),9),(0,0,0),260,5) for k in range(6)]; fond((0,0,0),False)
        if z=='trait': trait(0,360)
        if z!='metre': vis()
        else: M=metre(4.95); crayon(M); s.render.film_transparent=True; sol.is_shadow_catcher=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
        s.render.resolution_x=s.render.resolution_y=int(1792*float(os.environ.get('K','.8'))/.8); cam((0,0,34),(0,.0001,0),58)
        if z=='metre': s.render.filepath=os.path.abspath(f'im/{n}.png'); bpy.ops.render.render(write_still=True); return
    if a in('pa','pb'):
        plateau(bois('etab',(.42,.22,.09),(.60,.35,.16),.45,(.35,3,3))); P=pince(11*i); P.location=(-.9,-1.6,.03); P.rotation_euler=(0,0,r(28)); H=marteau(); H.location=(1.7,2.2,.60); H.rotation_euler=(0,0,r(38)); a_=mat('clou',(.72,.73,.76),1,.22)
        G=vide('G'); put(cyl(0,0,.9,.085,2.0),a_,G); put(cyl(0,0,1.9,.24,.08),a_,G,.02,2); G.location=(-2.1,1.7,0); G.rotation_euler=(0,r(4),0)
        for x,y,q in((-2.9,-.1,20),(-2.65,.45,75)): put(cyl(x,y,.10,.085,1.9,(0,math.pi/2,r(q))),a_)
        luma(.8); fond((0,0,0),False)
        if a=='pa': cam((-1.6,-14.5,14),(-.25,-.75,.2),62)
        else: cam((-5.0,-8.4,4.4),(-.95,-1.4,-.72),52,fs=4.5,foc=(-1.2,-1.9,.5))
        if i: zone(n,boite(enfants(P),KL,.03),a+'_0'); return
    if not bpy.context.scene.world: fond((0,0,0),False)
    rendu(n)
FONT=os.environ.get('FONT') or __import__('subprocess').run(['fc-match','-f','%{file}','Poppins:bold'],capture_output=True,text=True).stdout
if __name__=='__main__':
    os.makedirs('im',exist_ok=True)
    for n in sys.argv[1:]:
        if not any(os.path.exists(f'im/{n}.{e}') for e in('jpg','png')): scene(n)
