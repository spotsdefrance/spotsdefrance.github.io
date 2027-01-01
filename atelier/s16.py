import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
import json
MASK=W0[:];W0=[q for q in W0 if q!='masque']
# Hameau d'automne au bord d'un lac, en face d'un geant de pierre endormi sur ses bras
CAMZ=27.;SH=-.012;cam.shift_y=SH;cam.angle=math.radians(62);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.44,.58,.80,1);bg.inputs[1].default_value=.66
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
GX,GY,GZ=34.,300.,63.
nz=lambda x,y,e,s=0:noise.noise(Vector((x/e,y/e,s)))
def lac(x,y):return ((x-6)/128)**2+((y-200)/86)**2+.16*nz(x,y,46,3)+.06*nz(x,y,15,4)
def hf(x,y):
    a=abs(x-4);z=19.2*(1-ss(33,117,y)**.9)+.8-2.6*ss(7,17,-x)*(1-ss(40,80,y))-1.6*ss(11,20,x)*(1-ss(50,90,y))+26*ss(46,190,a)*ss(18,120,y)*(1-.3*ss(200,300,y))+1.1*nz(x,y,17)*ss(36,60,y)+.25*nz(x,y,6)+4*nz(x,y,60,7)*ss(60,160,a)
    z+=ss(270,620,y)*(95+50*nz(x,y,170,2))+ss(150,330,a)*ss(190,400,y)*45
    e=lac(x,y);return z*ss(.84,1.45,e)+.25-3.2*(1-ss(.72,1.0,e))
# ---------- matieres
BO=teinte(bruite('bois',(.085,.045,.022),(.26,.15,.080),2.4,.8,.6,.04),.48,.52,.75,1.2);BR=teinte(bruite('rondin',(.16,.080,.035),(.42,.24,.115),1.7,.75,.6,.03),.485,.515,.75,1.15);BC=bruite('coupe',(.42,.26,.13),(.64,.44,.25),5,.8,.3,.02)
BA=[bruite('bard%d'%i,a,b_,1.9,.85,.7,.03) for i,(a,b_) in enumerate((((.10,.070,.050),(.27,.20,.15)),((.14,.085,.050),(.33,.21,.13)),((.075,.066,.055),(.21,.19,.165)),((.085,.095,.040),(.20,.22,.085))))]
PI=teinte(bruite('pierre',(.11,.105,.10),(.36,.34,.31),1.3,.9,.9,.06),.48,.52,.7,1.2);PI2=teinte(bruite('pierre2',(.06,.058,.055),(.20,.185,.165),2.2,.9,.9,.05),.47,.53,.6,1.2);NOI=base('noir',(.02,.015,.012),.6);FER=base('fer',(.03,.03,.033),.45)
F1=base('f1',(.9,.6,.3),.4,(1,.52,.17),1.7);F0=base('f0',(.05,.07,.09),.08);LA=base('la',(1,.7,.35),.5,(1,.52,.17),7)
VO=[teinte(bruite('vo%d'%i,a,b_,2,.7,.4,.02),.49,.51,.8,1.15) for i,(a,b_) in enumerate((((.05,.16,.15),(.10,.27,.25)),((.24,.045,.03),(.40,.10,.06)),((.10,.14,.05),(.20,.25,.10)),((.40,.24,.06),(.58,.38,.13))))]
HE=roc_mat('herbe',(.060,.042,.022),(.16,.105,.050),.55,(.085,.105,.030),.62,.45,.7,.15);HE2=bruite('foret',(.14,.075,.025),(.34,.19,.055),.06,.95,.6,.6)
GR=roc_mat('granit',(.105,.105,.108),(.40,.375,.335),.16,(.125,.155,.040),.66,.30,1.,.9,None,None,.55)
nt=GR.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;ge=N(GR,'ShaderNodeNewGeometry')
def mul(f,lo,hi,a,b_):
    global old
    k=N(GR,'ShaderNodeMapRange');k.inputs['From Min'].default_value=lo;k.inputs['From Max'].default_value=hi;k.inputs['To Min'].default_value=a;k.inputs['To Max'].default_value=b_;L.new(f,k.inputs[0]);mm=N(GR,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1;cb=N(GR,'ShaderNodeCombineColor')
    for i in range(3):L.new(k.outputs[0],cb.inputs[i])
    L.new(old,mm.inputs[6]);L.new(cb.outputs[0],mm.inputs[7]);old=mm.outputs[2]
def nn_(sc_,st,det=8,d=0.):
    mp=N(GR,'ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L.new(ge.outputs['Position'],mp.inputs[0]);n=N(GR,'ShaderNodeTexNoise',Scale=sc_,Detail=det,Roughness=.65,Distortion=d);L.new(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
mul(nn_(.35,(1,1,.10)),.36,.62,.52,1.08) # coulures
mul(nn_(1.3,(1,1,1),10),.32,.68,.62,1.25) # grain
n1=nn_(.085,(1,1,1.5),5,1.2);a_=N(GR,'ShaderNodeMath');a_.operation='SUBTRACT';a_.inputs[1].default_value=.5;L.new(n1,a_.inputs[0]);ab=N(GR,'ShaderNodeMath');ab.operation='ABSOLUTE';L.new(a_.outputs[0],ab.inputs[0]);mul(ab.outputs[0],.0,.007,.55,1.) # fissures
L.new(old,b.inputs['Base Color']);bu=[n for n in nt.nodes if n.type=='BUMP'][0];b2=N(GR,'ShaderNodeBump',Strength=.6,Distance=.7);k=N(GR,'ShaderNodeMapRange');k.inputs['From Max'].default_value=.02;L.new(ab.outputs[0],k.inputs[0]);L.new(k.outputs[0],b2.inputs['Height']);L.new(bu.outputs[0],b2.inputs['Normal']);b3=N(GR,'ShaderNodeBump',Strength=.9,Distance=.35);L.new(nn_(1.1,(1,1,1.6),10),b3.inputs['Height']);L.new(b2.outputs[0],b3.inputs['Normal']);L.new(b3.outputs[0],b.inputs['Normal'])
CIT=teinte(bruite('citr',(.55,.16,.02),(.80,.33,.05),3,.5,.3,.02),.47,.53,.75,1.15)
CF=(((.27,.028,.014),(.60,.095,.028)),((.45,.115,.014),(.82,.29,.035)),((.56,.28,.025),(.88,.55,.075)),((.20,.070,.022),(.42,.17,.045)),((.095,.125,.022),(.24,.25,.050)))
FEU=[feuil('fl%d'%i,a,b_,.45) for i,(a,b_) in enumerate(CF)];SAP=feuil('fl8',(.030,.070,.034),(.10,.165,.065),.35);LIE=[feuil('fl9',(.11,.13,.03),(.26,.25,.06),.3),feuil('fla',(.30,.06,.02),(.58,.17,.035),.3)];TRO=bruite('tro',(.085,.062,.048),(.25,.20,.165),2.6,.9,.8,.05,(1,1,.3))
ET=[etoffe('et0',(.62,.10,.05),(.80,.68,.46),.45),etoffe('et1',(.10,.20,.28)),etoffe('et2',(.78,.66,.46)),etoffe('et3',(.70,.36,.06),(.45,.07,.04),.5),etoffe('et4',(.20,.26,.10))]
# ---------- arbres
COU=[couronne(1.,.75,2100,.135,f_) for f_ in FEU]
def arbre(i,h,k): # proche : tronc, charpentieres, boules de feuilles
    random.seed(60+i)
    def f():
        P=[Vector((.35*math.sin(t*3+i),.3*math.sin(t*4+i),h*.72*t)) for t in np.linspace(0,1,10)];tube(P,[.030*h*(1-.72*t)+.10*(t<.05) for t in np.linspace(0,1,10)],TRO,10,.2)
        for j in range(15):
            a=j*2.4+random.uniform(-.3,.3);u=.38+.62*j/14;p=P[min(9,int(u*9))];l=h*(.34*(1-u)**.6+.10)*random.uniform(.85,1.15);q=p+Vector((math.cos(a)*l,math.sin(a)*l,l*.55));tube([p,p.lerp(q,.5)+Vector((0,0,.06*h*(1-u))),q],[.011*h,.007*h,.004*h],TRO,6);put(COU[k if random.random()<.85 else (k+1)%3],q-Vector((0,0,.03*h)),(random.uniform(-.25,.25),random.uniform(-.25,.25),j),h*random.uniform(.13,.19))
        put(COU[k],P[-1]-Vector((0,0,.02*h)),(0,0,2),h*.19)
    return groupe(f)
def loin_(i,h,k): # lointain : leger
    random.seed(90+i);c_=couronne(h*.30,h*.55,620,h*.085,FEU[k])
    def f():put(c_,(0,0,h*.34));d_=couronne(h*.34,h*.3,330,h*.085,FEU[k]);put(d_,(0,0,h*.24));barre((0,0,-1),(0,0,h*.5),h*.022,TRO,5)
    return groupe(f)
def epicea(i,h,n=1500):
    random.seed(120+i);V=[];F=[]
    for _ in range(n):
        u=random.random()**1.1;z=h*(.06+.94*u);et=(u*11+i*.3)%1;r=h*.32*(1-u)**1.0*(1-.5*et)*random.uniform(.5,1)+.02;a=random.uniform(0,6.283);d=Vector((math.cos(a),math.sin(a),-.55+1.9*u**2)).normalized();feuille(V,F,Vector((math.cos(a)*r*.75,math.sin(a)*r*.75,z)),(d+rv()*.25).normalized(),Vector((0,0,1)),h*.070*(1.25-u*.85),h*.013*(1.2-.6*u))
    def f():put(mk(V,F,SAP));barre((0,0,-1),(0,0,h*.9),h*.013,TRO,6)
    return groupe(f)
t0=time.time()
AP=[arbre(i,h,k) for i,(h,k) in enumerate(((10,0),(9,1),(11,2),(8,1),(9.5,3),(7,0),(7.5,2)))];AL=[loin_(i,h,k) for i,(h,k) in enumerate(((10,0),(9,1),(11,2),(10,1),(9,3),(12,1),(10,4),(9,2)))];EP=[epicea(i,h) for i,h in enumerate((13,16,11))];EPP=[epicea(5+i,h,6000) for i,h in enumerate((12,15))]
print('arbres',round(time.time()-t0))
# ---------- cabanes de rondins
def g_(f):return groupe(f)
def fenetre(w,h,lum,vo,fl=True):
    boite((0,-.02,0),(w,.08,h),lum)
    for x in(-w/2-.05,0,w/2+.05):boite((x,-.08,-.05),(.11 if x else .06,.14,h+.1),BC if x else BO)
    for z in(-.1,h*.52,h):boite((0,-.08,z),(w+.25,.16,.10 if z!=h*.52 else .05),BC if z!=h*.52 else BO)
    if vo:
        for s in(-1,1):
            boite((s*(w*.77+.06),-.07,-.02),(w*.46,.07,h+.04),vo)
            for z in(.18,h-.28):boite((s*(w*.77+.06),-.12,z),(w*.44,.04,.09),BO)
    if fl:
        boite((0,-.27,-.36),(w+.2,.30,.24),BO);random.seed(int(w*100));
        for k in range(4):put(COU[(k*2+1)%3],(-w*.36+k*w*.24,-.28,-.16),(0,0,k),(.16,.15,.24))
W_=[g_(lambda:fenetre(1.1,1.25,F1,VO[0])),g_(lambda:fenetre(1.1,1.25,F0,VO[1])),g_(lambda:fenetre(1.0,1.2,F1,VO[3])),g_(lambda:fenetre(.8,.95,F1,None,False)),g_(lambda:fenetre(1.1,1.25,F0,VO[2])),g_(lambda:fenetre(.8,.9,F0,None,False))]
def porte(c_):
    boite((0,-.05,0),(1.15,.10,2.15),c_)
    for x in(-.36,-.12,.12,.36):boite((x,-.11,.02),(.03,.02,2.1),NOI)
    for x in(-.66,.66):boite((x,-.08,0),(.16,.2,2.25),BC)
    boite((0,-.08,2.18),(1.55,.24,.18),BC);boite((0,-.12,1.35),(.38,.06,.42),F1);boite((0,-.6,-.28),(1.9,1.2,.26),PI)
PT=[g_(lambda c_=c_:porte(c_)) for c_ in VO]
def toit(w,y0,y1,z,h,e=.75,ey=.8,sd=0,cr=1.35): # bardeaux poses un a un, pente qui s'evase, faitage qui flechit
    R_=random.Random(sd);L_=w/2+e;nr=int(math.hypot(L_,h)/.36);prof=lambda u:(L_*u,z-.02+h*((1-u)**cr)-.42*ss(.75,1,u)*0) # u 0 faite -> 1 egout
    fa=lambda y:-.16*(1-(2*(y-y0)/(y1-y0)-1)**2)
    for s in(-1,1):
        V=[];F=[];mi=[]
        for r in range(nr+1):
            ua=max(0,(r-.25)/nr);ub=min(1.03,(r+1.15)/nr);xa,za=prof(min(1,ua));xb,zb=prof(min(1,ub));
            if ub>1:xb+=(ub-1)*L_;zb-=(ub-1)*h*.3
            dx,dz=xb-xa,zb-za;l=math.hypot(dx,dz);nx,nn=-dz/l,dx/l;y=y0-ey+R_.uniform(-.2,0)
            while y<y1+ey:
                bw=R_.uniform(.20,.42);g=.012;jl=R_.uniform(-.06,.05);up=R_.uniform(.055,.10);b=len(V);ya,yb=y+g,y+bw-g;f_=fa(y)
                x2,z2=xb+dx/l*jl,zb+dz/l*jl
                for yy in(ya,yb):V+=[(s*xa,yy,za+f_+.015),(s*(xa+nx*.03),yy,za+nn*.03+f_+.015),(s*(x2+nx*up),yy,z2+nn*up+f_),(s*(x2+nx*(up-.05)),yy,z2+nn*(up-.05)+f_)]
                F+=[(b+1,b+2,b+6,b+5),(b+2,b+3,b+7,b+6),(b,b+1,b+2,b+3),(b+4,b+5,b+6,b+7)];k=R_.random();m=3 if k<.10+.30*(r/nr)**2 else (0 if k<.55 else 1 if k<.72 else 2);mi+=[m]*4;y+=bw
        me=mk(V,F,BA[0]);[me.materials.append(q) for q in BA[1:]];me.polygons.foreach_set('material_index',mi);put(me)
        # sous-face et rives
        Q=[prof(u) for u in np.linspace(0,1,9)];V=[(s*x,y,zz-.10+fa(y)) for y in np.linspace(y0-ey,y1+ey,9) for x,zz in Q];put(mk(V,[(j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i) for j in range(8) for i in range(8)],BO))
        for y in(y0-ey-.03,y1+ey+.03):
            V=[];
            for x,zz in Q:V+=[(s*x,y-.05,zz-.26),(s*x,y-.05,zz+.06),(s*x,y+.05,zz+.06),(s*x,y+.05,zz-.26)]
            put(mk(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(8) for j in range(4)],BC if sd%3 else BO))
    P=[Vector((0,y,z+h+.10+fa(y))) for y in np.linspace(y0-ey,y1+ey,12)];tube(P,[.13]*12,BO,8)
    for _ in range(int((y1-y0)*w*.22)): # coussins de mousse et feuilles tombees
        s=R_.choice((-1,1));u=R_.uniform(.15,.97)**.7;y=R_.uniform(y0-ey,y1+ey);x,zz=prof(u);put(COU[R_.choice((4,4,4,1))],(s*x,y,zz+.02+fa(y)),(0,s*math.atan2(h*.9,L_),R_.uniform(0,6)),(R_.uniform(.15,.5),R_.uniform(.2,.6),R_.uniform(.08,.16)))
    return lambda u:prof(u)[1]
def cheminee(x,y,z0,z1,r=.55,sd=0):
    R_=random.Random(sd);z=z0;n=0
    while z<z1:
        h=R_.uniform(.22,.34);k=r*(1+.35*max(0,1-(z-z0)/1.5)*0)
        for s in range(4):
            a=s*math.pi/2;u=-k
            while u<k-.05:
                l=min(R_.uniform(.25,.55),k-u);c_=Vector((math.sin(a),-math.cos(a),0))*(k+R_.uniform(-.03,.05))+Vector((math.cos(a),math.sin(a),0))*(u+l/2);boite((x+c_.x,y+c_.y,z),(l-.02,.28,h-.02),PI,a+R_.uniform(-.05,.05));u+=l
        z+=h
    boite((x,y,z0),(2*r-.1,2*r-.1,z1-z0),NOI);boite((x,y,z1),(2*r+.5,2*r+.5,.16),PI)
    for q in(-.25,.25):tourne([(.20,0),(.16,.5),(.19,.55)],CIT,(x+q,y,z1+.15),10)
def rondins(w,d,h,z=0,r=.21,sd=0): # murs de rondins croises
    R_=random.Random(sd);n=int(h/(2*r*.92))
    for k in range(n):
        for s in(-1,1):
            zz=z+r+k*2*r*.92;q=r*R_.uniform(.94,1.05);e=.42+R_.uniform(-.06,.08)
            for a,b_ in(((-w/2-e,s*d/2,zz),(w/2+e,s*d/2,zz)),((s*w/2,-d/2-e,zz+r*.92),(s*w/2,d/2+e,zz+r*.92))):
                barre(a,b_,q,BR,9);a,b_=Vector(a),Vector(b_);t=(b_-a).normalized();barre(a-t*.006,a,q*.9,BC,9);barre(b_,b_+t*.006,q*.9,BC,9)
    boite((0,0,z),(w-.1,d-.1,h),NOI);return z+n*2*r*.92
CHEM=[]
def cabane(i,w,d,h=2.9,pente_=1.1,por=True,et=True):
    random.seed(400+i);zt=.0
    def f():
        for a in range(4): # soubassement de pierres
            L_=w if a%2==0 else d;o=(d if a%2==0 else w)/2;u=-L_/2-.2;an=a*math.pi/2
            while u<L_/2+.2:
                l=random.uniform(.5,1.1);n=Vector((math.sin(an),-math.cos(an),0))*(o+.05)+Vector((math.cos(an),math.sin(an),0))*(u+l/2);boite((n.x,n.y,-3.2),(l-.04,.55,3.2+random.uniform(-.06,.1)),PI,an+random.uniform(-.04,.04));u+=l
        z=rondins(w,d,h,.05,.21,i);H_=w*.5*pente_+.5
        for y,sg in((-d/2,-1),(d/2,1)): # pignons en planches
            n=int(w/.34)
            for k in range(n):x=-w/2+(k+.5)*w/n;u=abs(x)/(w/2+.75);top=H_*(1-u)**1.35-.16;boite((x,y,z-.1),(w/n-.02,.12+.03*(k%2),max(.05,top)),BO if i%2 else BR)
            o=put(W_[3],(0,y+sg*.07,z+H_*.18),(0,0,0 if sg<0 else math.pi),1.05)
        toit(w,-d/2,d/2,z,H_,.75,.9,i)
        cx=random.choice((-1,1))*w*.24;cy=d*random.uniform(.05,.3);cheminee(cx,cy,z,z+H_+.9,.52,i);CHEM.append((i,cx,cy,z+H_+1.7))
        # ouvertures
        for s in(0,2):
            a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0))
            if s==0:put(PT[i%4],nn*(d/2+.20)+t*w*.20+Vector((0,0,.1)),(0,0,a));put(W_[(i*2)%3],nn*(d/2+.22)-t*w*.22+Vector((0,0,1.15)),(0,0,a))
            else:
                for u in(-.25,.25):put(W_[(i+int(u*4))%5],nn*(d/2+.22)+t*w*u+Vector((0,0,1.15)),(0,0,a))
        for s in(1,3):
            a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0))
            for u in(-.27,.2):put(W_[random.randrange(5)],nn*(w/2+.22)+t*d*u+Vector((0,0,1.1)),(0,0,a))
        if por: # auvent et banc sous le pignon
            V=[(-w*.02,-d/2-.2,2.75),(w*.46,-d/2-.2,2.75),(w*.46,-d/2-1.9,2.25),(-w*.02,-d/2-1.9,2.25)];put(mk(V+[(x,y,zz-.1) for x,y,zz in V],[(0,1,2,3),(7,6,5,4),(3,2,6,7),(1,5,6,2),(0,3,7,4)],BA[1]))
            for x in(0,w*.44):barre((x,-d/2-1.8,-.3),(x,-d/2-1.8,2.3),.09,BR,7)
            tourne([(.02,0),(.11,.05),(.13,.27),(.02,.36)],LA,(w*.44,-d/2-1.95,1.75),8)
        if i%2==0: # bucher contre le mur
            for a in range(9):
                for b in range(5):
                    if random.random()<.93:x=w/2+.55;yy=-d*.1+a*.27;zz=.15+b*.25;barre((x-.35,yy+(b%2)*.13,zz),(x+.55+random.uniform(-.05,.05),yy+(b%2)*.13,zz),.125*random.uniform(.85,1.05),BC if random.random()<.8 else BR,7)
    return groupe(f)
CA=[cabane(0,6.4,7.6),cabane(1,7.4,8.4,3.1,1.0),cabane(2,5.6,6.6,2.8,1.25),cabane(3,6.8,9.4,2.9,1.05),cabane(4,5.2,5.8,2.7,1.3)]
print('cabanes',round(time.time()-t0))
t_=sol(hf,HE,4,300,330,330,.9);
grille(lambda x,y:hf(x,y)-.4,HE2,-900,900,285,1100,230,120)
# ---------- geant
Z=np.load('/home/claude/m5/s16/geant.npz')
def npm(v,f,m):
    me=bpy.data.meshes.new('n');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3));me.polygons.foreach_set('loop_total',np.full(len(f),3));me.materials.append(m);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f));return put(me,(GX,GY,GZ))
GB=GR.copy();GB.name='barbe_';[setattr(e,'color',tuple(a*b for a,b in zip(e.color,(.62,.74,.46,1)))) for n in GB.node_tree.nodes if n.type=='VALTORGB' for e in n.color_ramp.elements]
for k in('tete','barbe','corps'):npm(Z[k+'v'],Z[k+'f'],GB if k=='barbe' else GR)
# ---------- hameau
LP=[];HZ=[]
def px0(p):f=960/math.tan(math.radians(31));return 960+p[0]*f/p[1],540+SH*1920-(p[2]-CAMZ)*f/p[1]
def lampe(p,h=2.6):p=Vector(p);barre(p,p+Vector((0,0,h)),.07,BO,6);barre(p+Vector((0,0,h-.1)),p+Vector((.5,0,h-.05)),.04,BO,5);q=p+Vector((.5,0,h-.55));tourne([(.03,0),(.14,.04),(.16,.32),(.02,.44)],LA,q,8);LP.append(q+Vector((0,-.25,.2)))
MAI=[(1,-16.5,30,.55),(3,22.5,44,-.55),(0,-27,60,.25),(2,-14,72,-.35),(4,15.5,72,.5),(0,35,76,-.5),(1,-41,88,.6),(4,27,98,.2),(2,-27,104,.1),(3,55,100,-.7),(4,-62,112,.5),(2,-96,150,.9),(0,104,150,-.9),(1,-112,262,1.0),(2,-98,283,.7)]
for i,x,y,rz in MAI:
    z=min(hf(x+a,y+b) for a in(-2.5,2.5) for b in(-2.5,2.5))+.55;put(CA[i],(x,y,z),(0,0,rz));HZ.append((x,y))
    if y<125:LP.append(Vector((x+math.sin(rz)*6.2,y-math.cos(rz)*6.2,z+2.2)))
CHP=[]
for i,x,y,rz in MAI:
    j,cx,cy,cz=[q for q in CHEM if q[0]==i][0];z=min(hf(x+a,y+b) for a in(-2.5,2.5) for b in(-2.5,2.5))+.55;CHP.append(px((x+cx*math.cos(rz)-cy*math.sin(rz),y+cx*math.sin(rz)+cy*math.cos(rz),z+cz)))
CH_=lis([(-3.2,18,0),(-2.2,27,0),(1.5,36,0),(3.5,46,0),(-3,58,0),(-4,70,0),(4,82,0),(5,96,0),(4,112,0)],30)
random.seed(8)
def galet(r):return mk([(0,0,.07)]+[(math.cos(a)*r*(1+.2*math.sin(a*3+r*9)),math.sin(a)*r*.75*(1+.2*math.cos(a*2+r*5)),q) for q,rr in((.05,1),(-.1,1)) for a in np.linspace(0,2*math.pi,11)[:-1]],[(0,1+k,1+(k+1)%10) for k in range(10)]+[(1+k,11+k,11+(k+1)%10,1+(k+1)%10) for k in range(10)],PI)
GA=[galet(r) for r in(.32,.42,.5,.38)]
for p in CH_[::1]:
    for _ in range(4):q=p+Vector((random.uniform(-.95,.95),random.uniform(-.3,.3),0));put(random.choice(GA),(q.x,q.y,hf(q.x,q.y)+.02),(random.uniform(-.05,.05),0,random.uniform(0,6)),random.uniform(.6,1.1))
for k in(130,165,205,232):p=CH_[k];lampe((p.x+1.7,p.y,hf(p.x+1.7,p.y)))
# ---------- cour au premier plan
def sph(p,s,m,seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def citrouille(r,m):
    V=[];F=[];n=40;M=12
    for j in range(M+1):
        t=math.pi*j/M
        for k in range(n):a=2*math.pi*k/n;rr=r*math.sin(t)**.8*(1-.10*abs(math.cos(a*5))**6*1.3);V.append((rr*math.cos(a),rr*math.sin(a),r*.72*(1-math.cos(t)*(1-.22*math.exp(-(t-math.pi)**2*6))*1)-(.14*r if j==M else 0)))
    for j in range(M):F+=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for k in range(n)]
    def f():put(mk(V,F,m,True));tube([Vector((0,0,1.3*r)),Vector((.03,0,1.55*r)),Vector((.12*r+.05,0,1.75*r))],[.13*r,.09*r,.10*r],TRO,7)
    return groupe(f)
CRE=teinte(bruite('citc',(.62,.50,.32),(.80,.72,.55),3,.5,.3,.02),.47,.53,.8,1.1);CVE=teinte(bruite('citv',(.10,.15,.06),(.28,.30,.14),4,.5,.3,.02),.47,.53,.8,1.1)
CI_=[citrouille(.36,CIT),citrouille(.27,CIT),citrouille(.30,CRE),citrouille(.24,CVE),citrouille(.48,CIT)]
def sz(x,y):return hf(x,y)
def cit(x,y,k,s=1.,dz=0.):put(CI_[k],(x,y,sz(x,y)-.02+dz),(random.uniform(-.12,.12),random.uniform(-.12,.12),random.uniform(0,6)),s)
random.seed(21)
for x,y,k,s in((-6.1,29.0,4,1.1),(-5.3,28.6,2,1),(-5.5,29.6,0,1),(-6.7,28.3,1,1.1),(-4.7,29.2,3,1),(-7.0,29.5,0,.9),(3.1,33.9,0,1),(3.75,34.2,1,1),(3.3,34.6,2,.9)):cit(x,y,k,s)
for _ in range(26): # carre de citrouilles
    x,y=random.uniform(7.6,14.2),random.uniform(35.2,40.5);cit(x,y,random.choice((0,0,1,0,4,2)),random.uniform(.7,1.1))
for _ in range(90):x,y=random.uniform(7.2,14.6),random.uniform(34.8,41);put(COU[4],(x,y,sz(x,y)-.05),(0,0,random.uniform(0,6)),(random.uniform(.25,.5),random.uniform(.25,.5),random.uniform(.2,.4)))
def table(x,y,rz):
    def f():
        for k in range(5):boite((0,-.42+k*.21,.74),(2.3,.195,.06),BC if k%2 else BO,random.uniform(-.006,.006))
        for s in(-.85,.85):
            barre((s,-.45,0),(s,.35,.74),.05,BO,6);barre((s,.45,0),(s,-.35,.74),.05,BO,6)
        for yy in(-.95,.95):
            boite((0,yy,.42),(2.2,.32,.07),BC)
            for s in(-.8,.8):tourne([(.13,0),(.13,.42)],BR,(s,yy,0),9)
        boite((.1,0,.80),(1.1,.62,.012),ET[2],.03);tourne([(.08,0),(.15,.06),(.16,.14),(.10,.22),(.04,.25),(.03,.29)],VO[0],(.05,.05,.81),16);barre((.19,.05,.91),(.31,.05,1.0),.022,VO[0],6)
        for a,b in((-.35,-.2),(.5,.18),(.42,-.24)):tourne([(.045,0),(.055,.10),(.045,.10),(.035,.02)],VO[3],(a,b,.81),10)
        tourne([(.02,0),(.19,.0),(.22,.05),(.17,.10),(.0,.12)],CIT,(-.62,.12,.81),18);tourne([(.03,0),(.10,.03),(.11,.24),(.02,.32)],LA,(.88,0,.81),8)
    put(groupe(f),(x,y,sz(x,y)),(0,0,rz));LP.append(Vector((x+.8,y-.1,sz(x,y)+1.3)))
table(2.2,30.6,.18)
def charrette(x,y,rz):
    def f():
        boite((0,0,.75),(1.5,2.6,.08),BO)
        for s in(-1,1):
            for z in(.9,1.15):boite((s*.76,0,z),(.06,2.6,.16),BC)
            for yy in(-1.2,0,1.2):boite((s*.79,yy,.75),(.07,.09,.62),BO)
            c_=Vector((s*.95,-.2,.62));P=[c_+Vector((0,math.cos(a)*.62,math.sin(a)*.62)) for a in np.linspace(0,2*math.pi,29)];tube(P,[.05]*29,BO,6)
            for k in range(10):a=k*math.pi/5;barre(c_,c_+Vector((0,math.cos(a)*.6,math.sin(a)*.6)),.028,BC,5)
            barre((s*.5,-1.3,.8),(s*.42,-3.0,.35),.05,BO,6)
        barre((-1.05,-.2,.62),(1.05,-.2,.62),.07,BO,8);boite((0,1.3,.85),(1.5,.06,.45),BC)
        for k in range(16):put(CI_[random.choice((0,1,2,0,3))],(random.uniform(-.5,.5),random.uniform(-1,1.05),.83+.38*(k>10)),(random.uniform(-.3,.3),0,k),random.uniform(.75,1.0))
    put(groupe(f),(x,y,sz(x,y)),(0,0,rz))
charrette(-2.6,34.6,1.25)
def puits(x,y):
    z=sz(x,y)
    for j in range(5):
        for k in range(13):a=(k+.5*(j%2))*2*math.pi/13;boite((x+math.cos(a)*.95,y+math.sin(a)*.95,z-.1+j*.22),(random.uniform(.36,.46),random.uniform(.30,.40),.20+random.uniform(-.02,.02)),PI2,a+math.pi/2+random.uniform(-.14,.14))
    tourne([(.0,0),(.8,0)],NOI,(x,y,z+.7),16)
    for s in(-1,1):barre((x+s*1.05,y,z),(x+s*1.05,y,z+2.3),.09,BR,7)
    barre((x-1.2,y,z+1.75),(x+1.2,y,z+1.75),.08,BO,8);tube([Vector((x+.1,y-.0,z+1.75)),Vector((x+.1,y,z+1.25))],[.02]*2,BC,5);tourne([(.13,0),(.17,.3)],BO,(x+.1,y,z+.95),12)
    o=[q for q in sc.collection.objects];toit(1.9,-.75,.75,0,.95,.35,.25,31)
    for q in sc.collection.objects:
        if q not in o:q.location+=Vector((x,y,z+2.2))
puits(6.9,31.2)
def cloture(P):
    P=[Vector((x,y,sz(x,y))) for x,y in P]
    for a,b_ in zip(P,P[1:]):
        n=max(1,int((b_-a).length/1.9))
        for k in range(n):
            p,q=a.lerp(b_,k/n),a.lerp(b_,(k+1)/n);p.z,q.z=sz(p.x,p.y),sz(q.x,q.y);barre(p-Vector((0,0,.3)),p+Vector((random.uniform(-.05,.05),0,1.15)),.075,BR,7)
            for h in(.42,.88):barre(p+Vector((0,-.06,h+random.uniform(-.05,.05))),q+Vector((0,-.06,h+random.uniform(-.05,.05)))+(q-p)*.08,.05,BO if h<.5 else BC,6)
cloture([(-9.5,39.5),(-5,41.2),(.2,42)]);cloture([(3.6,42.2),(8,42.4),(15.3,41.6),(16,35)])
lampe((3.6,42.2,sz(3.6,42.2)),2.0)
# linge : couvertures
def corde(a,b_):
    a,b_=Vector(a),Vector(b_);P=[a.lerp(b_,t)-Vector((0,0,.35*4*t*(1-t))) for t in np.linspace(0,1,15)];tube(P,[.013]*15,BC,4);d=(b_-a).normalized();t=.08
    for k in range(5):
        w=random.uniform(.9,1.5);u=w/(b_-a).length
        if t+u>.95:break
        p=a.lerp(b_,t)-Vector((0,0,.35*4*t*(1-t)));q=a.lerp(b_,t+u)-Vector((0,0,.35*4*(t+u)*(1-t-u)));h=random.uniform(1.0,1.4);toile(p,q,q-Vector((0,0,h)),p-Vector((0,0,h)),ET[(k*3+1)%5],0,9,k*3,.03);t+=u+.03
for x,y in((-9.4,36.0),(-4.4,37.6)):barre((x,y,sz(x,y)-.3),(x,y,sz(x,y)+2.25),.07,BR,7)
corde((-9.4,36.0,sz(-9.4,36)+2.2),(-4.4,37.6,sz(-4.4,37.6)+2.2))
ROU=bruite('roux',(.35,.14,.04),(.66,.33,.12),7,.9,.3,.01,(1,3,1))
def chat(p): # chat roux assis, tourne vers le geant
    q=Vector(p);sph(q+Vector((0,0,.20)),(.14,.17,.22),ROU);sph(q+Vector((0,.05,.32)),(.095,.10,.16),ROU);sph(q+Vector((.01,.08,.52)),.105,ROU,16)
    for s in(-1,1):put(mk([tuple(q+Vector((.01+s*.10,.07,.57))),tuple(q+Vector((.01+s*.025,.07,.61))),tuple(q+Vector((.01+s*.075,.07,.71)))],[(0,1,2)],ROU))
    tube([q+Vector((.05,-.14,.06)),q+Vector((.20,-.20,.05)),q+Vector((.32,-.10,.06)),q+Vector((.34,.03,.10))],[.045,.045,.04,.025],ROU,8)
tourne([(.48,-.3),(.45,.55)],BR,(-3.9,26.2,sz(-3.9,26.2)),14);tourne([(0,.551),(.45,.55)],BC,(-3.9,26.2,sz(-3.9,26.2)),14);chat((-3.9,26.2,sz(-3.9,26.2)+.55))
def meule(x,y,r,m,n): # tas de feuilles
    V=[];F=[]
    for _ in range(n):a=random.uniform(0,6.283);q=abs(random.gauss(0,.5));h=max(0,1-q*q)*r*.55*random.random()**.3;px_,py_=x+math.cos(a)*q*r,y+math.sin(a)*q*r;feuille(V,F,Vector((px_,py_,sz(px_,py_)+h)),(rv()+Vector((0,0,.1))).normalized(),Vector((0,.1,1)),.16,.055)
    put(mk(V,F,m))
meule(.6,33.4,1.1,FEU[1],2600);meule(.9,33.1,1.0,FEU[2],1200);barre((1.6,33.0,sz(1.6,33)),(2.2,33.6,sz(2.2,33.6)+1.5),.025,BC,5)
for k,f_ in enumerate(FEU[:4]): # feuilles au sol
    V=[];F=[]
    for _ in range(38000):
        y=15+85*random.random()**2.2;x=random.uniform(-.62,.62)*y
        if noise.noise(Vector((x/3.,y/3.,k*5)))+random.uniform(-.5,.5)<.02:continue
        feuille(V,F,Vector((x,y,hf(x,y)+.035)),Vector((random.gauss(0,1),random.gauss(0,1),.25*random.gauss(0,1))).normalized(),Vector((.1,.1,1)),random.uniform(.10,.17),.05)
    put(mk(V,F,f_))
AST=[couronne(1.,.9,700,.15,feuil('fl5',(.20,.07,.34),(.48,.24,.66))),couronne(1.,.9,700,.15,feuil('fl6',(.62,.56,.50),(.86,.80,.72))),couronne(1.,.9,700,.15,feuil('fl7',(.50,.05,.12),(.74,.16,.24)))]
for x,y,k,q in((5.1,30.4,0,.55),(5.4,31.6,1,.42),(8.5,31.0,0,.6),(8.9,31.9,2,.45),(4.4,41.3,0,.6),(5.5,41.6,1,.5),(6.5,41.7,0,.55),(-1.0,41.4,0,.55),(-2.2,41.2,1,.5),(-3.3,41.0,0,.6),(-9.3,29.5,0,.7),(-9.0,30.8,1,.55),(-9.4,32.,2,.55),(11.8,27.5,0,.7),(12.8,28.2,1,.6),(11.,28.5,2,.5),(-8.6,24.2,0,.6),(-9.2,23.2,1,.5)):
    put(AST[k],(x,y,sz(x,y)-.05),(0,0,x),(q,q,q*1.15));
    for j in range(5):a=j*1.3+x;put(AST[k],(x+math.cos(a)*q*1.1,y+math.sin(a)*q*.9,sz(x,y)-.1),(0,0,a),q*random.uniform(.35,.6))
lampe((-5.6,24.2,sz(-5.6,24.2)),2.3)
TOU=[]
for i in range(4): # touffes d'herbe seche
    V=[];F=[]
    for _ in range(60):
        a=random.uniform(0,6.28);d=Vector((math.cos(a)*.35,math.sin(a)*.35,1)).normalized();p=Vector((random.gauss(0,.14),random.gauss(0,.14),0));l=random.uniform(.25,.6);s=Vector((-d.y,d.x,0)).normalized()*.012;b=len(V);V+=[tuple(p-s),tuple(p+s),tuple(p+d*l+Vector((d.x,d.y,-.1))*l*.4)];F.append((b,b+1,b+2))
    TOU.append(mk(V,F,LIE[0]))
for _ in range(3600):
    y=15+75*random.random()**1.5;x=random.uniform(-.62,.62)*y
    if min((Vector((x,y,0))-p).length for p in CH_[::6])>1.3 and nz(x,y,4,9)>-.15:put(random.choice(TOU),(x,y,hf(x,y)),(0,0,random.uniform(0,6)),random.uniform(.6,1.25))
print('cour',round(time.time()-t0))
# ---------- ponton, barques
def barque(p,rz,s=1.):
    def f():
        V=[];n=20
        for i in range(n+1):u=i/n*2-1;w=.85*(1-abs(u)**2.5)**.8+.02;z=.45+.5*abs(u)**3;V+=[(-w,u*2.6,z),(-w*.7,u*2.45,-.2),(w*.7,u*2.45,-.2),(w,u*2.6,z)]
        put(mk(V,[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],VO[int(abs(p[0]))%4],True))
        for y in(-1.2,.1,1.3):boite((0,y,.28),(1.45,.28,.05),BC)
        barre((-.4,-1.9,.5),(.3,1.7,.62),.03,BC,5)
    put(groupe(f),p,(0,0,rz),s)
def ponton(x0,y0,n):
    for k in range(n):
        y=y0+k*.34;boite((x0+random.uniform(-.06,.06),y,.75),(2.0,.30,.08),BO,random.uniform(-.02,.02))
        if k%7==0:
            for s in(-1,1):barre((x0+s*.95,y,-2),(x0+s*.95,y,1.5),.10,BR,7)
    lampe((x0+.9,y0+n*.34,.8),2.2)
ponton(4,113,50);barque((7.0,126,.02),.15);barque((1.2,121,.02),-.1);barque((-34,131,.02),1.1);barque((-22,206,.02),1.2,1.3)
EAU=bruite('eau',(.006,.014,.018),(.010,.022,.026),.05,.05,.03,.06);put(mk([(-260,95,0),(260,95,0),(260,330,0),(-260,330,0)],[(0,1,2,3)],EAU))
V=[];F=[] # feuilles qui flottent pres de la rive
for _ in range(2600):
    y=random.uniform(114,215);x=random.uniform(-.6,.6)*y
    if lac(x,y)<.93 and noise.noise(Vector((x/14,y/5,1)))>.12:b=len(V);r=random.uniform(.08,.17);V+=[(x-r,y-r*.6,.015),(x+r,y-r*.6,.015),(x+r*.4,y+r,.015)];F.append((b,b+1,b+2))
put(mk(V,F,FEU[1]))
# ---------- forets
random.seed(33)
def libre(x,y,r):return all(math.hypot(x-a,y-b)>r for a,b in HZ) and min((Vector((x,y,0))-p).length for p in CH_[::8])>3.
n=0
for x,y,i,s in((14.8,33.5,0,.92),(-23.5,40,1,.95),(-34,46,0,1.1),(33,52,2,1.0),(40,62,3,1.05),(-9.5,56.5,6,.72),(10.2,58,5,.62)):put(AP[i],(x,y,hf(x,y)-.2),(0,0,x),s)
for _ in range(2600):
    y=random.uniform(48,300);x=random.uniform(-.72,.72)*y
    if lac(x,y)<1.16 or not libre(x,y,7.5):continue
    a=abs(x/y);z=hf(x,y)
    if y<122 and a<.30 and random.random()<.90:continue
    if nz(x,y,26,12)+random.uniform(-.35,.35)<-.18:continue
    con=random.random()<.20+.25*(nz(x,y,40,4)>.1);s=random.uniform(.7,1.2)
    if y<122 and a<.36:s*=.62
    me=(random.choice(EPP if y<110 else EP) if con else random.choice(AP if y<135 else AL));put(me,(x,y,z-.3),(0,0,random.uniform(0,6)),(s*random.uniform(.9,1.1),s*random.uniform(.9,1.1),s));n+=1
for _ in range(9000):
    y=random.uniform(285,900)**1.;x=random.uniform(-.78,.78)*y
    if abs(x-GX)<125 and y<470 or lac(x,y)<1.2:continue
    con=random.random()<.12+.4*(nz(x,y,80,4)>.1);s=random.uniform(.9,1.5);k=min(7,max(0,int(4+5*nz(x,y,70,8)+random.gauss(0,1.5))));put(random.choice(EP) if con else AL[k],(x,y,hf(x,y)-.5),(0,0,random.uniform(0,6)),s);n+=1
# ---------- le geant habite : arbres sur le dos et la tete, lierre, maisonnette
FR=rayon();TG=[]
def surg(x,y):
    l,nn=FR(x,y,260);return (l,nn) if l is not None else (None,None)
for _ in range(1500):
    x,y=GX+random.uniform(-150,150),GY+random.uniform(-40,175);l,nn=surg(x,y)
    if l is None or l.z<14 or nn.z<.62:continue
    lx,ly,lz=l.x-GX,l.y-GY,l.z-GZ;te=(lx/31)**2+((ly-8)/36)**2<1 and lz>20
    if te:
        if lz<30+.1*ly:continue
        s=random.uniform(.34,.62)
    elif ly<32 and lz<0:
        if random.random()<.80 or lx>-25 and lx<70:continue
        s=random.uniform(.35,.6)
    else:
        if nz(x,y,24,5)+random.uniform(-.3,.3)<-.12:continue
        s=random.uniform(.6,1.15)
    TG.append((l,s))
for l,s in TG:put(random.choice(EP) if random.random()<.16 else random.choice(AL),l-Vector((0,0,.6)),(0,0,random.uniform(0,6)),s)
LI=[couronne(1.,.8,240,.55,f_) for f_ in LIE]
def lierre(v,f,n,cond,r0,r1,col=.35):
    a,b_,c_=v[f[:,0]],v[f[:,1]],v[f[:,2]];nn=np.cross(b_-a,c_-a);ar=np.linalg.norm(nn,axis=1);ix=np.random.default_rng(3).choice(len(f),n,p=ar/ar.sum())
    for i in ix:
        p=Vector(a[i].tolist());q=Vector(nn[i].tolist()).normalized()
        if cond(p,q):put(LI[1 if noise.noise(p*.09+Vector((3,0,0)))+random.uniform(-.2,.2)>col-.25 else 0],p+Vector((GX,GY,GZ))-q*.2,q.to_track_quat('Z','Y').to_euler(),random.uniform(r0,r1))
lierre(Z['barbev'],Z['barbef'],2600,lambda p,q:q.y<.35 and noise.noise(p*.13)+.012*(-p.z-30)>-.12,.45,1.05,.25)
lierre(Z['tetev'],Z['tetef'],5200,lambda p,q:not(p.y<-18 and p.z<27) and (p.z>27+4*noise.noise(p*.2)-.12*p.y and p.z<46) or (abs(p.x)>24 and p.y>2 and noise.noise(p*.12)>-.05),.7,1.5,.3)
lierre(Z['corpsv'],Z['corpsf'],9000,lambda p,q:noise.noise(p*.045+Vector((9,2,1)))+.35*q.z>.27 and p.y<70,.7,1.7,.3)
def perche(lx,ly,i,rz,s=.95):
    l,nn=surg(GX+lx,GY+ly);p=l-Vector((0,0,.4));put(CA[i],p,(0,0,rz),s);LP.append(p+Vector((math.sin(rz)*5,-math.cos(rz)*6,2.5)));return p
M1=perche(-78,22,4,.25);M2=perche(-64,34,2,-.2,.85)
j,cx,cy,cz=[q for q in CHEM if q[0]==4][0];CHP.append(px(M1+Vector((cx,cy,cz))))
for k in range(9): # lanternes le long de l'avant-bras
    l,nn=surg(GX-100+k*9.,GY-8-k*1.9)
    if l is not None and l.z>8:barre(l-Vector((0,0,.3)),l+Vector((0,0,2.6)),.10,BO,5);tourne([(.05,0),(.34,.1),(.36,.7),(.05,.95)],LA,l+Vector((0,0,2.6)),8);LP.append(l+Vector((0,-1,3)))
# ---------- montagnes
MT=roc_mat('mont',(.07,.075,.09),(.24,.24,.25),.010,(.20,.12,.05),.45,.3,1,12)
grille(lambda x,y:130+330*crete(x/1100,y/1100,5,3)*ss(1000,2300,y)*(.55+.45*ss(0,1300,abs(x+150)))-120*(1-ss(900,1400,y)),MT,-2600,2600,950,3800,420,210)
LP.sort(key=lambda q:q.y)
for q in LP:point(q,(70 if q.y<60 else 160) if q.y<200 else 900,(1,.52,.18),.2)
json.dump({'chem':CHP,'tete':[px((GX+a,GY+b,GZ+c_)) for a,b,c_ in((-40,0,0),(40,0,0),(0,0,50),(0,0,-45),(-110,60,0),(110,60,0))]},open('/home/claude/m5/s16/pts.json','w'))
soleil((.50,.70,-.42),4.4,(1,.80,.55),.018)
print('objets',len(sc.collection.objects),'arbres',n,len(TG),'scene',round(time.time()-t0),flush=True)
rendre('s16',W0)
if 1:
    if 'masque' in MASK:masque('s16','masque',{'fl0':(1,0,0),'fl1':(1,0,0),'fl2':(1,0,0),'fl3':(1,0,0),'fl4':(1,0,0),'fl8':(.5,0,0),'fl9':(.3,0,0),'et':(0,1,0),'eau':(0,0,1)})
