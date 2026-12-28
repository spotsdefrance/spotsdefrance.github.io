import bpy,sys,math,os
from mathutils import Vector
W,H=1080,1920
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=int(os.environ.get('SPP','48')); s.cycles.use_denoising=True; s.cycles.max_bounces=6
    k=float(os.environ.get('K','1')); s.render.resolution_x=int(W*k); s.render.resolution_y=int(H*k); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95; return s
def mat(n,col,met=0,ro=.4,tr=0,noise=0,col2=None,emi=0,mixf=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=ro; b.inputs['Transmission Weight'].default_value=tr
    if tr: b.inputs['IOR'].default_value=1.33
    if emi: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emi
    if noise:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise; t.inputs['Detail'].default_value=8; r=N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=ro*.75; r.inputs['To Max'].default_value=min(1,ro*1.35); L.new(t.outputs['Fac'],r.inputs['Value']); L.new(r.outputs['Result'],b.inputs['Roughness'])
        u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.06; L.new(t.outputs['Fac'],u.inputs['Height']); L.new(u.outputs['Normal'],b.inputs['Normal'])
        if col2:
            q=N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].color=(*col,1); q.color_ramp.elements[1].color=(*col2,1); q.color_ramp.elements[0].position=mixf[0]; q.color_ramp.elements[1].position=mixf[1]; L.new(t.outputs['Fac'],q.inputs['Fac']); L.new(q.outputs['Color'],b.inputs['Base Color']); g=N.new('ShaderNodeMapRange'); g.inputs['From Min'].default_value=mixf[0]; g.inputs['From Max'].default_value=mixf[1]; g.inputs['To Min'].default_value=met; g.inputs['To Max'].default_value=0; L.new(t.outputs['Fac'],g.inputs['Value']); L.new(g.outputs['Result'],b.inputs['Metallic'])
    return m
def put(o,m,par=None,bev=0,seg=4,smooth=True):
    if m: o.data.materials.append(m)
    if bev: x=o.modifiers.new('b','BEVEL'); x.width=bev; x.segments=seg; x.limit_method='ANGLE'
    if smooth: [setattr(p,'use_smooth',True) for p in o.data.polygons]
    if smooth and bev: o.modifiers.new('w','WEIGHTED_NORMAL')
    if par: o.parent=par
    return o
def cube(x,y,z,a,b,c): bpy.ops.mesh.primitive_cube_add(location=(x,y,z)); o=bpy.context.object; o.scale=(a/2,b/2,c/2); bpy.ops.object.transform_apply(location=False,scale=True); return o
def cyl(x,y,z,r,h,rot=(0,0,0),v=64): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=v); return bpy.context.object
def trou(o,c): b=o.modifiers.new('t','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; b.solver='EXACT'; c.hide_render=True; c.hide_viewport=True; return o
def applique(o): bpy.context.view_layer.objects.active=o; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); me.materials.clear(); o.data=me
def courbe(P,r,m,par=None,cyc=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=10; c.resolution_u=24; s=c.splines.new('NURBS'); s.points.add(len(P)-1)
    for p,q in zip(s.points,P): p.co=(*q,1)
    s.use_endpoint_u=not cyc; s.use_cyclic_u=cyc; s.order_u=4; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.materials.append(m); o.parent=par; return o
def cadenas(coupe=False,eau=0,rouille=0,cle=None):
    """corps 4 x 1.6 x 3.4 (z), serrure DESSOUS (z=-1.7), trou d'évacuation à côté"""
    E=bpy.data.objects.new('cad',None); bpy.context.collection.objects.link(E); R=(.20,.055,.02)
    lai=mat('laiton',(.80,.49,.14),1,.27,noise=5,col2=R,mixf=(.62-.45*rouille,.70-.40*rouille)) if rouille and not coupe else mat('laiton',(.80,.49,.14),1,.26,noise=7)
    aci=mat('acier',(.66,.68,.70),1,.2,noise=5,col2=R,mixf=(.62-.4*rouille,.72-.4*rouille)) if rouille else mat('acier',(.66,.68,.70),1,.16,noise=6)
    noir=mat('noir',(.012,.01,.01),0,.7)
    b=cube(0,0,0,4,1.6,3.4); cs=[cyl(1.12,0,-1.7,.17,1.6),cyl(0,0,-1.7,.62,.12)]
    [trou(b,c) for c in cs]
    if coupe: k=cube(0,-.75,.0,3.3,1.7,2.65); trou(b,k); k2=cyl(1.12,0,-1.6,.17,2); trou(b,k2); k3=cube(1.12,-.6,-1.55,.34,1.2,.75); trou(b,k3)
    applique(b); put(b,lai,E,.09,4)
    if not coupe:
        put(cyl(1.12,0,-1.25,.165,.5),noir,E); q=cyl(0,0,-1.62,.6,.1); s=cube(0,0,-1.62,.17,.78,.5); trou(q,s); applique(q); put(q,aci,E,.02,2); put(cyl(0,0,-1.5,.55,.05),noir,E)
    else:   # mécanisme visible
        put(cyl(-.1,.25,-.55,.42,1.5),aci,E,.03,2); [put(cyl(-.1+.0,-.22+.0,-1.05+.32*i,.07,.22,(math.pi/2,0,0)),mat('g%d'%i,(.75,.6,.3),1,.3),E) for i in range(4)]
        put(cube(-.0,.25,.72,2.5,.5,.42),aci,E,.05,2); [put(cyl(x,.2,.85,.25,.9),aci,E,.03,2) for x in(-1.25,1.25)]
        if eau>0:
            h=2.62*eau; put(cube(0,-.32,-1.32+h/2,3.27,.8,h),mat('eau',(.10,.45,.95),0,.04,.86),E,.01,1)
    courbe([(-1.25,0,1.3),(-1.25,0,2.2),(-1.25,0,3.0),(-1.2,0,4.1),(0,0,4.65),(1.2,0,4.1),(1.25,0,3.0),(1.25,0,2.2),(1.25,0,1.3)],.31,aci,E)
    [put(cyl(x,0,1.71,.42,.08),aci,E,.02,2) for x in(-1.25,1.25)]
    if cle is not None:
        K=bpy.data.objects.new('cle',None); bpy.context.collection.objects.link(K); K.parent=E; nk=mat('nickel',(.78,.76,.70),1,.2,noise=6)
        put(cube(0,0,-2.1,.12,.62,1.1),nk,K,.02,2); t=cyl(0,0,-3.25,.85,.13,(0,math.pi/2,0)); f=cyl(0,0,-3.55,.24,.6,(0,math.pi/2,0)); trou(t,f); applique(t); put(t,nk,K,.03,3); K.rotation_euler=(0,0,cle)
    return E
def lum(loc,cible,e,t,col=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=t; l.color=col; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(cible)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(loc,cible,f=60,roll=0,fs=None,foc=None):
    c=bpy.data.cameras.new('c'); c.lens=f; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; q=(Vector(cible)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler(); bpy.context.scene.camera=o
    if fs: c.dof.use_dof=True; c.dof.aperture_fstop=fs; c.dof.focus_distance=(Vector(foc or cible)-Vector(loc)).length
def fond(col,mur=True,ro=.6):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.40,.37,.33,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
    if mur: put(cube(0,9,0,60,.2,60),mat('mur',col,0,ro))
def studio(): lum((-6,-7,7),(0,0,0),900,4,(1,.95,.88)); lum((7,-5,2),(0,0,0),500,3,(.85,.92,1)); lum((0,-3,-8),(0,0,0),380,4); lum((3,6,7),(0,0,1),700,2.5)
def rendu(n): bpy.context.scene.render.filepath=os.path.abspath(f'im/{n}.jpg'); bpy.ops.render.render(write_still=True)
def scene(n):
    a,*z=n.split('_'); i=float(z[0]) if z else 0; reset(); r=math.radians
    if a=='dessous': fond((.86,.30,.12)); E=cadenas(); E.rotation_euler=(r(-52),r(6),r(-20)); studio(); cam((0,-19,0),(0,0,.25),62)
    if a=='macro': fond((.86,.30,.12)); E=cadenas(); E.rotation_euler=(r(-66),0,r(-8)); studio(); cam((.7,-9,-.2),(.62,-1.4,-.62),88,fs=2.8,foc=(1.1,-1.5,-.7))
    if a=='pluie': fond((.05,.10,.17)); E=cadenas(); E.rotation_euler=(r(4),r(-4),r(24)); lum((-6,-5,8),(0,0,0),900,3,(.75,.88,1)); lum((7,2,3),(0,0,0),900,2,(1,.75,.5)); lum((-3,7,5),(0,0,1),600,3,(.6,.8,1)); courbe([(1.1*math.cos(t),.9*math.sin(t)*0+1.5*math.sin(t)*.0+0,5.0+1.5*math.sin(t)) for t in [k*math.pi/5 for k in range(10)]],.28,mat('ch',(.4,.42,.45),1,.35,noise=6),None,True); lum((2,-12,-3),(0,0,0),700,5,(.9,.95,1)); cam((0,-19,-1),(0,0,1.7),58)
    if a=='coupe': fond((.07,.15,.24)); E=cadenas(True,.72*(i/8),(.0)); lum((-6,-8,6),(0,0,0),1100,4); lum((6,-7,0),(0,0,0),600,3,(.8,.92,1)); lum((3,6,7),(0,0,1),600,3); cam((1.5,-17,1.2),(0,0,.45),60)
    if a=='rouille': fond((.20,.09,.05)); E=cadenas(False,0,.85,0.0); E.rotation_euler=(r(-28),0,r(22)); lum((-6,-7,7),(0,0,0),1100,3,(1,.85,.7)); lum((7,-4,0),(0,0,0),700,3); lum((3,6,7),(0,0,1),600,3); cam((0,-21,0),(0,0,-.3),60)
    if a=='huile':
        fond((.95,.60,.10)); E=cadenas(); E.rotation_euler=(r(180+30),0,r(10)); studio(); ro=mat('rouge',(.65,.03,.02),0,.3); G=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(G)
        put(cyl(0,0,3.1,.62,2.2),ro,G,.12,4); bpy.ops.mesh.primitive_cone_add(radius1=.09,radius2=.42,depth=1.5,location=(0,0,1.25)); put(bpy.context.object,mat('bec',(.9,.88,.82),0,.35),G,.02,2); put(cyl(0,0,2.02,.5,.16),mat('bag',(.9,.88,.82),0,.35),G,.03,2)
        G.location=(1.25,-.64,2.0); G.rotation_euler=(r(4),r(7),0); cam((0,-24,3.2),(0,0,.9),58)
    if a=='cle': fond((.08,.36,.27)); E=cadenas(cle=r(90)*(i/7)); E.rotation_euler=(r(-34),0,r(24)); studio(); lum((5,-12,3),(0,0,0),800,5); cam((0,-22,0),(0,0,-.4),60)
    if a=='table':
        fond((.42,.10,.09)); s=mat('sol',(.30,.22,.17),0,.75,noise=3); put(cube(0,0,-5.1,60,40,.2),s); bo=mat('bois',(.42,.20,.08),0,.35,noise=4); fer=mat('fer',(.03,.03,.035),.6,.4)
        T=bpy.data.objects.new('T',None); bpy.context.collection.objects.link(T); put(cyl(0,0,1.0,3.2,.28),bo,T,.06,3); put(cyl(0,0,-1.9,.2,5.6),fer,T)
        for k in range(4): a_=k*math.pi/2+.5; p=cube(1.05*math.cos(a_),1.05*math.sin(a_),-4.75,2.3,.34,.22); p.rotation_euler=(0,0,a_); put(p,fer,T,.05,2)
        put(cyl(1.0,-.9,1.65,.42,1.0),mat('verre',(.95,.97,1),0,.03,1),T,.03,2); put(cyl(1.0,-.9,1.5,.38,.62),mat('jus',(.95,.35,.05),0,.1,.4),T); put(cyl(-1.1,-.5,1.32,.62,.35),mat('ass',(.92,.9,.86),0,.2),T,.08,3)
        an=r(-2.6+2.6*i); T.rotation_euler=(0,an,0); T.location=(4.9*math.sin(an),0,-4.9+4.9*math.cos(an)); bl=mat('serv',(.93,.93,.9),0,.8); [setattr(put(cube(1.95,-1.35,-4.95+.07*j,1.1-.1*j,.75,.06),bl,None,.02,2),'rotation_euler',(0,0,.5+.06*j)) for j in range(3)]
        lum((-6,-7,9),(0,0,0),1500,4,(1,.85,.65)); lum((7,-6,4),(0,0,0),700,3,(1,.7,.5)); lum((0,6,8),(0,0,1),900,3); cam((0,-23,2.2),(0,0,-1.6),50)
    if a.startswith('ouv'):   # l'eau sort du trou pendant que le cadenas se retourne ; i = image à 15/s
        u=min(1,i/16); u=u*u*(3-2*u); fond((.86,.30,.12)); E=cadenas(); E.rotation_euler=(r(-34-20*u),r(7-3*u),r(-34+18*u)); studio(); jet(E,i/15); cam((0,-19,0),(.1,0,-.35),62)
    if a=='macrob': fond((.86,.30,.12)); E=cadenas(); E.rotation_euler=(r(-74),r(3),r(-6)); lum((-6,-7,7),(0,0,0),700,4,(1,.95,.88)); lum((5,-9,-4),(0,0,0),170,4,(.85,.92,1)); lum((0,-3,-8),(0,0,0),260,4); cam((.75,-9.5,-.1),(.70,-1.6,-.45),84,fs=4,foc=(1.1,-1.6,-.5))
    if a in('vide','plein','ronge'):   # coupe : niveau d'eau i/16, jet sous le trou, bouchon rouge ou rouille
        fond((.07,.15,.24) if a!='ronge' else (.16,.07,.04)); E=cadenas(True,.05+.75*(i/16) if a!='ronge' else 0,rouille=.9*(i/6) if a=='ronge' else 0); lum((-6,-8,6),(0,0,0),1100,4); lum((6,-7,0),(0,0,0),600,3,(.8,.92,1)); lum((3,6,7),(0,0,1),600,3); cam((1.5,-17,1.2),(0,0,.45),60)
        if a=='plein': put(cyl(1.12,-.35,-1.52,.165,.40),mat('bouchon',(.75,.03,.02),0,.35),E,.02,2)
        if a=='vide' and i: filet([(1.12,-.35,-1.25-.25*k) for k in range(22)],.115,-i*.14)
    rendu(n)
def eau_m(): return mat('eauj',(.30,.68,1),0,.03,.84)
def filet(P,ep,ph):
    c=bpy.data.curves.new('f','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=8; c.resolution_u=6; s=c.splines.new('NURBS'); s.points.add(len(P)-1); n=len(P)
    for k,(p,q) in enumerate(zip(s.points,P)): p.co=(*q,1); p.radius=ep*(1-.45*k/n)*(1+.28*math.sin(k*1.25-ph*9)*min(1,k/4))
    s.use_endpoint_u=True; s.order_u=3; c.use_fill_caps=True; o=bpy.data.objects.new('f',c); bpy.context.collection.objects.link(o); c.materials.append(eau_m())
def jet(E,t):
    bpy.context.view_layer.update(); M=E.matrix_world; h=M@Vector((1.12,0,-1.55)); d=(M.to_3x3()@Vector((0,0,-1))).normalized(); P=[]
    for k in range(30): s=k*.075; p=h+d*(2.6*s)+Vector((0,0,-2.2*s*s)); P.append(tuple(p))
    filet(P,.15,t)
    for k in range(9):
        s=.25+((k*.37+t*1.1)%1.0)*1.6; a_=k*2.4; p=h+d*(2.6*s)+Vector((.32*math.cos(a_)*s,.3*math.sin(a_)*s,-2.2*s*s)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.05+.035*(k%3),location=p,segments=24,ring_count=16); put(bpy.context.object,eau_m())
if __name__=='__main__': os.makedirs('im',exist_ok=True); [scene(n) for n in sys.argv[1:]]
