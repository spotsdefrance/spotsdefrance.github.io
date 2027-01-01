"""s30.py image [image…] : images 3D de l'astuce 30 (clou émoussé, la planche ne se fend plus). Mêmes outils et variables K, SPP que s3d.py. Reprise possible.
Plans : ouv_K (deux coups, la planche s'ouvre), aig_0…1 et plat_0…1 (fibres du bois : clou pointu, clou émoussé), pose_0…1 (clou retourné, pince qui arrive), env_K (coups sur la pointe), mac_0…1 (pointe de près, 0 = neuve, 1 = aplatie), bon_K (clou émoussé, planche entière), vis_0…11 (vis qui tourne dans le vide)
*_vide, *_fin = décor seul"""
import sys,os,math,random,bpy,bmesh
from mathutils import Vector,Matrix
from s3d import *
from s27 import vide,boule
from s28 import maille,bois,pince,marteau,zone,boite,enfants
from s29 import r,sm,dirv,pin,frappe,decor,lums,KL,coups,planche
CL,C2=(.62,.37,.16),(.80,.54,.27)
def clou(h,e=0,L=3.0,haut=True,ang=None):
    """e = pointe écrasée de 0 à 1 ; haut=False : posé sur la tête, pointe en l'air ; ang = inclinaison pendant le retournement"""
    G=vide('G'); a=mat('clou',(.70,.71,.74),1,.24,noise=7); d=.30-.20*e; put(cyl(0,0,-(L-.30)/2-.02,.092,L-.34),a,G)
    bpy.ops.mesh.primitive_cone_add(radius1=.004+.096*e,radius2=.092,depth=d,location=(0,0,-L+.30-d/2),vertices=48); put(bpy.context.object,a,G,.012*e+.001,2); put(cyl(0,0,-.045,.27,.09),a,G,.025,3)
    [put(cyl(0,0,-.17-.07*k,.099,.022),a,G) for k in range(4)]
    G.location=(0,0,h); G.rotation_euler=(0,(0 if haut else math.pi) if ang is None else r(ang),0); return G
def fente(b,i,g=.34):   # même fente que la 29, ouverture plus grande
    w=.03+g*sm(i); c=[(1.6,0,1.0),(.9,.05,.95),(.45,-.05,.85),(0,.03,.75),(-.6,-.06,.55),(-1.3,.05,.38),(-2.1,-.05,.2)]; c=[p for p in c if p[0]>-1.3-1.7*i]+[(-1.6-1.7*i,.03,0)]; m=len(c)
    V=[(x,y+s_*w*q*(1+.25*math.sin(x*9)),z_) for z_ in(-2,.5) for s_ in(1,-1) for x,y,q in c]; I=lambda t,s_,k:t*2*m+s_*m+k; F=[]
    for k in range(m-1): F+=[(I(1,0,k),I(1,0,k+1),I(1,1,k+1),I(1,1,k)),(I(0,0,k),I(0,1,k),I(0,1,k+1),I(0,0,k+1)),(I(0,0,k),I(0,0,k+1),I(1,0,k+1),I(1,0,k)),(I(0,1,k),I(1,1,k),I(1,1,k+1),I(0,1,k+1))]
    F+=[(I(0,0,0),I(1,0,0),I(1,1,0),I(0,1,0))]; o=maille(V,F,None); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); trou(b,o); b.modifiers.move(len(b.modifiers)-1,0)
A=17; OUV=[(2.3,A*(1-(k/6)**2),None) for k in range(6)]+[(1.75,0,.12)]+[(1.75,A*sm(k/8),min(.35,.12+.1*k)) for k in range(1,9)]+[(1.75,A*(1-(k/6)**2),.35) for k in range(6)]+[(1.1,0,.55)]+[(1.1,A*sm(k/8),min(1,.55+.12*k)) for k in range(1,9)]
BON=coups([1.75,.85,.03],18); ENV=coups([3.0,2.94,2.90],13,6,8,1); ECR=[0]*6+[.55]*15+[1]*9   # pointe écrasée à l'impact
# --- fibres du bois vues de tout près ; le clou est grossi
RN=.40; PT=1.25
def fibres(i,plat):
    """i = enfoncement de 0 à 1. Clou pointu : les fibres s'écartent et la fente file devant. Clou émoussé : les fibres du milieu sont coupées, les autres bougent à peine"""
    z0=1.5-3.3*i; rd=random.Random(4); H_=.46; N=12; X=[-7+.14*k for k in range(101)]
    def ray(z):   # rayon du clou à la hauteur z
        u=z-z0
        if u<=0: return 0
        return RN if plat else RN*min(1,u/PT)
    for c in range(4):
        zc=-.24-H_*c; R=ray(zc+.1)
        for k in range(N):
            y=(k-(N-1)/2)*.46; s=1 if y>0 else -1; n=abs(y)/.46-.5
            j=rd.uniform(-.10,.10); col=[a*(1+j)*(.86 if k%2 else 1.06) for a in(.60,.32,.115)]; V=[]; seg=[]
            av=0 if plat else max(0,min(1,(zc+1.4-z0)/2.2))*.20*min(1,max(0,-z0)*2)   # la fente court plus bas que la pointe
            for x in X:
                if plat: d=max(0,R-.02)*math.exp(-(x/.75)**2)*.62*math.exp(-n*.9)
                else: L_=6.5 if x<0 else 30; d=1.45*max(R,av)*max(0,1-abs(x)/L_)**1.0*(.55+.45*math.exp(-n*.35))+(.0)
                seg.append((x,y+s*d))
            coupe=plat and n<1 and R>0   # fibres tranchées sous le clou
            P=[[q for q in seg if q[0]<-RN*.86],[q for q in seg if q[0]>RN*.86]] if coupe else [seg]
            m=mat('f',col,0,.55,noise=3)
            for S in P:
                V=[];F=[]
                for x,yy in S:
                    b=-.16*max(0,1-(abs(x)-RN*.86)/.8)**2 if coupe else 0
                    V+=[(x,yy+dy*.215,zc+dz*.225+b) for dy,dz in((-1,-1),(1,-1),(1,1),(-1,1))]
                n_=len(S); F=[(4*a+q,4*a+4+q,4*a+4+(q+1)%4,4*a+(q+1)%4) for a in range(n_-1) for q in range(4)]+[(0,1,2,3),(4*n_-1,4*n_-2,4*n_-3,4*n_-4)]; o=maille(V,F,None); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); put(o,m,None,.05,3)
    a=mat('clou',(.42,.45,.50),1,.38,noise=5); G=vide('G'); d=.16 if plat else PT
    put(cyl(0,0,d+4,RN,8),a,G); bpy.ops.mesh.primitive_cone_add(radius1=RN*.97 if plat else .012,radius2=RN,depth=d,location=(0,0,d/2),vertices=64); put(bpy.context.object,a,G,.03 if plat else .002,3); G.location=(0,0,z0+(.02 if plat else 0))
def vistour(a):   # vis de face, tête sortie du trou, qui tourne de a degrés
    G=vide('V'); c=mat('aciv',(.74,.75,.77),1,.22,noise=7); put(cyl(0,0,.15,.13,1.9),c,G); bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.38,depth=.20,location=(0,0,1.15)); put(bpy.context.object,c,G)
    h=cyl(0,0,1.28,.42,.12); x1=cube(0,0,1.33,.50,.09,.12); x2=cube(0,0,1.33,.09,.50,.12); trou(h,x1); applique(h); trou(h,x2); applique(h); put(h,c,G,.018,3)
    V=[];F=[];n=240      # filet en hélice
    for k in range(n+1): t=k/n; u=2*math.pi*6*t; z=-.5+1.45*t; V+=[(.12*math.cos(u),.12*math.sin(u),z-.055),(.215*math.cos(u),.215*math.sin(u),z),(.12*math.cos(u),.12*math.sin(u),z+.055)]
    for k in range(n): a_=3*k; F+=[(a_,a_+3,a_+4,a_+1),(a_+1,a_+4,a_+5,a_+2)]
    maille(V,F,c,G,True); G.rotation_euler=(0,0,r(a)); return G
def scene(n):
    a,z=n.split('_'); vd=z=='vide'; fi=z.startswith('fin'); i=0 if vd or fi else float(z); reset(); s=bpy.context.scene; s.cycles.adaptive_threshold=.02; D=[]; base=a+'_vide'
    if a=='ouv':
        decor((.03,.16,.42)); b=planche(CL,C2,16,6.2,-6.6,0); lums()
        if fi: fente(b,.35 if z=='fin35' else 1); clou(1.75 if z=='fin35' else 1.1)
        elif not vd:
            h,g,f=OUV[int(i)]; D=[clou(h),frappe(h,g,150)]
            if f: fente(b,f)
            base='ouv_vide' if not f else 'ouv_fin35' if f==.35 else 'ouv_fin' if f==1 else None
        cam((5.4,-13.6,9.4),(-.45,0,.85),54)
    if a=='bon':
        decor((.02,.34,.24)); planche(CL,C2,16,6.2,-6.6,0); lums()
        if not vd and not fi: h,g=BON[int(i)]; D=[clou(h,1),frappe(h,g,150)]
        if fi: clou(.03,1)
        cam((5.4,-13.6,9.4),(-.45,0,.85),54)
    if a in('pose','env'):
        decor((.95,.50,.03)); put(cube(1.2,.6,-.9,9,6.5,1.8),mat('bloc',(.33,.35,.38),1,.42,noise=2.5),None,.16,5); lums(1.05); cam((-2.4,-14.5,6.8),(.62,0,1.72),60)
        if a=='pose' and not vd: k=sm(i/.55); q=sm((i-.66)/.34); D=[clou(4.6-4.6*sm((i-.10)/.45),0,ang=-180*sm(i/.50)),pin(11-7.9*q,-24)]; D[0].location.z=3.7*(1-sm(i/.55))+.6*math.sin(math.pi*min(1,i/.50))
        if a=='env':
            pin(3.1,-24)
            if not vd: k=int(i); h,g=ENV[k]; e=ECR[k]; D=[clou(0,e,2.98-.10*e,False),frappe(2.98-.10*e+.02,g,158)]
    if a=='mac':
        decor((.95,.50,.03)); clou(0,i,3-.10*i,False); lum((-3,-4,5.5),(0,0,2.9),230,1.6,(1,.94,.86)); lum((3,-3,3),(0,0,2.9),130,1.4,(.84,.92,1)); lum((1,3,5),(0,0,2.9),170,1.5); lum((-3,20,8),(0,45,4),4500,12); cam((-.5,-5.2,4.15),(.0,0,2.66),88,fs=5,foc=(0,-.05,2.85))
    if a in('aig','plat'):
        decor((.42,.05,.06) if a=='aig' else (.02,.34,.24),-9); fibres(i,a=='plat'); lum((-6,-5,9),(0,0,0),1000,3,(1,.93,.84)); lum((7,-6,6),(0,0,0),500,3,(.84,.92,1)); lum((2,8,8),(0,0,0),700,3); lum((-3,20,8),(0,45,4),4000,12); cam((3.9,-9.6,10.6),(.35,-.25,-.25),54)
    if a=='vis':
        decor((.28,.07,.40)); planche((.16,.062,.022),(.30,.13,.05)); put(cyl(0,0,.004,.30,.01),mat('trou',(.03,.015,.008),0,.9)); lum((-5,-6,8),(0,0,.5),700,3,(1,.94,.86)); lum((6,-5,5),(0,0,.5),330,2.5,(.84,.92,1)); lum((0,8,7),(0,0,.5),500,3); lum((-3,20,8),(0,45,4),4500,12)
        w=mat('cd',(.86,.62,.34),0,.6); C=vide('cd'); put(cyl(0,0,0,.075,3.0,(0,math.pi/2,0)),w,C)
        for s_ in(1,-1): bpy.ops.mesh.primitive_cone_add(radius1=.075,radius2=.008,depth=.8,location=(s_*1.9,0,0),rotation=(0,s_*math.pi/2,0)); put(bpy.context.object,w,C)
        C.location=(.25,-1.0,.08); C.rotation_euler=(0,0,r(10)); cam((-1.6,-9.6,6.2),(.05,-.35,-.25),54)
        if not vd: D=[vistour(7.5*i)]
    if not bpy.context.scene.world: fond((0,0,0),False)
    bpy.context.view_layer.update()
    if D and base: zone(n,boite([o for d in D for o in enfants(d)],KL,.045),base)
    else: rendu(n)
if __name__=='__main__':
    os.makedirs('im',exist_ok=True)
    for n in sys.argv[1:]:
        if not os.path.exists(f'im/{n}.jpg'): scene(n)
