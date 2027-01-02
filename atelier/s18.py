import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src','lib5.src'):exec(open(_f).read())
import json
MASK=W0[:];W0=[q for q in W0 if q!='masque']
# Marais salants roses a l'aube : je suis a l'etage de la maison du paludier, batie en blocs de sel ; dehors la cour, le canal, le damier des bassins et la ville taillee dans des cristaux de sel geants
CAMZ=14.;SH=-.072;cam.shift_y=SH;cam.angle=math.radians(62);co.location=(0,0,CAMZ);YC=2.
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
nz=lambda x,y,e,s=0:noise.noise(Vector((x/e,y/e,s)))
t0=time.time()
# ---------- ciel du monde (pour les reflets dans l'eau)
nt=w.node_tree;L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements
for p_,c_ in((.0,(.92,.50,.40)),(.06,(1.0,.56,.46)),(.16,(.88,.50,.55)),(.34,(.52,.44,.66)),(1.,(.22,.34,.64))):
    q=e[0] if p_==0 else (e[1] if p_==1. else e.new(p_));q.color=(*c_,1)
L.new(sp.outputs[2],rp.inputs[0])
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.3,1.3,9.);L.new(tc.outputs['Generated'],mp.inputs[0]);no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=6;L.new(mp.outputs[0],no.inputs['Vector'])
k=nt.nodes.new('ShaderNodeMapRange');k.inputs['From Min'].default_value=.50;k.inputs['From Max'].default_value=.74;k.inputs['To Max'].default_value=.6;L.new(no.outputs[0],k.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';L.new(k.outputs[0],mx.inputs[0]);L.new(rp.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1.25,.80,.66,1);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.62
# ---------- matieres
def sel(nm,c1,c2,ech,bump=.5,dist=.05,ro=.6):m=bruite(nm,c1,c2,ech,ro,bump,dist);return m
SB=[sel('sela',(.62,.50,.47),(.86,.78,.74),2.2),sel('selb',(.66,.46,.42),(.88,.70,.64),2.0),sel('selc',(.52,.44,.44),(.78,.70,.68),2.6)];SBL=sel('selblanc',(.74,.66,.65),(.95,.90,.88),3.,.6,.06)
JO=base('joint',(.40,.31,.29),.9);BO=teinte(bruite('bois',(.10,.075,.060),(.30,.235,.185),2.2,.85,.6,.04,(1,1,1)),.48,.52,.75,1.25);BC=bruite('boisc',(.34,.26,.19),(.56,.45,.34),3,.85,.4,.03);BP=bruite('boisp',(.06,.20,.22),(.15,.36,.37),3,.7,.5,.02)
BA=[bruite('bard%d'%i,a,b_,1.9,.85,.7,.03) for i,(a,b_) in enumerate((((.07,.16,.17),(.17,.31,.31)),((.10,.20,.20),(.24,.38,.36)),((.15,.17,.17),(.33,.35,.34)),((.06,.12,.14),(.14,.24,.26))))]
BB2=[bruite('barr%d'%i,a,b_,1.9,.85,.7,.03) for i,(a,b_) in enumerate((((.20,.07,.06),(.40,.17,.13)),((.26,.10,.08),(.48,.22,.17)),((.22,.14,.12),(.40,.28,.23))))]
NOI=base('noir',(.03,.022,.02),.6);FER=base('fer',(.05,.05,.055),.4);F1=base('f1',(.9,.6,.3),.4,(1,.50,.18),1.5);F0=base('f0',(.09,.10,.13),.08);LA=base('la',(1,.7,.35),.5,(1,.50,.17),6)
ROS=base('ros',(.90,.40,.38),.7);ROC_=base('roc_',(.86,.22,.18),.7);NOB=base('nob',(.03,.025,.03),.6)
ET=[etoffe('et0',(.86,.78,.70)),etoffe('et1',(.10,.34,.38),(.80,.74,.66),.5),etoffe('et2',(.70,.24,.18)),etoffe('et3',(.84,.62,.34))]
TER=roc_mat('digue',(.50,.40,.37),(.88,.80,.77),.9,(.25,.145,.105),.42,.30,.7,.15)
COURS=bruite('cour',(.235,.145,.110),(.43,.295,.235),.55,.9,.5,.05);_n=COURS.node_tree;_L=_n.links;_b=_n.nodes['Principled BSDF'];_o=_b.inputs['Base Color'].links[0].from_socket
def _nn(sc_,lo,hi):
    a=N(COURS,'ShaderNodeTexNoise',Scale=sc_,Detail=9,Roughness=.68);g=N(COURS,'ShaderNodeNewGeometry');_L.new(g.outputs['Position'],a.inputs['Vector']);k=N(COURS,'ShaderNodeMapRange');k.inputs['From Min'].default_value=lo;k.inputs['From Max'].default_value=hi;_L.new(a.outputs[0],k.inputs[0]);return k.outputs[0]
for _f,_c in((_nn(.16,.50,.66),(.66,.55,.50,1)),(_nn(2.6,.60,.72),(.16,.10,.075,1))):_m=N(COURS,'ShaderNodeMix');_m.data_type='RGBA';_L.new(_f,_m.inputs[0]);_L.new(_o,_m.inputs[6]);_m.inputs[7].default_value=_c;_o=_m.outputs[2]
_L.new(_o,_b.inputs['Base Color'])
def eau(nm,c1,c2,r_=.035):
    m=bruite(nm,c1,c2,.055,r_,.0,.01,(1,1,1),.30,.70);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];g=N(m,'ShaderNodeNewGeometry');mp=[n for n in nt.nodes if n.type=='MAPPING'][0];L.new(g.outputs['Position'],mp.inputs[0]);no=N(m,'ShaderNodeTexNoise',Scale=.9,Detail=3);L.new(g.outputs['Position'],no.inputs['Vector']);bp=N(m,'ShaderNodeBump',Strength=.05,Distance=.05);L.new(no.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
EA_=[eau('eau0',(.54,.15,.15),(.80,.31,.28)),eau('eau1',(.62,.17,.09),(.86,.36,.22)),eau('eau2',(.60,.30,.32),(.84,.52,.50)),eau('eau3',(.05,.20,.22),(.14,.36,.36)),eau('eau4',(.34,.12,.20),(.55,.24,.33)),eau('eau5',(.03,.11,.13),(.07,.20,.21))]
CRO=bruite('croute',(.66,.50,.48),(.95,.88,.86),.9,.55,.7,.08)
# cristal de la ville : rose translucide, bandes de croissance
def cristal_(nm,c1,c2):
    m=bruite(nm,c1,c2,.05,.13,.25,.5,(1,1,.25),.28,.72);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0];src=b.inputs['Base Color'].links[0].from_socket
    g=N(m,'ShaderNodeNewGeometry');s=N(m,'ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);k=N(m,'ShaderNodeMapRange');k.inputs['From Max'].default_value=85;L.new(s.outputs[2],k.inputs[0]);r=N(m,'ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.86,.56,.60,1);r.color_ramp.elements[1].color=(1.1,1.06,1.06,1);L.new(k.outputs[0],r.inputs[0]);mm=N(m,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1;L.new(src,mm.inputs[6]);L.new(r.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);b.inputs['Emission Color'].default_value=(1,.38,.34,1);b.inputs['Emission Strength'].default_value=.035
    tr=N(m,'ShaderNodeBsdfTranslucent');L.new(mm.outputs[2],tr.inputs[0]);ms=N(m,'ShaderNodeMixShader');ms.inputs[0].default_value=.36;L.new(b.outputs[0],ms.inputs[1]);L.new(tr.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],o.inputs[0]);return m
CRI=[cristal_('cri0',(.70,.52,.55),(.96,.86,.85)),cristal_('cri1',(.80,.62,.60),(.98,.92,.88)),cristal_('cri2',(.58,.46,.58),(.86,.74,.82))]
TAM=[feuil('fl0',(.42,.13,.17),(.84,.40,.42),.45),feuil('fl1',(.55,.22,.25),(.92,.58,.56),.45),feuil('fl2',(.14,.20,.10),(.32,.38,.20),.4)];SAM=[feuil('fl3',(.24,.075,.065),(.50,.21,.15),.35),feuil('fl4',(.16,.17,.07),(.36,.33,.15),.35),feuil('fl5',(.40,.12,.13),(.66,.28,.22),.35)];TRO=bruite('tro',(.10,.065,.05),(.27,.20,.16),2.6,.9,.8,.05,(1,1,.3));PAI=feuil('fl6',(.42,.30,.16),(.72,.56,.32),.35)
g_=groupe;LP=[]
def sph(p,s,m,seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
# ---------- le damier : reperes obliques, alignes sur la ville
AN=.172
def WP(u,v):
    x=u*math.cos(AN)+v*math.sin(AN)-3.;y=-u*math.sin(AN)+v*math.cos(AN)+50.;k=min(1,v/40+.2)
    return Vector((x+3.2*nz(u,v,38,1)*k+1.0*nz(u,v,11,4)*k,y+3.2*nz(u,v,42,2)*k+.8*nz(u,v,12,7)*k,0))
random.seed(18)
VS=[0.];
while VS[-1]<560:VS.append(VS[-1]+random.uniform(.8,1.25)*(11+.15*VS[-1]))
CW=5.2 # demi-largeur du canal
DV=[];DF=[];EDG=[]
def digue(u0,v0,u1,v1,la,h):
    l=math.hypot(u1-u0,v1-v0);d0=max(20,WP((u0+u1)/2,(v0+v1)/2).y);n=max(3,int(l/max(.6,d0/130)));b=len(DV);du,dv=(u1-u0)/l,(v1-v0)/l
    PR=((-1.25,-.25),(-.92,.06),(-.62,.72),(-.3,1.),(.3,1.),(.62,.72),(.92,.06),(1.25,-.25))
    for i in range(n+1):
        t=i/n;u,v=u0+(u1-u0)*t,v0+(v1-v0)*t
        for k,zz in PR:
            q=WP(u-dv*k*la,v+du*k*la);e_=nz(q.x,q.y,1.7,3);DV.append((q.x+.16*la*e_*dv,q.y+.16*la*e_*du,zz*h*(1+.35*nz(q.x,q.y,2.3,8)) if zz>0 else zz))
    for i in range(n):DF.extend([(b+i*8+j,b+i*8+j+1,b+(i+1)*8+j+1,b+(i+1)*8+j) for j in range(7)])
    EDG.append((u0,v0,u1,v1,la,h))
CEL=[];SELC=[]
for j,(va,vb) in enumerate(zip(VS,VS[1:])):
    for sg in(-1,1):
        u=CW+1.6;lim=(40+.78*(vb+60))
        US=[u]
        while US[-1]<lim:US.append(US[-1]+random.uniform(.65,1.5)*(13+.10*(vb-va)+.055*va)*1.5)
        digue(sg*(CW+.8),va,sg*(CW+.8),vb,1.15,.60)
        for a,b_ in zip(US,US[1:]):
            r=random.random();k=random.choices((0,1,2,3,4,6),(25,22,22,17,7,7))[0]
            if k==6 and WP(sg*a,va).y<52:k=2
            CEL.append((sg,a,b_,va,vb,k));digue(sg*b_,va,sg*b_,vb,.62 if random.random()<.75 else 1.05,.5)
        digue(sg*(CW+.8),vb,sg*US[-1],vb,.75 if j%3 else 1.3,.55 if j%3 else .8)
put(mk(DV,DF,TER,True))
for sg,a,b_,va,vb,k in CEL:
    n=7;V=[tuple(WP(sg*(a+(b_-a)*i/n),va+(vb-va)*q/n)) for q in range(n+1) for i in range(n+1)];F=[(q*(n+1)+i,q*(n+1)+i+1,(q+1)*(n+1)+i+1,(q+1)*(n+1)+i) for q in range(n) for i in range(n)]
    if sg<0:F=[f[::-1] for f in F]
    if k==6:
        n=40 if va<150 else 14;V=[];
        for q in range(n+1):
            for i in range(n+1):p=WP(sg*(a+(b_-a)*i/n),va+(vb-va)*q/n);V.append((p.x,p.y,.10+.10*nz(p.x,p.y,1.1,5)+.10*nz(p.x,p.y,5,2)))
        F=[(q*(n+1)+i,q*(n+1)+i+1,(q+1)*(n+1)+i+1,(q+1)*(n+1)+i) for q in range(n) for i in range(n)];F=[f[::-1] for f in F] if sg<0 else F;SELC.append((sg,a,b_,va,vb))
    put(mk(V,F,CRO if k==6 else EA_[k],k==6))
n=60;V=[];[V.extend([tuple(WP(-CW-1,-30+620*i/n)),tuple(WP(CW+1,-30+620*i/n))]) for i in range(n+1)];put(mk([(x,y,-.02) for x,y,z in V],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],EA_[5]))
put(mk([(-1500,300,-.12),(1500,300,-.12),(1500,1500,-.12),(-1500,1500,-.12)],[(0,1,2,3)],EA_[2]));put(mk([(-400,20,-.3),(400,20,-.3),(400,320,-.3),(-400,320,-.3)],[(0,1,2,3)],EA_[2]))
print('damier',len(CEL),round(time.time()-t0))
# tas de sel
def tas(r,h,sd,m=SBL,n=40,M=9):
    V=[]
    for j in range(M+1):
        t=j/M
        for k in range(n):a=2*math.pi*k/n;q=r*t*(1+.10*math.sin(a*2+sd)+.10*noise.noise(Vector((math.cos(a)*2,math.sin(a)*2,sd+t*2))));V.append((q*math.cos(a),q*math.sin(a),h*(1-t)**1.05*(1-.12*math.exp(-t*9))+.05*noise.noise(Vector((q*math.cos(a)*3,q*math.sin(a)*3,sd)))))
    return mk(V,[(j*n+k,(j+1)*n+k,(j+1)*n+(k+1)%n,j*n+(k+1)%n) for j in range(M) for k in range(n)],m,True)
TS=[tas(1.,.72,k*3.3) for k in range(5)]
def pose_tas(x,y,z,s):put(random.choice(TS),(x,y,z),(0,0,random.uniform(0,6)),(s,s*random.uniform(.9,1.1),s*random.uniform(.85,1.1)))
# plantes des digues
SA=[couronne(1.,.8,330,.20,f_) for f_ in SAM]
def touffe(m,n=60,l0=.3,l1=.8,ev=.35,w_=.013):
    V=[];F=[]
    for _ in range(n):a=random.uniform(0,6.28);d=Vector((math.cos(a)*ev,math.sin(a)*ev,1)).normalized();p=Vector((random.gauss(0,.14),random.gauss(0,.14),0));l=random.uniform(l0,l1);s=Vector((-d.y,d.x,0)).normalized()*w_;b=len(V);V+=[tuple(p-s),tuple(p+s),tuple(p+d*l+Vector((d.x,d.y,-.1))*l*.4)];F.append((b,b+1,b+2))
    return mk(V,F,m)
TO=[touffe(PAI),touffe(SAM[1]),touffe(PAI,90,.6,1.3,.25)]
print('plantes',round(time.time()-t0))
# ---------- maisons de blocs de sel
def mur_blocs(w,d,h,sd=0,dz=.42):
    R_=random.Random(sd);z=0;r=0
    while z<h-.05:
        hh=min(dz*R_.uniform(.92,1.06),h-z)
        for a in range(4):
            L_=w if a%2==0 else d;o=(d if a%2==0 else w)/2;u=-L_/2+(.35 if r%2 else 0)*(1 if a%2 else 1);an=a*math.pi/2
            if r%2:pass
            while u<L_/2-.02:
                l=min(R_.uniform(.62,1.05),L_/2-u);l=l if L_/2-u-l>.25 else L_/2-u;n=Vector((math.sin(an),-math.cos(an),0))*(o-.17+R_.uniform(-.025,.03))+Vector((math.cos(an),math.sin(an),0))*(u+l/2)
                boite((n.x,n.y,z),(l-.035,.36,hh-.03),SB[0 if (q:=R_.random())<.55 else 1 if q<.82 else 2],an+R_.uniform(-.012,.012));u+=l
        z+=hh;r+=1
    boite((0,0,0),(w-.10,d-.10,h),JO)
def fenetre(w,h,lum,vo):
    boite((0,-.02,0),(w,.08,h),lum)
    for x in(-w/2-.05,0,w/2+.05):boite((x,-.08,-.05),(.12 if x else .05,.15,h+.1),BC if x else BO)
    for z in(-.12,h*.55,h):boite((0,-.09 if z!=h*.55 else -.07,z),(w+.3 if z!=h*.55 else w,.20 if z!=h*.55 else .08,.12 if z!=h*.55 else .05),BC)
    if vo:
        for s in(-1,1):
            boite((s*(w*.77+.08),-.08,-.02),(w*.46,.07,h+.04),vo)
            for z in(.18,h-.28):boite((s*(w*.77+.08),-.13,z),(w*.44,.04,.09),BC)
WI=[g_(lambda:fenetre(1.0,1.25,F1,BP)),g_(lambda:fenetre(1.0,1.25,F0,BP)),g_(lambda:fenetre(.8,1.,F1,None)),g_(lambda:fenetre(.8,1.,F0,None))]
def porte():
    boite((0,-.05,0),(1.1,.10,2.1),BP)
    for x in(-.36,-.12,.12,.36):boite((x,-.11,.02),(.025,.02,2.05),NOI)
    for x in(-.64,.64):boite((x,-.09,0),(.17,.22,2.2),BC)
    boite((0,-.09,2.12),(1.5,.25,.18),BC);tourne([(.0,0),(.05,.03),(.0,.06)],FER,(.38,-.14,1.0),8);boite((0,-.55,-.25),(1.8,1.,.25),SB[0])
PT=g_(porte)
def cheminee(x,y,z0,z1,r=.42):
    z=z0
    while z<z1:boite((x,y,z),(2*r+random.uniform(-.05,.05),2*r+random.uniform(-.05,.05),.26),random.choice(SB),random.uniform(-.03,.03));z+=.28
    boite((x,y,z),(2*r+.3,2*r+.3,.14),SB[2])
    for q in(-.18,.18):tourne([(.13,0),(.11,.42),(.13,.46)],BB2[1],(x+q,y,z+.12),10)
CH=[]
def maison(i,w,d,h,pe=.95,ba=BA,loin=False):
    random.seed(500+i);H_=w*.5*pe+.4
    def f():
        mur_blocs(w,d,h,i,.42 if not loin else .8)
        for y,sg in((-d/2,-1),(d/2,1)):
            n=int(w/.30)
            for k in range(n):x=-w/2+(k+.5)*w/n;u=abs(x)/(w/2+.6);top=H_*(1-u)**1.35-.16;boite((x,y-sg*.05,h-.05),(w/n-.02,.12+.03*(k%2),max(.05,top)),BO if k%5 else BC)
            put(WI[2],(0,y+sg*.05,h+H_*.16),(0,0,0 if sg<0 else math.pi),.95)
        toit(w,-d/2,d/2,h,H_,ba,BO,BC,.6,.7,i,1.35,None,.33)
        cx,cy=(-1)**i*w*.22,d*.18;cheminee(cx,cy,h,h+H_+.7);CH.append((i,cx,cy,h+H_+1.9))
        for s in range(4):
            a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));o=(d if s%2==0 else w)/2+.03;l=w if s%2==0 else d
            for fl_ in range(max(1,int(h/2.7))):
                zz=1.05+fl_*2.75
                if s==(0 if i%2 else 3) and fl_==0:put(PT,nn*o+t*l*.18,(0,0,a));put(WI[0],nn*o-t*l*.24+Vector((0,0,zz)),(0,0,a));continue
                for u in(-.27,.24):put(WI[random.choice((0,1,1))],nn*o+t*l*u+Vector((0,0,zz)),(0,0,a))
    return groupe(f)
MA=[maison(0,6.2,8.4,5.6),maison(1,5.4,6.8,3.0,1.05),maison(2,5.0,6.2,3.,1.1,BB2)]
def xfo(p,rz,q):return Vector((p[0]+q[0]*math.cos(rz)-q[1]*math.sin(rz),p[1]+q[0]*math.sin(rz)+q[1]*math.cos(rz),p[2]+q[2]))
CHP=[]
def pose_m(i,x,y,z,rz,s=1.):
    put(MA[i],(x,y,z),(0,0,rz),s);j=[q for q in CH if q[0]==i][0];CHP.append(px(xfo((x,y,z),rz,Vector(j[1:])*s)));return (x,y,z)
# ---------- la cour : terre-plein, mur de soutenement, escalier
def bord(x):return 49.5+2.2*math.sin(x*.11+.6)+1.2*nz(x,0,7,3)-5.5*ss(8,20,-x)*0-.10*max(0,x-6)
def zc(x,y):return YC+.10*nz(x,y,4,1)+.05*nz(x,y,1.2,2)
V=[];nx,ny=260,110
for j in range(ny):
    for i in range(nx):x=-46+92*i/(nx-1);y=17+(bord(x)-17)*j/(ny-1);V.append((x,y,zc(x,y)))
put(mk(V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],COURS,True))
random.seed(5);x=-46
ESC=(-9.6,-6.6)
def muret():
    x=-46
    while x<46: # couronnement : gros blocs de sel uses
        l=random.uniform(.8,1.5);y=bord(x+l/2);a=math.atan2(bord(x+l)-bord(x),l)
        if not(ESC[0]<x+l/2<ESC[1]):
            boite((x+l/2,y+.1,-.8),(l-.05,.7,3.35+random.uniform(-.05,.06)),random.choice(SB),a)
            if random.random()<.5:boite((x+l/2,y+.15,2.5),(l-.12,.5,.32+random.uniform(0,.06)),random.choice(SB),a+random.uniform(-.04,.04))
        x+=l
put(g_(muret))
for k in range(8):boite(((ESC[0]+ESC[1])/2,bord(-8)+.3+k*.42,-.8),(2.6,.46,2.7-k*.27),SB[k%3],random.uniform(-.01,.01))
# dalles vers l'escalier
CHM=lis([(1.5,22,0),(-1.,29,0),(-5,36,0),(-7.8,43,0),(-8.1,48.5,0)],14)
def dalle(r):return mk([(0,0,.06)]+[(math.cos(a)*r*(1+.16*math.sin(a*3+r*9)),math.sin(a)*r*.8*(1+.16*math.cos(a*2+r*5)),q) for q,rr in((.045,1),(-.1,1)) for a in np.linspace(0,2*math.pi,10)[:-1]],[(0,1+k,1+(k+1)%9) for k in range(9)]+[(1+k,10+k,10+(k+1)%9,1+(k+1)%9) for k in range(9)],SB[int(r*100)%3])
DA=[dalle(r) for r in(.42,.55,.50,.47)]
for p in CHM:
    for _ in range(2):q=p+Vector((random.uniform(-.9,.9),random.uniform(-.25,.25),0));put(random.choice(DA),(q.x,q.y,zc(q.x,q.y)),(0,0,random.uniform(0,6)),random.uniform(.8,1.15))
# maisons voisines
pose_m(0,16.6,43.0,YC-.15,-.42);LP.append(xfo((16.6,43,YC),-.42,(-4.2,-1,2.4)))
pose_m(1,-25.5,44.5,YC-.15,.5)
# hangar a sel ouvert, a gauche : toit sur poteaux, grand tas de sel dessous et devant
def hangar():
    for x in(-3.2,0,3.2):
        for y in(-3.,3.):barre((x,y,0),(x,y,3.5),.13,BO,7);barre((x,y,2.6),(x+(.8 if x<1 else -.8),y,3.5),.07,BO,5)
    for y in(-3.,3.):barre((-3.5,y,3.5),(3.5,y,3.5),.12,BO,6)
    av=set(sc.collection.objects);toit(6.2,-3.4,3.4,0,2.0,BB2,BO,BC,.5,.5,77,1.15,None,.33)
    for o in sc.collection.objects:
        if o not in av:o.rotation_euler=(0,0,math.pi/2);o.location=(-o.location.y if 0 else 0,0,3.55)
    o=put(tas(3.0,2.3,4,SBL,70,16),(-.2,.3,0));put(tas(1.5,1.0,9,SBL,50,10),(2.6,-2.2,0))
put(g_(hangar),(-17.2,40.2,YC),(0,0,.16))
put(tas(2.5,1.9,2.2,SBL,90,18),(-12.2,35.6,YC-.05),(0,0,1));put(tas(1.35,.95,6.2,SBL,60,12),(-10.1,33.9,YC-.05))
def brouette():
    boite((0,0,.5),(.75,1.15,.06),BC)
    for s in(-1,1):boite((s*.38,0,.52),(.05,1.15,.34),BP);barre((s*.34,-1.35,.62),(s*.22,.95,.38),.035,BO,6);barre((s*.33,-.5,.5),(s*.36,-.6,0),.03,BO,5)
    boite((0,.58,.52),(.75,.05,.30),BP);tube([Vector((0,.98+math.cos(a)*.27,.28+math.sin(a)*.27)) for a in np.linspace(0,6.283,21)],[.035]*21,FER,6)
    for k in range(4):a=k*math.pi/4;barre((0,.98-math.cos(a)*.26,.28-math.sin(a)*.26),(0,.98+math.cos(a)*.26,.28+math.sin(a)*.26),.018,BO,5)
    put(tas(.46,.36,1),(0,0,.6),(0,0,0),(.8,1.2,1))
BR_=g_(brouette);put(BR_,(-8.6,32.2,zc(-8.6,32.2)),(0,0,-.9));put(BR_,(-13.6,31.6,zc(-13.6,31.6)),(0,0,.7))
def rateau(a,b_,l=.9):
    a,b_=Vector(a),Vector(b_);barre(a,b_,.028,BC,6);d=(b_-a).normalized();s=d.cross(Vector((0,1,.1))).normalized();barre(b_-s*l/2,b_+s*l/2,.045,BO,6)
for a,b_ in(((-11.6,34.,YC),(-12.4,35.9,YC+2.9)),((-13.3,33.8,YC),(-12.9,35.7,YC+2.5)),((11.7,38.9,YC),(12.4,40.1,YC+3.1)),((11.2,39.4,YC),(12.1,40.6,YC+2.8))):rateau(a,b_)
def panier(r,m=None):
    def f():
        tourne([(r*.7,0),(r,.32*r/.35),(r*1.05,.34*r/.35),(r*.95,.33*r/.35),(r*.66,.05)],BC,(0,0,0),20)
        for k in range(4):tube([Vector((math.cos(a)*(r*(.74+.08*k)),math.sin(a)*(r*(.74+.08*k)),r*(.15+.22*k))) for a in np.linspace(0,6.283,25)],[.018]*25,BO,5)
        put(tas(r*.92,r*.55,2,m or SBL),(0,0,r*.72))
    return g_(f)
PA=[panier(.42),panier(.34),panier(.38,SB[1])]
for x,y,k in((-9.0,30.6,0),(-9.9,30.2,1),(-7.7,33.9,2),(12.0,36.2,0),(12.8,35.6,1),(11.4,35.5,2),(-6.0,46.8,0),(-5.2,47.1,1)):put(PA[k],(x,y,zc(x,y)),(0,0,x))
# table du petit dejeuner
def table():
    for k in range(5):boite((0,-.42+k*.21,.74),(2.1,.195,.05),BC,random.uniform(-.006,.006))
    for s in(-.85,.85):
        for y in(-.36,.36):barre((s,y*1.15,0),(s,y,.74),.04,BO,6)
    boite((-.1,0,.79),(.95,.92,.01),ET[1]);tourne([(.08,0),(.16,.06),(.17,.14),(.10,.22),(.04,.25),(.03,.29)],BP,(-.15,.1,.80),16);barre((0,.1,.90),(.13,.1,1.),.022,BP,6)
    for a,b in((-.55,-.2),(.3,-.24),(.45,.2)):tourne([(.045,0),(.055,.10),(.045,.10),(.035,.02)],SB[0],(a,b,.80),10)
    tourne([(.02,0),(.17,.0),(.21,.06),(.17,.07),(.0,.05)],SB[1],(.62,.05,.79),18)
    for k in range(4):sph((.62+.07*math.cos(k*1.6),.05+.07*math.sin(k*1.6),.87),.055,ROC_,10)
    tourne([(.03,0),(.10,.03),(.11,.24),(.02,.32)],LA,(-.88,0,.79),8)
put(g_(table),(5.6,32.4,zc(5.6,32.4)),(0,0,-.35));LP.append(Vector((4.8,32.6,YC+1.3)))
def tabouret():
    tourne([(.0,.46),(.20,.46),(.21,.42),(.0,.41)],BP,(0,0,0),16)
    for k in range(3):a=k*2.094;barre((math.cos(a)*.13,math.sin(a)*.13,.43),(math.cos(a)*.22,math.sin(a)*.22,0),.022,BO,5)
TB=g_(tabouret)
for x,y in((4.4,31.2),(6.3,30.9),(5.2,33.8),(7.2,33.0)):put(TB,(x,y,zc(x,y)),(0,0,x*3))
put(mk([(-2.1,-1.5,0),(2.1,-1.5,0),(2.1,1.5,0),(-2.1,1.5,0)],[(0,1,2,3)],ET[2]),(5.7,32.3,YC+.14),(0,0,-.35)) if 0 else None
# velo contre le muret
def velo():
    for x in(-.52,.52):
        tube([Vector((x+math.cos(a)*.33,0,.34+math.sin(a)*.33)) for a in np.linspace(0,6.283,33)],[.02]*33,NOI,6)
        for k in range(8):a=k*math.pi/4;barre((x,0,.34),(x+math.cos(a)*.32,0,.34+math.sin(a)*.32),.004,FER,4)
    P={'a':(-.52,0,.34),'b':(-.08,0,.30),'c':(-.22,0,.80),'d':(.34,0,.84),'e':(.52,0,.34),'f':(.30,0,.98)}
    for a,b_ in('ab','bc','cd','bd','ac','ed','df'):barre(P[a],P[b_],.020,ROC_,7)
    barre(P['c'],(-.25,0,.92),.015,FER,5);sph((-.27,0,.95),(.14,.08,.04),BO,10);tube([Vector((.18,.26,1.02)),Vector((.28,.1,1.02)),Vector((.28,-.1,1.02)),Vector((.18,-.26,1.02))],[.016]*4,FER,6)
    boite((.55,0,.80),(.34,.34,.24),BC);[sph((.48+k*.07,.02*(-1)**k,1.05),(.05,.05,.13),ET[3],8) for k in range(3)]
put(g_(velo),(1.6,bord(1.6)-.75,zc(1.6,48)),(.16,0,math.atan(.18)),1.15)
# corde a linge
def corde(a,b_):
    a,b_=Vector(a),Vector(b_);P=[a.lerp(b_,t)-Vector((0,0,.35*4*t*(1-t))) for t in np.linspace(0,1,15)];tube(P,[.013]*15,BC,4);t=.06
    for k in range(7):
        w=random.uniform(.7,1.5);u=w/(b_-a).length
        if t+u>.96:break
        p=a.lerp(b_,t)-Vector((0,0,.35*4*t*(1-t)));q=a.lerp(b_,t+u)-Vector((0,0,.35*4*(t+u)*(1-t-u)));h=random.uniform(.9,1.5);toile(p,q,q-Vector((0,0,h)),p-Vector((0,0,h)),ET[(k*3+k//2)%4],0,9,k*3,.03);t+=u+.03
for x,y in((3.4,43.6),(10.6,42.0)):barre((x,y,YC-.2),(x,y,YC+2.4),.06,BO,7)
corde((3.4,43.6,YC+2.35),(10.6,42.0,YC+2.35))
# pots et fleurs, tamaris
def tamaris(i,h,pl=0):
    random.seed(40+i);TU=[couronne(1.,.9,520,.13,f_) for f_ in TAM]
    def f():
        for j in range(5+i%2):
            a=j*1.35+random.uniform(-.3,.3);d=Vector((math.cos(a)*.42,math.sin(a)*.42,1));P=[];q=Vector((math.cos(a)*.15,math.sin(a)*.15,0))
            for k in range(11):P.append(q.copy());d=(d+Vector((math.cos(a)*.07,math.sin(a)*.07,-.07))+rv()*.10).normalized();q=q+d*h*.1
            tube(P,[.12*(1-k/12)*h/5 for k in range(11)],TRO,8,.15)
            for k in range(4,11):
                for _ in range(5):
                    b=rv(.1);l=h*random.uniform(.06,.20)*(1.15-k/16);q=P[k]+Vector((b.x*l,b.y*l,abs(b.z)*l*.8));barre(P[k],q,.008*h/5,TRO,4);o=put(random.choice((TU[0],TU[0],TU[1],TU[2])),q-Vector((0,0,.08*h*.5)),(random.uniform(-.5,.5),random.uniform(-.5,.5),k),(h*random.uniform(.05,.09),h*random.uniform(.05,.09),h*random.uniform(.07,.13)))
    return g_(f)
TM=[tamaris(0,6.2),tamaris(1,5.0),tamaris(2,4.2)]
put(TM[0],(-16.2,31.0,YC-.1),(0,0,.5));put(TM[1],(11.6,46.0,YC-.1),(0,0,2));put(TM[2],(24.5,41,YC-.1),(0,0,1));put(TM[1],(-31,50,YC-.2),(0,0,4));put(TM[2],(-20.2,47.2,YC-.1),(0,0,3))
POT=[tourne([(.20,0),(.30,.38),(.34,.42),(.30,.44),(.24,.38),(.0,.37)],m,(0,-50,0),18).data for m in(BB2[1],BP,SB[1])]
AG=[couronne(1.,.9,620,.15,feuil('fl7',(.72,.14,.10),(.95,.34,.20))),couronne(1.,.9,620,.15,feuil('fl8',(.80,.55,.46),(.97,.80,.72))),couronne(1.,.9,620,.15,feuil('fl9',(.14,.20,.15),(.34,.42,.30)))]
for x,y,k in((12.4,37.6,0),(13.5,36.9,1),(14.6,36.3,2),(9.3,30.0,0),(9.9,30.9,2),(8.6,29.4,1),(-3.4,46.4,0),(-2.6,46.7,1),(-11.3,46.7,0),(-10.6,28.7,2),(-11.4,28.2,0),(-10.,27.7,1),(3.3,27.3,2),(2.6,26.9,0)):
    s=random.uniform(.85,1.25);put(POT[k],(x,y,zc(x,y)),(0,0,x),s);put(AG[(k+int(y))%3],(x,y,zc(x,y)+.36*s),(0,0,x),(.42*s,.42*s,.46*s))
for _ in range(2200): # herbes folles de la cour
    y=random.uniform(25,48);x=random.uniform(-.64,.64)*y
    if nz(x,y,5,9)>.14 and min((Vector((x,y,0))-p).length for p in CHM[::5])>1.6:put(random.choice(TO[:2]) if random.random()<.6 else SA[random.choice((0,1,1,1,2))],(x,y,zc(x,y)-.03),(0,0,random.uniform(0,6)),random.uniform(.3,.75) if random.random()<.7 else .22)
def lampe(p,h=2.5):p=Vector(p);barre(p-Vector((0,0,.5)),p+Vector((0,0,h)),.06,BO,6);barre(p+Vector((0,0,h-.1)),p+Vector((.45,0,h-.05)),.035,BO,5);q=p+Vector((.45,0,h-.55));tourne([(.03,0),(.13,.04),(.15,.32),(.02,.44)],LA,q,8);LP.append(q+Vector((0,-.25,.2)))
lampe((-5.9,bord(-5.9)-.7,YC));lampe((9.2,bord(9.2)-.6,YC))
# treteaux de fleur de sel, potager, bois flotte
def treteau():
    for s in(-1.1,0,1.1):
        for y in(-.35,.35):barre((s,y*1.3,0),(s,y*.9,.8),.035,BO,5)
    for k in range(3):
        x=-1.1+k*1.1;boite((x,0,.8),(1.02,1.0,.05),BC);[boite((x,y,.85),(1.02,.05,.10),BC) for y in(-.48,.48)];[boite((x+a,0,.85),(.05,1.0,.10),BC) for a in(-.49,.49)];put(tas(.5,.16,k+3,SBL if k%2 else SB[1],26,6),(x,0,.83),(0,0,k),(.9,.9,1))
TRT=g_(treteau)
for x,y,a in((-1.6,40.0,.10),(-1.1,42.6,.06),(2.4,39.2,.16),(2.9,41.5,.10)):put(TRT,(x,y,zc(x,y)),(0,0,a))
def carre(x,y,rz,k):
    def f():
        for a,b_,l,rr in((0,-.9,3.,0),(0,.9,3.,0),(-1.5,0,1.8,1.5708),(1.5,0,1.8,1.5708)):boite((a,b_,-.1),(l,.10,.42),BO,rr)
        put(mk([(-1.45,-.85,.22),(1.45,-.85,.22),(1.45,.85,.22),(-1.45,.85,.22)],[(0,1,2,3)],NOI))
        for i in range(7):
            for j in range(4):q=random.uniform(.15,.24);put(AG[(k+(i//3))%3] if random.random()<.6 else SA[1],(-1.25+i*.42,-.62+j*.42,.22),(0,0,i+j),(q,q,q*1.1))
    put(g_(f),(x,y,zc(x,y)),(0,0,rz))
carre(11.0,30.2,-.3,0);carre(11.9,33.2,-.3,1);carre(14.6,29.4,-.3,2)
for k in range(26):x,y=8.6+random.uniform(-.9,.9),43.9+random.uniform(-.3,.3);a=random.uniform(-.15,.15);barre((x-.9,y,zc(x,y)+.1+.13*(k%5)),(x+.9+random.uniform(-.3,.3),y+a,zc(x,y)+.1+.13*(k%5)),.07,BO if k%3 else BC,6)
# aigrette blanche sur le muret
q=Vector((-1.2,bord(-1.2)+.1,2.9));PL=base('pl',(.9,.88,.86),.8);sph(q+Vector((0,0,.48)),(.22,.11,.13),PL,14);tube([q+Vector((.17,0,.52)),q+Vector((.28,0,.66)),q+Vector((.20,0,.80)),q+Vector((.25,0,.94)),q+Vector((.33,0,.95))],[.06,.035,.03,.035,.025],PL,8);barre(q+Vector((.33,0,.95)),q+Vector((.50,0,.92)),.011,ROC_,5);[barre(q+Vector((s,0,0)),q+Vector((s,0,.42)),.011,NOB,5) for s in(-.03,.05)]
print('cour',round(time.time()-t0))
# ---------- canal : quai, barques plates, passerelles, petites ecluses
def barque(i,charge=True,l=3.6):
    random.seed(70+i)
    def f():
        V=[];n=22
        for a in range(n+1):u=a/n*2-1;w=.95*(1-abs(u)**4)**.6*.9+.10;z=.42+.55*abs(u)**4;V+=[(-w,u*l,z),(-w*.82,u*l*.94,-.15),(w*.82,u*l*.94,-.15),(w,u*l,z)]
        put(mk(V,[(a*4+j,(a+1)*4+j,(a+1)*4+j+1,a*4+j+1) for a in range(n) for j in range(3)],(BP,BB2[0],BO)[i%3],True))
        for s in(0,3):tube([Vector(v) for v in V[s::4]],[.05]*(n+1),BC,5)
        boite((0,-l*.62,.30),(1.5,.35,.05),BC);boite((0,l*.66,.30),(1.45,.35,.05),BC)
        if charge:put(tas(1.,.85,i+2),(0,.1,.1),(0,0,0),(.85,l*.50,1.))
        barre((.5,-l*.9,.5),(-.2,l*.95,.62),.03,BC,5)
    return g_(f)
BQ=[barque(0),barque(1),barque(2,False)]
def au(u,v,dz=0):p=WP(u,v);return Vector((p.x,p.y,dz))
def cap(v,u=0):a,b_=WP(u,v-1),WP(u,v+1);return -math.atan2(b_.x-a.x,b_.y-a.y)
for u,v,k,da in((-3.4,8,0,.05),(-3.5,17,2,-.06),(3.3,27,1,.04),(-3.2,58,1,0),(3.4,104,0,0),(-3.1,150,2,.05),(1.2,205,0,.02)):put(BQ[k],au(u,v),(0,0,cap(v,u)+da))
def passerelle(v,lg=CW+1.4):
    a,b_=au(-lg,v,.8),au(lg,v,.8);n=15;P=[a.lerp(b_,t)+Vector((0,0,1.5*math.sin(math.pi*t))) for t in np.linspace(0,1,n)];d=(b_-a).normalized();s=Vector((-d.y,d.x,0))
    for p,q in zip(P,P[1:]):
        for k in range(3):o=boite(tuple(p.lerp(q,(k+.5)/3)),((q-p).length/3-.03,1.5,.07),BC if (k+int(v))%4 else BO,math.atan2(d.y,d.x));
    for sg in(-.72,.72):
        for k,p in enumerate(P):
            if k%2==0:barre(p+s*sg-Vector((0,0,.15)),p+s*sg+Vector((0,0,1.0)),.045,BO,5)
        tube([p+s*sg+Vector((0,0,1.0)) for p in P],[.045]*n,BO,6);tube([p+s*sg-Vector((0,0,.12)) for p in P],[.09]*n,BO,6)
for v in(36,88,176,290):passerelle(v)
for v in(4,32,62,100,138,180,225,270,320):
    for sg in((-1,1) if v>40 else (1,)):p=au(sg*(CW+1.1),v,.7);lampe(tuple(p),2.6 if v<150 else 3.2)
def ecluse():
    for s in(-.6,.6):barre((s,0,-.3),(s,0,1.5),.08,BO,6)
    barre((-.75,0,1.45),(.75,0,1.45),.07,BO,6);boite((0,0,-.1),(1.05,.07,.95),BC);barre((0,0,.8),(0,0,1.8),.04,BO,5);barre((-.25,0,1.8),(.25,0,1.8),.04,BO,5)
EC=g_(ecluse);random.seed(77)
for u0,v0,u1,v1,la,h in EDG:
    if v0>3 and v0<200 and random.random()<.30 and abs(u0)<70:t=random.uniform(.25,.75);p=au(u0+(u1-u0)*t,v0+(v1-v0)*t);put(EC,p,(0,0,-AN+(math.pi/2 if abs(u1-u0)<.1 else 0)))
# cabanes sur pilotis
def cab(i,ba):
    random.seed(90+i)
    def f():
        for x in(-1.9,0,1.9):
            for y in(-1.7,1.7):barre((x+random.uniform(-.1,.1),y,-.5),(x,y,2.1),.11,BO,6)
        barre((-1.9,-1.7,.3),(1.9,-1.7,1.9),.06,BO,5);boite((0,-.5,2.05),(5.2,5.4,.16),BC)
        for s in range(4):
            a=s*math.pi/2;L_=3.8 if s%2==0 else 3.4;o=(3.4 if s%2==0 else 3.8)/2;n=12
            for k in range(n):u=-L_/2+(k+.5)*L_/n;p=Vector((math.sin(a),-math.cos(a),0))*o+Vector((math.cos(a),math.sin(a),0))*u;boite((p.x,p.y,2.2),(L_/n-.015,.09+.02*(k%2),2.3),(BO,BP,BB2[2])[i%3],a)
        boite((0,0,2.2),(3.7,3.3,2.3),NOI)
        for y in(-1.7,1.7):put(mk([(-1.95,y,4.45),(1.95,y,4.45),(0,y,5.9)],[(0,1,2)],BO))
        toit(3.8,-1.7,1.7,4.4,1.6,ba,BO,BC,.45,.45,i,1.2,None,.33)
        put(WI[2],(-.9,-1.76,3.0),(0,0,0),.85);put(WI[2],(-1.97,.2,3.),(0,0,-math.pi/2),.85);boite((.85,-1.78,2.2),(.85,.08,1.8),BP);boite((1.0,1.1,5.),(.34,.34,1.5),FER)
        for x in(-2.5,-1.3,0,1.3,2.5):barre((x,-3.1,2.1),(x,-3.1,3.1),.04,BO,5)
        barre((-2.5,-3.1,3.1),(2.5,-3.1,3.1),.045,BO,5)
        for s in(1.9,2.4):barre((s,-3.1,2.2),(s,-4.6,-.2),.05,BO,5)
        for k in range(6):barre((1.9,-3.3-k*.24,1.85-k*.38),(2.4,-3.3-k*.24,1.85-k*.38),.035,BC,5)
        tourne([(.03,0),(.13,.04),(.15,.32),(.02,.44)],LA,(-2.3,-3.1,2.65),8)
    return g_(f)
CB=[cab(0,BB2),cab(1,BA),cab(2,BB2)]
for u,v,k,rz in((-24,46,0,.25),(20,84,1,-.35),(-50,112,2,.5),(-22,150,1,.1),(46,140,0,-.5),(74,92,2,-.6),(-92,175,0,.4),(30,232,2,-.2),(-60,245,1,.3),(-11.5,215,0,0)):
    p=au(u,v);put(CB[k],p,(0,0,rz),1.+v*.0006);LP.append(p+Vector((-1.5,-4.2,2.6)));CHP.append(px(xfo(p,rz,(1.,1.1,6.7))))
print('canal',round(time.time()-t0))
# ---------- flamants poses (les animes viennent en sprites)
exec(open('flamant.src').read())
FA=[g_(lambda q=q:flamant(*q)) for q in((0.,0),(.15,1),(1.,0),(.85,0),(.5,0),(0.05,0))]
random.seed(61);NF=0
for sg,a,b_,va,vb,k in CEL:
    p=WP(sg*(a+b_)/2,(va+vb)/2)
    if k in(3,6) or p.y<50 or p.y>300 or abs(p.x)>p.y*.66 or random.random()>(.75 if p.y<120 else .33):continue
    cu,cv=random.uniform(a+2,b_-2),random.uniform(va+2,vb-2);di=random.choice((0,math.pi))
    for _ in range(random.randint(4,15)):
        u=min(b_-1.3,max(a+1.3,random.gauss(cu,3.2)));v=min(vb-1.3,max(va+1.3,random.gauss(cv,2.2)));q=au(sg*u,v,-.05);put(random.choice(FA),q,(0,0,di+random.gauss(0,.6)),random.uniform(1.0,1.25));NF+=1
# ---------- la ville dans le cristal
random.seed(1818);CX,CY=84.,430.;CUB=[]
def cube(x,y,z,a,b_,h,rot,m):
    V=[Vector((sx*a/2,sy*b_/2,sz*h/2)) for sz in(-1,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];bi=min(a,b_,h)*.03;me=mk([tuple(v) for v in V],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m);o=put(me,(x,y,z),rot);md=o.modifiers.new('b','BEVEL');md.width=bi;md.segments=2;CUB.append((Vector((x,y,z)),(a,b_,h),Euler(rot).to_matrix(),m));return o
def amas(cx,cy,n,R_,H_,sm=1.,fam=((.06,.05,.35),(-.16,.10,1.05),(.05,-.20,.72)),tr=True):
    for i in range(n):
        t=(i+.5)/n;r=R_*(1-t)**.75*random.uniform(.2,1.05);a=random.uniform(0,6.283);h=H_*(.20+.80*t)*random.uniform(.75,1.0);wd=(random.uniform(13,26)*(1-t*.45))*sm;rt=random.choice(fam);rt=tuple(q+random.uniform(-.03,.03) for q in rt);m=random.choice(CRI)
        x,y=cx+r*math.cos(a)*1.25,cy+r*math.sin(a);hh=h+14*sm
        cube(x,y,h-hh/2,wd,wd*random.uniform(.75,1.2),hh,rt,m);M=Euler(rt).to_matrix()
        for _ in range(7): # marches de croissance, memes axes
            d=M@Vector((random.choice((-1,1))*wd*random.uniform(.36,.5),random.choice((-1,.6,-1))*wd*random.uniform(.38,.55),random.uniform(-.5,.35)*hh));w2=wd*random.uniform(.16,.60);cube(x+d.x,y+d.y,h-hh/2+d.z,w2,w2*random.uniform(.8,1.2),w2*random.uniform(.8,1.9),rt,m)
amas(CX,CY,30,42,84);amas(CX-62,CY+25,11,20,44,.75);amas(CX+76,CY+20,13,26,52,.85)
amas(-255,640,16,40,66,1.1);amas(-330,760,12,30,100,1.2);amas(330,720,16,46,78,1.2);amas(-95,900,12,34,62,1.2);amas(520,900,14,50,120,1.5)
for _ in range(60): # petits cristaux qui sortent de l'eau au pied
    a=random.uniform(0,6.283);r=random.uniform(50,105);w_=random.uniform(2,7);cube(CX+r*math.cos(a)*1.2,CY+r*math.sin(a)*.8,w_*.2,w_,w_*.9,w_*random.uniform(.9,1.6),(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,3)),random.choice(CRI))
from mathutils.bvhtree import BVHTree
BV=[];BFa=[]
for p,(a,b_,h),M,_ in CUB:
    k=len(BV);BV+=[p+M@Vector((sx*a/2,sy*b_/2,sz*h/2)) for sz in(-1,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];BFa+=[tuple(k+i for i in f) for f in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
BT=BVHTree.FromPolygons(BV,BFa)
def tir(p,d):l,nn,i,_=BT.ray_cast(Vector(p),Vector(d));return (l,nn) if l is not None else (None,None)
# fenetres taillees dans les faces tournees vers nous : rangees regulieres par etage, arcs
FC=[g_(lambda:baie(1.5,2.6,F1,SB[0],.22,.16)),g_(lambda:baie(1.5,2.6,F0,SB[0],.22,.16)),g_(lambda:baie(2.0,1.9,F1,SB[1],.22,.16))]
NW=0;AR=[couronne(2.,2.6,420,.55,f_) for f_ in(TAM[0],TAM[1],TAM[2],SAM[1])];DX=(1598*1/CY)
for z in np.arange(5,82,4.3):
    x=CX-98
    while x<CX+118:
        x+=random.uniform(2.3,3.4)
        if nz(x,z*1.6,19,33)+random.uniform(-.1,.1)<.10:continue
        o=Vector((0,0,CAMZ));d=(Vector((x,CY-40,z))-o).normalized();l,nn=tir(o+d*250,d)
        if l is None or l.y>CY+70 or nn.y>-.55 or abs(nn.z)>.3 or l.z<3:continue
        put(FC[0 if (r:=random.random())<.50 else 1 if r<.86 else 2],l+nn*.05,(0,0,math.atan2(nn.x,-nn.y)),random.uniform(.85,1.1));NW+=1
MV=[]
def petite(i,w,d,h,ba):
    random.seed(i)
    def f():
        boite((0,0,-2),(w,d,h+2),SB[i%3]);H_=w*.62;
        for s in(-1,1):put(mk([(0,-d/2-.4,h+H_),(s*(w/2+.5),-d/2-.4,h-.3),(s*(w/2+.5),d/2+.4,h-.3),(0,d/2+.4,h+H_)],[(0,1,2,3)],ba));put(mk([(-w/2,s*d/2,h),(w/2,s*d/2,h),(0,s*d/2,h+H_)],[(0,1,2)],SB[i%3]))
        for a in range(4):
            an=a*math.pi/2;L_=w if a%2==0 else d;o=(d if a%2==0 else w)/2
            for u in(-.25,.25):
                for zz in np.arange(.9,h-1.2,2.5):p=Vector((math.sin(an),-math.cos(an),0))*(o+.03)+Vector((math.cos(an),math.sin(an),0))*u*L_;boite((p.x,p.y,zz),(.8,.1,1.2),F1 if random.random()<.5 else F0,an)
        boite((w*.2,d*.2,h),(.8,.8,H_+1.2),SB[2])
    return g_(f)
PE=[petite(0,5,6,5.5,BA[1]),petite(1,4.4,5,8,BA[0]),petite(2,5.5,5,4,BB2[1]),petite(3,4,4.5,11,BA[1])]
NM=0;PP=[]
for _ in range(1500):
    x,y=CX+random.uniform(-100,110),CY+random.uniform(-55,45);l,nn=tir((x,y,250),(0,0,-1))
    if l is None or l.z<3 or nn.z<.93 or any((l-q).length<7.2 for q in PP) or NM>=62:continue
    if random.random()<.62:put(random.choice(PE),l,(0,0,random.choice((.35,1.05,.72))+random.choice((0,1.5708))),random.uniform(.8,1.15));NM+=1
    else:put(random.choice(AR),l-Vector((0,0,.3)),(0,0,random.uniform(0,6)),random.uniform(.7,1.3))
    PP.append(l)
# campanile au sommet
best=max((q for q in PP if abs(q.x-CX)<40),key=lambda q:q.z);put(tourne([(2.6,-3),(2.4,12),(3.2,12.6),(3.2,13.4),(2.2,13.6)],SB[0],(0,-80,0),8,sm=False).data,best);put(tourne([(2.2,13.6),(2.2,17.5),(3.,17.8),(.1,25)],BA[1],(0,-80,0),8,sm=False).data,best)
for k in range(8):a=k*math.pi/4+.39;boite(best+Vector((math.cos(a)*2.1,math.sin(a)*2.1,13.9)),(1.1,.3,3.2),LA,a+math.pi/2)
LP.append(best+Vector((0,-6,14)))

# passerelles suspendues entre les cristaux, lanternes
def pont(a,b_):
    a,b_=Vector(a),Vector(b_);P=[a.lerp(b_,t)-Vector((0,0,3.*4*t*(1-t))) for t in np.linspace(0,1,16)];tube(P,[.45]*16,BO,5);tube([p+Vector((0,0,1.6)) for p in P],[.12]*16,BO,4)
    for p in P[1::2]:barre(p,p+Vector((0,0,1.6)),.1,BO,4);tourne([(.05,0),(.28,.1),(.30,.6),(.05,.8)],LA,p+Vector((0,0,1.7)),6)
S_=sorted([q for q in PP if q.y<CY+5],key=lambda q:q.x);nb=0
for i in range(0,len(S_)):
    for j in range(i+1,len(S_)):
        a,b_=S_[i],S_[j];l=(a-b_).length
        if nb<7 and 22<l<42 and abs(a.z-b_.z)<7 and a.z>12 and tir(a+Vector((0,0,2)),(b_-a).normalized())[0] is not None and (tir(a+Vector((0,0,1)),(b_-a).normalized())[0]-a).length>l*.7 and random.random()<.3:pont(a,b_);nb+=1
print('ville : fenetres',NW,'maisons',NM,'ponts',nb,'flamants',NF,round(time.time()-t0))
# ---------- tas et plantes des digues
random.seed(99)
for sg,a,b_,va,vb in SELC:
    st=3.2+.010*va
    for i in range(1,int((b_-a)/st)):
        for j in range(1,int((vb-va)/st)):
            if random.random()<.86 and (i+j)%1==0:p=WP(sg*(a+i*st+random.uniform(-.3,.3)),va+j*st+random.uniform(-.3,.3));pose_tas(p.x,p.y,.10,random.uniform(.75,1.15)*(1+va*.0015))
for u0,v0,u1,v1,la,h in EDG: # tas ranges sur les digues larges
    if la>1. and random.random()<.26 and v0>8:
        l=math.hypot(u1-u0,v1-v0);n=int(l/3.6)
        for i in range(1,n):
            if random.random()<.8:p=WP(u0+(u1-u0)*i/n,v0+(v1-v0)*i/n);pose_tas(p.x,p.y,h*.75,random.uniform(.8,1.2)*(1+p.y*.001))
for u0,v0,u1,v1,la,h in EDG:
    l=math.hypot(u1-u0,v1-v0);p0=WP((u0+u1)/2,(v0+v1)/2);n=int(l*(3.0 if p0.y<130 else 1.2 if p0.y<260 else .4))
    for _ in range(n):
        t=random.random();u,v=u0+(u1-u0)*t,v0+(v1-v0)*t;du,dv=(u1-u0)/l,(v1-v0)/l;k=random.choice((-1,1))*random.uniform(.35,1.)*la
        q=WP(u-dv*k,v+du*k);g=nz(q.x,q.y,13,20)+random.uniform(-.25,.25)+(.75 if la==1.15 and q.y<110 else 0)
        if g<-.02 or q.y<46:continue
        s=random.uniform(.22,.55)*(1+.0022*q.y);z=h*(1-abs(k/la)**2*.9)-.05
        if random.random()<.72:put(SA[0 if g>.25 else 2 if random.random()<.5 else 1],(q.x,q.y,z),(0,0,random.uniform(0,6)),(s*1.2,s*1.2,s*.9))
        else:put(random.choice(TO),(q.x,q.y,z),(0,0,random.uniform(0,6)),random.uniform(.7,1.3))
# ---------- lointains : tables violettes
MT=roc_mat('mont',(.16,.11,.15),(.34,.24,.27),.008,(.45,.30,.30),.5,.3,1,10)
def hm(x,y):h=nz(x,y,620,3)+.35*nz(x,y,210,5);return -6+ss(.05,.22,h)*(120+50*nz(x,y,500,9))*ss(1250,1700,y)+ss(.24,.34,h)*75*ss(1400,1900,y)+8*crete(x/90,y/90,3,1)
grille(hm,MT,-2800,2800,1200,3600,460,160)
LP.sort(key=lambda q:q.y)
for q in LP:point(q,(45 if q.y<60 else 90) if q.y<200 else 260 if q.y<340 else 900,(1,.50,.18),.2)
FPT=[]
for sg,a,b_,va,vb,k in CEL:
    q=au(sg*(a*.45+b_*.55),va+(vb-va)*.42)
    if k not in(3,6) and 55<q.y<125 and abs(q.x)<q.y*.56 and not(px(q)[0]>1400 and q.y<75):FPT.append(q)
FPT=sorted(FPT,key=lambda q:abs(q.y-75))[:11]
# points pour les sprites de flamants : sur l'eau libre
json.dump({'chem':CHP,'canal':[px(au(0,v)) for v in(0,20,40,80,160,300)],'f':[px(q) for q in FPT],'ville':px((CX,CY-40,0)),'som':px(best+Vector((0,0,20)))},open('/home/claude/m5/s18/pts.json','w'))
soleil((.86,-.16,-.30),5.5,(1,.62,.42),.02)
print('objets',len(sc.collection.objects),'scene',round(time.time()-t0),flush=True)
rendre('s18',W0)
if 'masque' in MASK:masque('s18','masque',{'fl':(1,0,0),'et':(0,1,0),'eau':(0,0,1)})
