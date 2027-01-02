"""s31.py image [image…] : images 3D de l'astuce 31 (trou de vis trop large, cure-dents et colle à bois). Mêmes outils et variables K, SPP que s3d.py. Reprise possible.
Plans : ouv_0…25 (la vis lâche, la poêle tombe), cd_0…19 (trois cure-dents tombent), vid_0…23 (coupe : la vis tourne dans le vide, un tour complet), col_0…23 (on trempe), enf_0…19 (dans le trou), cas_0…19 (on casse), mord_0…47 (coupe : la vis mord), tient_-7…7 (poêle accrochée, angle en degrés), bou_0…23 (bougie qui roule)
*_vide, *_fin = décor seul"""
import sys,os,math,random,bpy
from mathutils import Vector,Matrix
from s3d import *
from s27 import vide,boule,tour
from s28 import maille,bois,zone,boite,enfants,P2
from s29 import r,sm,decor
BL,B2=(.010,.13,.27),(.022,.21,.40); CL,C2=(.62,.37,.16),(.80,.54,.27); W_=(.88,.64,.36)
KL=[(-7,-8,13),(10,-7,8)]; KW=[(-9,-15,8),(9,-13,1)]
def vis(tv=False,L=2.7):
    """origine sous la tête, tige vers -z ; tv = avec un tournevis dans la tête"""
    G=vide('V'); c=mat('aciv',(.74,.75,.77),1,.22,noise=7); put(cyl(0,0,-L/2+.2,.14,L-.4),c,G)
    for a,b,d,z in((.14,.40,.24,.0),(.004,.14,.42,-L+.21)): bpy.ops.mesh.primitive_cone_add(radius1=a,radius2=b,depth=d,location=(0,0,z),vertices=64); put(bpy.context.object,c,G)
    h=cyl(0,0,.16,.44,.11); x1=cube(0,0,.21,.52,.10,.12); x2=cube(0,0,.21,.10,.52,.12); trou(h,x1); applique(h); trou(h,x2); applique(h); put(h,c,G,.018,3)
    V=[];F=[];p=.30; T=(L-.55)/p; n=int(T*36)
    for k in range(n+1): u=2*math.pi*k/36; z=-L+.12+p*k/36; q=max(.02,min(1,.25+k/55,(n-k)/22)); a=.13*q; b=.25*q; V+=[(a*math.cos(u),a*math.sin(u),z-.06),(b*math.cos(u),b*math.sin(u),z),(a*math.cos(u),a*math.sin(u),z+.06)]
    for k in range(n): a=3*k; F+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
    maille(V,F,c,G,True)
    if tv:
        d=mat('act',(.55,.57,.60),1,.25); put(cyl(0,0,1.45,.17,2.5),d,G,.03,3); ro=mat('mtv',(.80,.03,.02),0,.30); put(cyl(0,0,4.7,.60,4.0),ro,G,.14,5); no=mat('ntv',(.02,.02,.025),0,.55)
        for k in range(8): put(cyl(.60*math.cos(k*math.pi/4),.60*math.sin(k*math.pi/4),4.8,.11,3.3),no,G,.05,3)
    return G
def cured(L=6,col=None,colle=0,casse=None,ray=.15):
    """pointe basse à l'origine, axe +z ; colle = hauteur enduite ; casse = coupé net à cette hauteur ('bas' gardé) """
    C=vide('cd'); w=mat('cd',col or W_,0,.6,noise=6); R=ray; B=[(0,0),(.03*R/.15,.03),(.07*R/.15,.40),(.125*R/.15,.95),(R,1.5),(R,2.0 if casse is None else casse-.15)]   # fuseau d'une seule pièce
    tour(B+([(R,L-2),(R,L-1.5),(.125,L-.95),(.07,L-.40),(.03,L-.03),(0,L)] if casse is None else [(R,casse-.02),(R-.01,casse),(R-.03,casse),(0,casse)]),w,C,40)
    if colle: e=.022; tour([(0,-.10),(.08,-.06),(.10,.06),(.07+e,.35),(.125+e,.95),(R+e,min(1.5,colle-.1)),(R+e,colle-.05),(R+.012,colle),(R-.02,colle+.03)],blanc(),C,40)
    return C
def morceau(L=3.0):   # partie haute, cassée : base irrégulière à l'origine
    C=vide('mo'); w=mat('cd',W_,0,.6,noise=6); rd=random.Random(5); n=28; V=[(.15*math.cos(2*math.pi*k/n),.15*math.sin(2*math.pi*k/n),rd.uniform(-.16,.10)) for k in range(n)]+[(.15*math.cos(2*math.pi*k/n),.15*math.sin(2*math.pi*k/n),.14) for k in range(n)]+[(.15*math.cos(2*math.pi*k/n),.15*math.sin(2*math.pi*k/n),L-1) for k in range(n)]+[(0,0,0),(0,0,L)]
    F=[(k+j,(k+1)%n+j,(k+1)%n+n+j,k+n+j) for j in(0,n) for k in range(n)]+[((k+1)%n,k,3*n) for k in range(n)]+[(k+2*n,(k+1)%n+2*n,3*n+1) for k in range(n)]; put(maille(V,F,None),w,C); return C
def blanc(): return mat('colle',(.93,.92,.86),0,.16)
def entre(o,p,ax,ay=0): o.location=p; o.rotation_euler=(r(ax),r(ay),0); return o
# --- mur et poêle : le mur est le plan y=0, la vis sort vers -y
def mur():
    fond(BL,False)
    for k in range(-5,7): o=put(cube(0,.6,-3.0+3.6*k,44,1.2,3.56),PEINT,None,.07,3); o.data.transform(Matrix.Translation((3.7*k,0,0))); o.location.x-=3.7*k
def poele():
    """origine = centre du trou du manche ; pend vers -z"""
    P=vide('P'); em=mat('email',(1.0,.33,.01),0,.16); no=mat('fonte',(.018,.018,.02),0,.33,noise=14); R=3.0; zc=-9.0
    D=vide('D'); D.parent=P; D.location=(0,.62,zc); D.rotation_euler=(r(90),0,0)
    tour([(0,0),(2.2,0),(2.55,.05),(2.75,.25),(R,1.0),(R+.02,1.06)],em,D); tour([(R+.02,1.06),(R-.06,1.10),(R-.14,1.04),(2.62,.34),(2.45,.16),(2.2,.12),(0,.12)],no,D)
    b=cube(0,0,-3.15,.92,.26,5.9); c=cyl(0,0,-.2,.68,.26,(math.pi/2,0,0)); u=b.modifiers.new('u','BOOLEAN'); u.object=c; u.operation='UNION'; u.solver='EXACT'; c.hide_render=True; applique(b); trou(b,cyl(0,0,0,.50,2,(math.pi/2,0,0))); applique(b); put(b,no,P,.07,4); put(cube(0,.0,-5.9,1.3,.34,.7),em,P,.1,4); return P
def boitem(objs,mg=.04):   # comme boite(), ombres portées sur le mur y=0
    bpy.context.view_layer.update(); L=[]
    for o in objs:
        for c in o.bound_box:
            p=o.matrix_world@Vector(c); p.y=min(p.y,0); L.append(P2(p))
            for l in KW: l=Vector(l); t=-p.y/max(.1,p.y-l.y); q=p+(p-l)*t; L.append(P2(q))
    x=[a for a,_ in L]; y=[b for _,b in L]; return max(0,min(x)-mg),min(1,max(x)+mg),max(0,min(y)-mg*.6),min(1,max(y)+mg*.6)
def lumur(): lum(KW[0],(0,0,-3),2900,4,(1,.94,.86)); lum(KW[1],(0,0,-5),900,5,(.84,.92,1)); lum((0,-9,12),(0,0,-2),900,4)
def bloc(plein=False):
    """planche coupée en deux : face coupée y=0, dessus z=0, trou large au milieu"""
    b=cube(0,3,-2.4,18,6,4.8); trou(b,cyl(0,0,-1.55,.40,3.3)); applique(b); put(b,bois('co',CL,C2,.5,(.35,2.4,2.4),.2),None,.035,3)
def lums(e=1): lum((-7,-8,13),(0,0,1),2000*e,4.5,(1,.94,.86)); lum((10,-7,8),(0,0,1),900*e,4,(.84,.92,1)); lum((3,11,11),(0,0,1),1300*e,4); lum((-3,20,8),(0,45,4),4500,12)
def table():
    global PEINT
    b=put(cube(0,0,-.6,40,9,1.2),None,None); trou(b,cyl(0,0,-.5,.40,3)); applique(b); put(b,PEINT,None,.05,3)
    t=cyl(0,0,-.045,.47,.10); trou(t,cyl(0,0,-.5,.395,3)); applique(t); put(t,mat('ch',(.60,.36,.15),0,.7),None)   # bois nu au bord du trou
    put(cyl(0,0,-.13,.41,.05),mat('fd',(.03,.015,.008),0,.9))
CP=(.20,-.02); PI=[(-.19,0,6,7),(.19,.05,-5,-8)]   # écart des deux cure-dents, inclinaisons
def duo(h,**k):   # deux cure-dents, pointe basse à la hauteur h
    L=[]
    for x,y,ax,ay in PI: C=cured(**k); C.rotation_euler=(r(ax),r(ay),0); bpy.context.view_layer.update(); d=C.matrix_world.to_3x3()@Vector((0,0,1)); C.location=Vector((x,y,0))+d*h; L.append(C)
    return L
def scene(n):
    global PEINT
    a,z=n.split('_'); vd=z=='vide'; fi=z=='fin'; i=0 if vd or fi else float(z); reset(); s=bpy.context.scene; s.cycles.adaptive_threshold=.02; D=[]; base=a+'_vide'; PEINT=bois('peint',BL,B2,.42,(.30,2.2,2.2),.22)
    if a in('ouv','tient'):
        mur(); lumur(); cam((-5.2,-24,-1.0),(.25,0,-5.35),50)
        if a=='ouv': put(cyl(0,.01,0,.42,.06,(math.pi/2,0,0)),mat('ch',(.50,.29,.12),0,.7)); put(cyl(0,-.005,0,.36,.06,(math.pi/2,0,0)),mat('fd',(.02,.01,.006),0,.95))
        base='ouv_vide' if a=='ouv' else 'tient_vide'
        if not vd:
            V=vis(); P=poele()
            if a=='tient': V.location=(0,-1.25,0); V.rotation_euler=(r(90),0,0); P.location=(0,-.80,-.33); P.rotation_euler=(0,r(i),0)
            else:
                k=i; e=sm(k/7); t=max(0,k-6); g=.5*.115*t*t
                V.rotation_euler=(r(90+20*e+9*t),r(3*t),0); V.location=(0,-1.25-.75*e-.10*t,-.10*e-g*1.02)
                P.rotation_euler=(r(-1.2*t),r(1.6*t),0); P.location=(.01*t,-.80-.45*e-.09*t,-.33-.18*e-g)
            D=[V,P]
    if a in('vid','mord'):
        decor((.42,.05,.06) if a=='vid' else (.02,.34,.24)); bloc(); lum((-6,-9,7),(0,0,-1),1100,3.5,(1,.94,.86)); lum((7,-9,3),(0,0,-1),480,3,(.84,.92,1)); lum((2,7,9),(0,0,0),900,3); lum((-3,20,8),(0,45,4),4500,12); cam((-2.6,-12.5,4.1),(.05,0,-.35),58)
        if a=='mord':
            for x,y in((-.215,.03),(.215,.03)): C=cured(casse=3.13,ray=.175,col=(.93,.56,.20)); C.location=(x,y,-3.17)
            g=blanc(); b=cyl(0,.0,-1.62,.395,3.1); trou(b,cube(0,-.5,-1.5,2,1.42,5)); applique(b); put(b,g)   # colle entre les cure-dents
        if not vd:
            V=vis(True); D=[V]
            if a=='vid': q=r(-15*i); V.rotation_euler=(r(3.0)*math.cos(q),r(3.0)*math.sin(q),q); V.location=(0,.02,.04)
            else: f=min(1,i/47); d=.96*(1-f); V.location=(0,.04,-.08+d); V.rotation_euler=(0,0,2*math.pi*d/.30)
    if a=='cd':
        decor((.95,.50,.03)); put(cube(0,0,-.6,40,16,1.2),mat('bl',(.90,.47,.03),0,.45),None,.05,3); lums(.9); cam((-2.0,-10.2,8.0),(0,0,.1),54)
        if not vd:
            for j,(x,y,ang) in enumerate(((-.2,1.3,24),(.3,.0,-9),(-.1,-1.35,13))):
                t=max(0,min(1,(i-3.5*j)/9)); h=.15+7.5*(1-t*t); ta=0 if t<1 else max(0,1-(i-3.5*j-9)/4); C=cured(L=6.4); C.rotation_euler=(0,r(90-22*(1-t)-5*math.sin(ta*math.pi)*(t>=1)),r(ang)); bpy.context.view_layer.update(); C.location=Vector((x,y,h+.22*math.sin(ta*math.pi)))-C.matrix_world.to_3x3()@Vector((0,0,3.2)); D.append(C)
    if a=='col':
        decor((.02,.30,.33)); put(cube(0,0,-.6,40,16,1.2),mat('pl',(.02,.25,.28),0,.45),None,.05,3); lums(.85); cam((-1.4,-12.0,7.4),(.1,0,1.1),54); g=blanc()
        for x,y,A,B,C_ in((0,0,1.75,1.45,.34),(1.35,-.5,.75,.65,.24),(-1.3,.5,.85,.7,.26),(.3,.95,.95,.7,.26)): boule(x,y,0,A,B,C_,g)
        if not vd:
            b=1-sm(i/9) if i<=9 else sm((i-12)/11); k=dict(colle=1.7) if i>9 else {}
            for x,y,ax,ay in((-.25,0,9,16),(.35,-.1,6,24)): C=cured(L=6.6,**k); C.rotation_euler=(r(ax),r(ay),0); C.location=(x+.9*b,y,.05+2.5*b); D.append(C)
    if a in('enf','cas'):
        decor((.95,.50,.03)); table(); lums(); cam((-2.4,-13.4,8.0),(.1,0,1.05),56)
        if a=='enf' and not vd: D=duo(-3.0+4.2*(1-sm(i/19)),colle=2.95)
        if a=='cas':
            for x,y,_,_ in PI: C=cured(casse=1.9); C.location=(x,y,-1.86)
            g=blanc(); [boule(x,y,-.03,c,c,.045,g) for x,y,c in((-.02,-.20,.13),(.0,.24,.14),(.33,-.12,.08),(-.33,.14,.08))]
            if not vd and not fi:
                for (x,y,ax,ay),q in zip(PI,(0,2)):
                    k=max(0,i-q); M=morceau(3.0); D.append(M)
                    if k<=6: M.location=(x,y,.02); M.rotation_euler=(r(ax),r(ay+30*sm(k/6)),0)
                    else: t=k-6; M.location=(x+.42*t,y-.10*t,.02+.34*t-.5*.040*t*t); M.rotation_euler=(r(ax),r(ay+30+24*t),0)
    if a=='bou':
        decor((.28,.07,.40)); put(cube(0,0,-.6,40,16,1.2),bois('pla',(.16,.062,.022),(.30,.13,.05),.42,(.30,2.2,2.2),.22),None,.07,4); lum((-5,-6,8),(0,0,.5),700,3,(1,.94,.86)); lum((6,-5,5),(0,0,.5),330,2.5,(.84,.92,1)); lum((0,8,7),(0,0,.5),500,3); lum((-3,20,8),(0,45,4),4500,12); cam((-1.6,-10.8,6.6),(.05,-.2,.35),54)
        V=vis(); V.location=(0,.55,1.75); V.rotation_euler=(0,0,r(20))
        if not vd:
            d=7.5*(1-sm(i/23)**.8); B=vide('B'); ci=mat('cire',(.95,.84,.58),0,.38); c=cyl(0,0,0,.52,3.6); put(c,ci,B,.10,5); put(cyl(0,0,-1.85,.055,.45),mat('meche',(.10,.07,.05),0,.9),B); boule(0,0,-1.78,.30,.30,.07,ci,B)
            an=r(18); B.rotation_mode='QUATERNION'; ax=Vector((math.cos(an),math.sin(an),0)); u=Vector((ax.y,-ax.x,0)); p=Vector((.15,-1.15,.52))+u*d*.9; B.location=p
            B.rotation_quaternion=(Matrix.Rotation(d*.9/.52,4,ax)@ax.to_track_quat('Z','Y').to_matrix().to_4x4()).to_quaternion(); D=[B]
    bpy.context.view_layer.update()
    if D:
        ob=[o for d in D for o in enfants(d)]; Z=boitem(ob) if a in('ouv','tient') else boite(ob,KL,.045)
        if Z[0]<Z[1] and Z[2]<Z[3]: return zone(n,Z,base)
    rendu(n)
if __name__=='__main__':
    os.makedirs('im',exist_ok=True)
    for n in sys.argv[1:]:
        if not os.path.exists(f'im/{n}.jpg'): scene(n)
