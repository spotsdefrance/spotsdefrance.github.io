"""s27.py image [image…] : images 3D de l'astuce 27 (cuillère posée dans le trou du manche de la casserole). Mêmes outils et mêmes variables K et SPP que s3d.py.
Images : ouv_0…19 et cote_0…19 (goutte qui tombe, boucle à 15 i/s), trou, mur_0…4, gliss_0…12, sale, metre_0…5"""
import sys,os,math,bpy
from mathutils import Vector,Matrix
from s3d import *
PEN=math.radians(14); TH=math.radians(28); r=math.radians
HX=6.35; HZ=2.15+(HX-2.5)*math.tan(PEN)          # centre du trou du manche
AV=5.75; AR=1.25                                  # longueur de cuillère devant et derrière le trou
def vide(n): o=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(o); return o
def tour(P,m,par,v=96):   # objet tourné autour de z à partir d'un profil (rayon, z)
    V=[(p*math.cos(2*math.pi*k/v),p*math.sin(2*math.pi*k/v),z) for p,z in P for k in range(v)]; n=len(P)
    F=[(i*v+k,i*v+(k+1)%v,(i+1)*v+(k+1)%v,(i+1)*v+k) for i in range(n-1) for k in range(v)]
    me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o); put(o,m,par); x=o.modifiers.new('s','SUBSURF'); x.levels=x.render_levels=1; return o
def sauce_m(): return mat('sauce',(.62,.035,.008),0,.22,noise=2.2)
def boule(x,y,z,a,b,c,m,par=None): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,y,z),segments=48,ring_count=32); o=bpy.context.object; o.scale=(a,b,c); return put(o,m,par)
def casserole(pleine=True):
    E=vide('cas'); inox=mat('inox',(.72,.73,.75),1,.20,noise=6)
    tour([(0,.0),(1.2,0),(2.3,0),(2.5,.06),(2.6,.25),(2.62,.8),(2.62,1.9),(2.62,2.5),(2.68,2.58),(2.74,2.6),(2.70,2.64),(2.60,2.62),(2.53,2.5),(2.53,1.5),(2.53,.4),(2.42,.16),(1.5,.12),(0,.12)],inox,E)
    M=vide('man'); M.parent=E; M.location=(2.5,0,2.15); M.rotation_euler=(0,-PEN,0); L=(HX-2.5)/math.cos(PEN)
    b=cube(L/2-.05,0,0,L+.1,.86,.2); c=cyl(L,0,0,.62,.2); u=b.modifiers.new('u','BOOLEAN'); u.object=c; u.operation='UNION'; u.solver='EXACT'; c.hide_render=True; applique(b)
    trou(b,cyl(L,0,0,.345,2)); applique(b); put(b,inox,M,.045,4)
    put(cube(.12,0,-.02,.18,1.25,.62),inox,M,.06,3); [put(cyl(.24,y,.0,.09,.08,(0,math.pi/2,0)),inox,M,.02,2) for y in(-.48,.48)]
    if pleine:
        s=sauce_m(); o=cyl(0,0,1.95,2.53,.06,v=96); put(o,s,E); [boule(x,y,1.97,a,a,a*.45,s,E) for x,y,a in[(-1.2,.6,.34),(.4,-1.5,.26),(-.6,-1.1,.2),(1.5,1.0,.3),(-1.7,-.5,.22),(.2,1.6,.24),(1.9,-.6,.18),(-.2,.3,.2)]]
    return E
def cuillere(par=None,rouge=True):
    """axe +x, origine = point qui passe dans le trou ; cuilleron au bout en +x"""
    C=vide('cui'); C.parent=par; bo=mat('boisc',(.66,.38,.16),0,.5,noise=5)
    P=[(-AR,0,0),(-AR+.05,0,0),(0,0,0),(2,0,0),(4,0,0),(AV-.4,0,0),(AV+.1,0,0)]; courbe(P,.15,bo,C); boule(-AR,0,0,.15,.15,.15,bo,C)
    b=boule(AV+.75,0,0,1.0,.68,.24,None); bpy.ops.object.transform_apply(location=True,scale=True); k=boule(AV+.78,0,.24,.82,.52,.26,None); bpy.context.view_layer.update(); trou(b,k); applique(b); put(b,bo,C)
    if rouge:
        s=sauce_m(); q=boule(AV+.98,0,-.03,.80,.695,.235,None); bpy.ops.object.transform_apply(location=True,scale=True); k=boule(AV+.98,0,.27,.68,.50,.25,None); bpy.context.view_layer.update(); trou(q,k); applique(q); put(q,s,C)
    return C
def pose(C,th,av=0): C.location=(HX+av*-math.cos(th),0,HZ+.02+av*math.sin(th)); C.rotation_euler=(0,-th,math.pi)
def goutte(i):
    """boucle de 20 images : la goutte gonfle sous la cuillère, se détache, tombe, fait un rond"""
    d=AV+.86; X=HX-d*math.cos(TH); Z=HZ+d*math.sin(TH)-.24; s=sauce_m(); i=i%20
    g=max(0,min(1,(i-1)/8)) if i<9 else max(0,1-(i-8)/3); g=max(.18,g)
    if i<9: P=[(X,0,Z+.12-.0),(X,0,Z-.05*g),(X,0,Z-.45*g),(X,0,Z-.80*g)]; boule(X,0,Z-.80*g,.10+.09*g,.10+.09*g,.12+.12*g,s)
    else: P=[(X,0,Z+.12),(X,0,Z-.05*g),(X,0,Z-.30*g),(X,0,Z-.42*g)]
    c=courbe(P,1,s);
    for p,q in zip(c.data.splines[0].points,(.22,.16,.09,.08)): p.radius=q
    if i<9: c.data.splines[0].points[-1].radius=.10
    c.data.use_fill_caps=True
    if 9<=i<=14:
        u=(i-8)/6.5; z=Z-.8-(Z-.8-1.95)*u*u; boule(X,0,z,.19,.19,.24,s); bpy.ops.mesh.primitive_cone_add(radius1=.165,radius2=.01,depth=.5,location=(X,0,z+.36),vertices=48); put(bpy.context.object,s)
    if i>=15:
        k=(i-14)/6; bpy.ops.mesh.primitive_torus_add(location=(X,0,1.975),major_radius=.2+.75*k,minor_radius=.085*(1-k)+.005,major_segments=72,minor_segments=16); o=bpy.context.object; o.scale=(1,1,.8); put(o,s)
        if i<18: boule(X,0,1.98,.14,.14,.34*(1-(i-15)/3)+.02,s)
def carreaux(col,y=7,ech=.42):
    m=mat('car',col,0,.25); N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; t=N.new('ShaderNodeTexBrick'); g=N.new('ShaderNodeTexCoord'); q=N.new('ShaderNodeMapping'); q.inputs['Rotation'].default_value=(math.pi/2,0,0); q.inputs['Scale'].default_value=(ech,ech,ech)
    L.new(g.outputs['Object'],q.inputs['Vector']); L.new(q.outputs['Vector'],t.inputs['Vector']); t.offset=.5; t.inputs['Color1'].default_value=(*col,1); t.inputs['Color2'].default_value=(*[c*.86 for c in col],1); t.inputs['Mortar'].default_value=(*[min(1,c*.5+.25) for c in col],1); t.inputs['Scale'].default_value=1; t.inputs['Mortar Size'].default_value=.02; t.inputs['Brick Width'].default_value=1.0; t.inputs['Row Height'].default_value=.5
    L.new(t.outputs['Color'],b.inputs['Base Color']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.5; u.inputs['Distance'].default_value=.05; u.invert=True; L.new(t.outputs['Fac'],u.inputs['Height']); L.new(u.outputs['Normal'],b.inputs['Normal'])
    return put(cube(0,y,8,70,.2,40),m,smooth=False)
def cuisine(col):
    fond(col,False); carreaux(col); put(cube(0,-6,-.42,70,26,.5),mat('plan',(.50,.29,.13),0,.45,noise=2.5),None,.05,2)
    put(cube(1.2,0,-.13,13,8.5,.12),mat('verre_n',(.010,.011,.013),0,.08),None,.05,3)
    for R in(2.9,2.75): bpy.ops.mesh.primitive_torus_add(location=(0,0,-.07),major_radius=R,minor_radius=.012,major_segments=96); put(bpy.context.object,mat('gr',(.5,.5,.52),0,.5))
def lumc(): lum((-6,-9,11),(1,0,2),1500,4,(1,.93,.84)); lum((10,-7,6),(2,0,3),750,3.5,(.86,.93,1)); lum((2,5,12),(1,0,3),900,3); lum((0,-13,3),(1,0,3),350,6)
def scene(n):
    a,*z=n.split('_'); i=float(z[0]) if z else 0; reset()
    if a=='ouv': cuisine((.74,.69,.60)); casserole(); pose(cuillere(),TH); goutte(i); lumc(); cam((13.5,-21,10.5),(2.65,0,2.6),50)
    if a=='cote': cuisine((.80,.42,.10)); casserole(); pose(cuillere(),TH); goutte(i); lumc(); cam((5.5,-20,10.5),(.55,0,3.5),66)
    if a=='trou': cuisine((.74,.69,.60)); casserole(); pose(cuillere(),TH); goutte(2); lumc(); cam((13.2,-9.5,9.5),(HX-.25,0,HZ+.1),92,fs=4,foc=(HX,0,HZ))
    if a=='gliss':
        cuisine((.80,.42,.10)); casserole(); C=cuillere(); lumc(); k=i/12
        if k<=.65: u=k/.65; u=u*u*(3-2*u); pose(C,r(62),3.1*(1-u))
        else: u=(k-.65)/.35; pose(C,r(62)+(TH-r(62))*u*u)
        cam((13,-20,11),(2.3,0,4.0),46)
    if a=='mur':
        fond((.70,.20,.16),False); carreaux((.72,.22,.17),4.2,.36); E=casserole(False); an=r(7*math.cos(math.pi*i/4)); inx=mat('cro',(.05,.05,.055),.8,.35)
        R=Matrix.Rotation(an,4,'Y')@Matrix.Rotation(r(-90),4,'X')@Matrix.Rotation(r(-90),4,'Z')   # manche en haut, ouverture vers nous
        B=Matrix.Rotation(r(90),4,'X')@Matrix.Rotation(r(90),4,'Z'); H=B@Vector((HX,0,HZ)); E.matrix_world=Matrix.Translation(Vector((0,0,5.2)))@Matrix.Rotation(an,4,'Y')@Matrix.Translation(-H)@B
        put(cyl(0,.0,7.0,.2,30,(0,math.pi/2,0)),mat('barre',(.80,.58,.28),1,.25,noise=6)); courbe([(0,.12,6.75),(0,.32,7.05),(0,.0,7.42),(0,-.40,7.05),(0,-.34,6.4),(0,.34,5.75),(0,.30,5.10),(0,-.10,4.98),(0,-.50,5.10),(0,-.55,5.55)],.10,inx); boule(0,-.55,5.6,.14,.14,.14,inx)
        lum((-7,-10,10),(0,0,2),1700,3,(1,.93,.84)); lum((8,-9,2),(0,0,1),600,3.5,(.86,.93,1)); lum((0,-14,-4),(0,0,1),300,6); cam((4.5,-20,3.2),(0,0,1.05),52)
    if a=='sale':
        fond((.10,.22,.34),False); carreaux((.12,.28,.42)); put(cube(0,-6,-.42,70,26,.5),mat('plan2',(.78,.74,.68),0,.35,noise=2.5),None,.05,2); C=cuillere(); C.location=(2.6,-1.9,.13); C.rotation_euler=(0,r(1),r(152)); s=sauce_m()
        import random; g=random.Random(4); X,Y=2.6-6.7*math.cos(r(28)),-1.9+6.7*math.sin(r(28)); boule(X,Y,-.17,1.35,1.05,.07,s); boule(X-.8,Y-.5,-.17,.7,.6,.06,s); boule(X+.8,Y+.6,-.17,.6,.5,.06,s)
        for k in range(22): t=g.uniform(0,6.28); d=g.uniform(1.5,3.6); q=g.uniform(.06,.24)/(d**.4); boule(X+d*math.cos(t),Y+d*math.sin(t)*.9,-.165,q*1.25,q,.05,s)
        lumc(); cam((3.5,-17,13),(-1.5,.4,-.1),52)
    if a=='metre':
        fond((.20,.10,.36)); put(cube(0,0,-2.1,60,40,.2),mat('sol',(.30,.17,.48),0,.5)); j=mat('jaune',(.95,.55,.02),0,.32); no=mat('caou',(.02,.02,.022),0,.6); ac=mat('acier',(.27,.28,.30),.75,.36)
        put(cube(2.6,0,-.2,3.9,1.75,3.6),j,None,.55,8); put(cube(2.6,0,-1.55,4.05,1.9,.85),no,None,.3,6); put(cyl(2.6,-.9,0,1.15,.1,(math.pi/2,0,0)),no,None,.04,3); put(cyl(2.6,-.95,0,.95,.1,(math.pi/2,0,0)),mat('disq',(.85,.10,.05),0,.35),None,.04,3)
        L=1.2+3.0*(1-(1-i/5)**2); x0=.75; zt=-1.15; V=[];F=[];nx=40;ny=12     # ruban bombé
        for p in range(nx+1):
            for q in range(ny+1): y=-.62+1.24*q/ny; V.append((x0-(L+.1)*p/nx,y,zt+.28*(y/.62)**2))
        F=[(p*(ny+1)+q,(p+1)*(ny+1)+q,(p+1)*(ny+1)+q+1,p*(ny+1)+q+1) for p in range(nx) for q in range(ny)]; me=bpy.data.meshes.new('r'); me.from_pydata(V,[],F); o=bpy.data.objects.new('r',me); bpy.context.collection.objects.link(o); put(o,j); x=o.modifiers.new('s','SOLIDIFY'); x.thickness=.035
        xb=x0-L
        for k in range(1,int(L/.16)):
            h=.55 if k%10==0 else .38 if k%5==0 else .24
            if xb+k*.16<x0-.1:
                y0=.60; courbe([(xb+k*.16,y,zt+.28*(y/.62)**2+.05) for y in[y0-h*j/8 for j in range(9)]],.016 if k%5 else .024,no)
        p=cube(xb-.02,0,-1.42,.10,1.15,.95); f1=cube(xb-.02,0,-1.60,.6,.17,.70); f2=cyl(xb-.02,0,-1.28,.17,.6,(0,math.pi/2,0)); trou(p,f1); applique(p); trou(p,f2); applique(p); put(p,ac,None,.02,2); d=cube(xb+.32,0,zt+.045,.72,.72,.05); put(d,ac,None,.02,2); [boule(xb+.42,y,zt+.075,.09,.09,.05,ac) for y in(-.2,.2)]
        lum((-9,-7,8),(0,0,0),1300,4,(1,.93,.84)); lum((6,-9,3),(1,0,0),600,3.5,(.86,.93,1)); lum((2,6,8),(0,0,0),900,3); lum((-12,-2,-.5),(xb,0,-1),260,3); cam((-14,-9.5,4.6),(-.9,0,-.9),66)
    zone=dict(cote=(.22,.78,.25,.68),ouv=(.05,.58,.24,.56),gliss=(.2,1,0,.80),metre=(0,.68,.40,.80)).get(a); base=dict(gliss='gliss_12',metre='metre_5').get(a,a+'_0')   # x0,x1,y0,y1 depuis le haut : seule partie qui change d'une image à l'autre
    if zone and n!=base and os.path.exists(f'im/{base}.jpg'): partiel(n,base,zone)
    else: rendu(n)
def partiel(n,a,Z):
    import cv2,numpy as np; s=bpy.context.scene.render; s.use_border=True; s.use_crop_to_border=False; s.border_min_x,s.border_max_x,s.border_min_y,s.border_max_y=Z[0],Z[1],1-Z[3],1-Z[2]; f=os.path.abspath(f'im/zone_{n}.png'); s.image_settings.file_format='PNG'; s.filepath=f; bpy.ops.render.render(write_still=True)
    A=cv2.imread(f'im/{a}.jpg').astype('f4'); B=cv2.imread(f)[:,:,:3].astype('f4'); h,w=A.shape[:2]; m=np.zeros((h,w),'f4'); g=14; m[int(Z[2]*h)+g*(Z[2]>0):int(Z[3]*h)-g*(Z[3]<1),int(Z[0]*w)+g*(Z[0]>0):int(Z[1]*w)-g*(Z[1]<1)]=1; m=cv2.blur(m,(17,17))[...,None]; cv2.imwrite(f'im/{n}.jpg',A*(1-m)+B*m,[1,95]); os.remove(f)
if __name__=='__main__': os.makedirs('im',exist_ok=True); [scene(n) for n in sys.argv[1:]]
