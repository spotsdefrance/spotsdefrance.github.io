import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
# Bibliotheque infinie : une nef ronde de rayonnages, un puits de lumiere, une grande sphere armillaire
cam.shift_y=.015;cam.angle=math.radians(74);co.location=(0,0,17);bg.inputs[0].default_value=(.55,.34,.20,1);bg.inputs[1].default_value=.10;c.max_bounces=6
BO=bruite('bois',(.050,.020,.009),(.17,.075,.032),.9,.42,.35,.04,(3,3,.35));BC=bruite('boisc',(.10,.045,.018),(.26,.125,.055),1.1,.4,.3,.04,(.4,3,3));PI=bruite('pierre',(.20,.145,.095),(.36,.27,.185),.35,.8,.5,.10)
OR=bruite('or',(.62,.36,.10),(.86,.56,.20),2,.38,.2,.02);OR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.55
DA=base('dalle',rough=.16);nt=DA.node_tree;L=nt.links;g=N(DA,'ShaderNodeNewGeometry');ch=N(DA,'ShaderNodeTexChecker',Scale=.25);ch.inputs[1].default_value=(.30,.20,.12,1);ch.inputs[2].default_value=(.055,.030,.022,1);L.new(g.outputs['Position'],ch.inputs[0]);no=N(DA,'ShaderNodeTexNoise',Scale=.5,Detail=8);L.new(g.outputs['Position'],no.inputs['Vector']);mm=N(DA,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.6;L.new(ch.outputs[0],mm.inputs[6]);L.new(no.outputs[1],mm.inputs[7]);L.new(mm.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color'])
TA=bruite('tapis',(.10,.010,.012),(.20,.022,.022),3,.95,.5,.02)
TJ=base('tj',(.42,.24,.08),.9);LA=base('la',(1,.7,.35),.5,(1,.50,.15),7);VE=base('ve',(.02,.03,.05),.3,(.2,.4,1),1.)
nt=VE.node_tree;tc=N(VE,'ShaderNodeTexCoord');vo=N(VE,'ShaderNodeTexVoronoi',Scale=.5);nt.links.new(tc.outputs['Object'],vo.inputs['Vector']);sp_=N(VE,'ShaderNodeSeparateXYZ');nt.links.new(vo.outputs['Color'],sp_.inputs[0]);cr=N(VE,'ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';e=cr.color_ramp.elements;e[0].color=(.015,.05,.42,1);e[1].position=.26;e[1].color=(.02,.14,.80,1)
for p_,c_ in((.50,(.05,.50,.72,1)),(.62,(.20,.06,.62,1)),(.74,(.85,.33,.05,1)),(.88,(1,.62,.22,1)),(.97,(.8,.05,.08,1))):q_=e.new(p_);q_.color=c_
sx=N(VE,'ShaderNodeSeparateXYZ');nt.links.new(vo.outputs['Position'],sx.inputs[0]);cz=N(VE,'ShaderNodeCombineXYZ');nt.links.new(sx.outputs[0],cz.inputs[0]);nt.links.new(sx.outputs[2],cz.inputs[2]);ds=N(VE,'ShaderNodeVectorMath');ds.operation='DISTANCE';nt.links.new(cz.outputs[0],ds.inputs[0]);ds.inputs[1].default_value=(0,0,41.);an_=N(VE,'ShaderNodeMath');an_.operation='SINE';sc1=N(VE,'ShaderNodeMath');sc1.operation='MULTIPLY';sc1.inputs[1].default_value=.62;nt.links.new(ds.outputs['Value'],sc1.inputs[0]);nt.links.new(sc1.outputs[0],an_.inputs[0]);ma=N(VE,'ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.30;nt.links.new(an_.outputs[0],ma.inputs[0]);m0=N(VE,'ShaderNodeMath');m0.operation='MULTIPLY_ADD';m0.inputs[1].default_value=.50;m0.inputs[2].default_value=.25;nt.links.new(sp_.outputs[0],m0.inputs[0]);nt.links.new(m0.outputs[0],ma.inputs[2]);nt.links.new(ma.outputs[0],cr.inputs[0]);v2=N(VE,'ShaderNodeTexVoronoi',Scale=.5);v2.feature='DISTANCE_TO_EDGE';nt.links.new(tc.outputs['Object'],v2.inputs['Vector']);gt=N(VE,'ShaderNodeMapRange');gt.inputs['From Min'].default_value=.02;gt.inputs['From Max'].default_value=.045;gt.inputs['To Max'].default_value=1.05;nt.links.new(v2.outputs['Distance'],gt.inputs[0]);nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Color']);nt.links.new(gt.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Strength'])
CH_=base('couloir',(.3,.2,.1),.8,(1,.42,.12),.13)
# livres : une planche de 3 m x 1, couleurs par sommet
LI=base('liv',rough=.6);at=N(LI,'ShaderNodeVertexColor');at.layer_name='c';oi=N(LI,'ShaderNodeObjectInfo');hv=N(LI,'ShaderNodeHueSaturation');mr=N(LI,'ShaderNodeMapRange');mr.inputs['To Min'].default_value=.485;mr.inputs['To Max'].default_value=.53;LI.node_tree.links.new(oi.outputs['Random'],mr.inputs[0]);LI.node_tree.links.new(mr.outputs[0],hv.inputs[0]);LI.node_tree.links.new(at.outputs[0],hv.inputs[4]);LI.node_tree.links.new(hv.outputs[0],LI.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
PAL=[(.30,.035,.025),(.05,.10,.055),(.045,.065,.15),(.36,.20,.07),(.16,.07,.03),(.50,.38,.22),(.09,.035,.05),(.24,.10,.03),(.03,.10,.12),(.42,.10,.03)]
def planche(sd,w=2.7,h=1.05): # une rangee de livres, tranche vers -y
    random.seed(sd);V=[];F=[];C=[];x=-w/2
    while x<w/2-.1:
        b=random.uniform(.07,.20);hh=h*random.uniform(.62,.93);d=random.uniform(.34,.48);col=random.choice(PAL);k=random.uniform(.7,1.3);l=random.uniform(-.0,.16)*h if random.random()<.10 else 0
        if random.random()<.06:x+=random.uniform(.1,.35);continue
        for z0,z1,cc in((0,.16,col),(.16,.21,(.75,.50,.16)),(.21,.78,col),(.78,.83,(.75,.50,.16)),(.83,1,col)):
            q=len(V);V+=[(x+l*z0,-d,hh*z0),(x+b*.94+l*z0,-d,hh*z0),(x+b*.94+l*z1,-d,hh*z1),(x+l*z1,-d,hh*z1)];F.append((q,q+1,q+2,q+3));C+=[(*[v*k for v in cc],1)]*4
        q=len(V);V+=[(x+l,-d,hh),(x+b*.94+l,-d,hh),(x+b*.94+l,.0,hh),(x+l,.0,hh),(x,-d,0),(x,0,0),(x+b*.94,-d,0),(x+b*.94,0,0)];F+=[(q,q+1,q+2,q+3),(q+4,q,q+3,q+5),(q+1,q+6,q+7,q+2)];C+=[(.55,.46,.33,1)]*4+[(*[v*k for v in col],1)]*4;x+=b+l*.5
    me=mk(V,F,LI);a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',[v for c_ in C for v in c_]);return me
PL=[planche(i) for i in range(14)]
CX,CY=0,70;RA=75 # rotonde
NT=36;HE_=13.;NI=8 # travees, hauteur d'etage, etages
def travee(ouv): # une travee de largeur utile ~ 13 a y=0, face vers -y (centre)
    W_=2*math.pi*RA/NT;h=HE_
    # piliers et arc
    for s in(-1,1):
        boite((s*(W_/2-.55),-.3,0),(1.5,1.9,h-1.0),BO);boite((s*(W_/2-.55),-.5,0),(2.0,2.5,.9),BC);boite((s*(W_/2-.55),-.5,h-3.4),(2.0,2.4,.55),BC)
        tourne([(.42,.9),(.42,1.2),(.32,1.4),(.29,h-4.4),(.36,h-4.2),(.50,h-3.6),(.55,h-3.4)],OR if False else BC,(s*(W_/2-.55),-1.5,0),14)
    boite((0,-.7,h-1.05),(W_+.3,3.2,1.05),BC);boite((0,-.9,h-.12),(W_+.3,3.6,.22),OR)
    r=(W_-3.1)/2;V=[];n=24;zc=h-1.05-r*.62 # tympan
    for i in range(n+1):
        a=math.pi*i/n;x=-r*math.cos(a);z=zc+r*.55*math.sin(a);V+=[(x,-1.0,z),(x,-1.0,h-1.0),(x,.6,z)]
    F=[];[F.extend([(i*3,(i+1)*3,(i+1)*3+1,i*3+1),(i*3,i*3+2,(i+1)*3+2,(i+1)*3)]) for i in range(n)];put(mk(V,F,BO))
    tube([Vector((-r*math.cos(math.pi*i/n),-1.05,zc+r*.55*math.sin(math.pi*i/n))) for i in range(n+1)],[.13]*(n+1),OR,6)
    if not ouv:
        boite((0,1.4,0),(W_,.3,h),BO)
        for k in range(8):boite((0,.75,.55+k*1.28),(W_-2.6,1.1,.10),BC)
        for x in(-3.05,0,3.05) :
            if abs(x)<W_/2:boite((x+1.5 if x<3 else x-1.5,.75,.5),(.14,1.12,9.6),BC) if x<3 else None
    # balcon et balustrade
    boite((0,-2.6,-.35),(W_+1.2,4.2,.45),BC);boite((0,-4.65,-.42),(W_+1.2,.28,.62),OR);n=15
    for i in range(n):tourne([(.10,0),(.17,.35),(.08,.75),(.13,1.2),(.09,1.35)],BC,(-W_/2+(i+.5)*W_/n,-4.4,.1),7)
    boite((0,-4.4,1.4),(W_+1.2,.42,.18),BC)
def lampe():
    tourne([(.03,1.5),(.03,.75),(.42,.62),(.46,.55)],OR,n=12);tourne([(.02,-.42),(.30,-.30),(.38,.05),(.34,.45),(.05,.58)],LA,n=14);tourne([(.40,-.02),(.43,.02),(.40,.06)],OR,n=14)
TR=groupe(lambda:travee(0));TO=groupe(lambda:travee(1));LP=groupe(lampe)
random.seed(5);lamps=[]
FEN=NT//4 # travee du fond (a=90 deg)
for et in range(-1,NI):
    for k in range(NT):
        a=2*math.pi*k/NT;p=Vector((CX+math.cos(a)*RA,CY+math.sin(a)*RA,et*HE_))
        if p.y<4:continue
        rz=a-math.pi/2;op=(k in(FEN-1,FEN,FEN+1) and et>=1 and et<=5)
        if op:continue
        ouv=(et<=0 and k==FEN) ;put(TO if ouv else TR,p,(0,0,rz))
        if not ouv:
            for q in range(8):
                for x in(-3.02,0,3.02):
                    if random.random()<.97:put(random.choice(PL),p+Matrix.Rotation(rz,3,'Z')@Vector((x,.98,.65+q*1.28)),(0,0,rz),(1.02,1.35,1.02))
        for s in(-1,):
            q=p+Matrix.Rotation(rz,3,'Z')@Vector((6.0,-2.6,8.6));put(LP,q,(0,0,0),1.25);lamps.append(q)
# grande verriere au fond, cinq etages
gx,gy=CX,CY+RA-1.0;W_=2.75*2*math.pi*RA/NT;zb,zt=HE_*1,HE_*6
def vitrail():
    r=W_/2-.6;H_=zt-zb-1.5
    prof=[(-r,0)]+[(-r,H_-r*1.3)]+[(-r*math.cos(math.pi*i/20),H_-r*1.3+r*1.25*math.sin(math.pi*i/20)) for i in range(1,20)]+[(r,H_-r*1.3),(r,0)]
    put(mk([(x,.3,z) for x,z in prof],[tuple(range(len(prof)))],VE));tube([Vector((x,0,z)) for x,z in prof],[.42]*len(prof),OR,8)
    for x in(-r*.667,-r/3,0,r/3,r*.667):boite((x,0,0),(.28,.4,H_-(1.6 if x else .2)),BO)
    for i in range(1,13):boite((0,0,i*H_/14),(2*r,.35,.16),BO)
    n=40;c_=(0,H_-r*1.3);tube([Vector((math.cos(2*math.pi*i/n)*r*.55,-.1,c_[1]+math.sin(2*math.pi*i/n)*r*.55)) for i in range(n+1)],[.16]*(n+1),OR,6)
    for s in(-1,1):boite((s*(r+1.0),-.4,-.5),(2.0,2.6,H_+4),BC)
    q=[(x,.6,z) for x,z in prof[1:-1]];V=[];F=[]
    for x,_y,z in q:V+=[(x,.6,z),(x,.6,H_+5)]
    put(mk(V,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(len(q)-1)],BO));boite((0,-.8,-.9),(2*r+4,3.4,.9),BC);boite((0,-1.2,-.05),(2*r+4,3.6,.2),OR)
put(groupe(vitrail),(gx,gy,zb),(0,0,0));Z0=-HE_
tourne([(RA+3,zt+1),(RA+3,zt-.5)],BO,(CX,CY,0),8) if False else None
# sol, tapis, puits
f=put(mk([(-90,-40,-HE_*1+0),(90,-40,-HE_*1),(90,140,-HE_*1),(-90,140,-HE_*1)],[(0,1,2,3)],DA))
Z0=-HE_
# sphere armillaire
AR_=Vector((-23,88,27))
def anneau(R_,e,l,rot):
    n=128;V=[]
    for k in range(n):
        a=2*math.pi*k/n
        for r,z in((R_-e,-l),(R_+e,-l),(R_+e,l),(R_-e,l)):V.append((r*math.cos(a),r*math.sin(a),z))
    F=[(k*4+j,((k+1)%n)*4+j,((k+1)%n)*4+(j+1)%4,k*4+(j+1)%4) for k in range(n) for j in range(4)];put(mk(V,F,OR),AR_,rot)
for R_,e,l,rot in((17,.22,.75,(1.25,.25,.3)),(15.6,.18,.45,(.35,.9,0)),(14.3,.18,.45,(-.7,.35,.8)),(12.2,.16,.35,(.05,.10,0)),(9.2,.14,.30,(.25,-.35,0)),(6.4,.12,.25,(-.2,.3,0))):anneau(R_,e,l,rot)
SO=base('so',(1,.7,.3),.5,(1,.62,.24),5.);BL=bruite('pl1',(.05,.16,.30),(.20,.42,.55),.9,.35,.2,.05);RO=bruite('pl2',(.35,.12,.05),(.60,.30,.15),1.2,.5,.3,.05);VT=bruite('pl3',(.10,.25,.14),(.45,.42,.25),1.2,.5,.3,.05)
def bille(p,r,m):
    prof=[(r*math.sin(math.pi*i/24)+.001,-r*math.cos(math.pi*i/24)) for i in range(25)];tourne(prof,m,p,40)
bille(AR_,2.3,SO);barre(AR_+Vector((0,0,2)),(AR_.x,AR_.y,HE_*NI+6),.16,OR,8);barre(AR_+Vector((0,0,17)),AR_+Vector((0,0,-16.5)),.13,OR,8)
# escalier en colimacon devant, a droite, et passerelle
def colim(x,y,z0,z1,r,sens=1,m=BO):
    n=int((z1-z0)/.42);tourne([(.55,z0),(.55,z1+2.5),(.8,z1+2.7),(.02,z1+3.6)],BC,(x,y,0),16);P=[]
    for i in range(n):
        a=sens*i*.215+.6;z=z0+i*.42;da=.13;V=[]
        for q in(-da,da):
            for rr in(.4,r):V+=[(rr*math.cos(a+q),rr*math.sin(a+q),0),(rr*math.cos(a+q),rr*math.sin(a+q),.16)]
        put(mk(V,[(0,2,3,1),(4,5,7,6),(1,3,7,5),(0,4,6,2),(2,6,7,3)],BC),(x,y,z));p=Vector((x+r*math.cos(a),y+r*math.sin(a),z));barre(p,p+Vector((0,0,1.5)),.045,OR,5);P.append(p+Vector((0,0,1.5)))
    tube(P,[.10]*len(P),BC,8);tube([p-Vector((0,0,1.45)) for p in P],[.16]*len(P),BO,6)
colim(20.5,39,Z0,HE_*6,4.4,1);colim(-52,104,Z0,HE_*5,4.2,-1);colim(48,112,Z0,HE_*4,4.2,1)
def passerelle(a0,a1,z):
    p=Vector((CX+math.cos(a0)*(RA-3.4),CY+math.sin(a0)*(RA-3.4),z));q=Vector((CX+math.cos(a1)*(RA-3.4),CY+math.sin(a1)*(RA-3.4),z));d=(q-p);l=d.length;d.normalize();t=Vector((-d.y,d.x,0));n=60;V=[]
    for i in range(n+1):
        u=i/n;b_=p+d*l*u+Vector((0,0,2.4*math.sin(math.pi*u)));e=.5+1.3*(2*u-1)**4
        for s,zz in((-1.7,0),(1.7,0),(1.7,-e),(-1.7,-e)):V.append(tuple(b_+t*s+Vector((0,0,zz))))
        if i%1==0:
            for s in(-1.55,1.55):put(BA,b_+t*s,(0,0,0))
    put(mk(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)],PI))
    for s in(-1.55,1.55):tube([p+d*l*i/n+t*s+Vector((0,0,2.4*math.sin(math.pi*i/n)+1.42)) for i in range(n+1)],[.15]*(n+1),BC,8)
BA=groupe(lambda:tourne([(.10,0),(.17,.35),(.08,.75),(.13,1.2),(.09,1.35)],PI,n=8))
passerelle(math.radians(20),math.radians(118),HE_*1);passerelle(math.radians(62),math.radians(172),HE_*3.0)
# tables de lecture en bas, piles de livres
random.seed(9);LV=[base('lv%d'%i,c_,.6) for i,c_ in enumerate(PAL)]
for x,y in[(-34,72),(-12,70),(10,76),(-30,86),(-8,84),(14,90),(34,84),(-24,100),(-2,98),(22,104),(-40,112),(-14,113),(8,114),(38,104)]:
    boite((x,y,Z0+2.3),(7,2.6,.25),BC,.1)
    for s in(-3,3):boite((x+s,y,Z0),(.5,2,2.3),BO,.1)
    for k in range(5):
        a_=x+random.uniform(-3,3);b_=y+random.uniform(-.8,.8);z_=Z0+2.55
        for q_ in range(random.randint(1,6)):h_=random.uniform(.12,.24);boite((a_+random.uniform(-.08,.08),b_,z_),(1.05,.75,h_),random.choice(LV),random.uniform(-.3,.3));z_+=h_
    for k in(-2.1,0,2.1):
        for sy in(-1,1):boite((x+k,y+sy*2.2,Z0+1.25),(1.1,1.1,.14),BO,.1);boite((x+k,y+sy*2.7,Z0),(1.1,.14,3.0),BO,.1);boite((x+k,y+sy*1.8,Z0),(1.0,.12,1.3),BO,.1)
    p=Vector((x,y,Z0+3.6));put(LP,p,(0,0,0),1.1);lamps.append(p)
for et in(-1,0):
    put(TR,(CX,CY+RA+13,et*HE_));point((CX+2,CY+RA+6,et*HE_+9),2600,(1,.52,.18),.5)
    for s_ in(-1,1):boite((CX+s_*7,CY+RA+7,et*HE_),(.6,13,HE_),BO)
    for q in range(8):
        for x in(-3.02,0,3.02):put(random.choice(PL),(CX+x,CY+RA+13.98,et*HE_+.65+q*1.28),(0,0,0),(1.02,1.35,1.02))
for k,et in((2,0),(5,0),(13,0),(16,0),(4,2),(14,2),(3,3),(15,1)):
    a=2*math.pi*k/NT;p=Vector((CX+math.cos(a)*(RA-1.2),CY+math.sin(a)*(RA-1.2),et*HE_));t=Vector((-math.sin(a),math.cos(a),0));n_=Vector((-math.cos(a),-math.sin(a),0))
    for s_ in(-.55,.55):barre(p+t*s_+n_*2.0,p+t*s_+Vector((0,0,10)),.09,BC)
    for i in range(17):u=i/17+.03;q=p+n_*2.0*(1-u)+Vector((0,0,10*u));barre(q-t*.55,q+t*.55,.05,BC)
tourne([(.01,Z0+.05),(26,Z0+.05),(26,Z0+.01)],TA,(-4,92,0),96);[tourne([(a_,Z0+.07),(b_,Z0+.07)],TJ,(-4,92,0),96) for a_,b_ in((24.6,25.4),(22.8,23.2),(12,12.8),(5,5.4))];[put(mk([(-4+r_*math.sin(k*math.pi/16)*1.,92+r_*math.cos(k*math.pi/16),Z0+.08) for r_,k in((13,2*i-.55),(21.5,2*i),(13,2*i+.55))],[(0,1,2)],TJ)) for i in range(16)]
E_=lambda rot:Euler(rot).to_matrix()
json.dump(dict(c=list(AR_),orb=[[list(E_(r_)@Vector((R_,0,0))),list(E_(r_)@Vector((0,R_,0)))] for R_,r_ in((6.4,(-.2,.3,0)),(9.2,(.25,-.35,0)),(12.2,(.05,.10,0)),(14.3,(-.7,.35,.8)))]),open('s10/orb.json','w'))
# premier plan sombre : balustrade tres proche en bas ? non (pas de rebord). Une pile d'etageres a gauche et a droite
for q in lamps:
    if q.y>12:point(q,420+(q.y*5.),(1,.52,.18),.5)
point(AR_+Vector((0,0,0)),16000,(1,.60,.25),2.3)
# lumiere froide de la verriere et puits de jour
l=bpy.data.lights.new('a','AREA');l.energy=70000;l.color=(.30,.52,1);l.shape='RECTANGLE';l.size=34;l.size_y=60;o=bpy.data.objects.new('a',l);o.location=(gx,gy-1.2,(zb+zt)/2);o.rotation_euler=(math.radians(-90-14),0,0);o.visible_camera=False;o.visible_glossy=False;sc.collection.objects.link(o)
l=bpy.data.lights.new('h','AREA');l.energy=70000;l.color=(1,.72,.45);l.shape='DISK';l.size=50;o=bpy.data.objects.new('h',l);o.location=(CX,CY,HE_*NI+8);o.visible_camera=False;o.visible_glossy=False;sc.collection.objects.link(o)
print('lampes',len(lamps),[px(q)[:2] for q in lamps[:4]],'verriere',px((gx,gy,zb)),px((gx,gy,zt)),'sphere',px(AR_))
rendre('s10',W0)
