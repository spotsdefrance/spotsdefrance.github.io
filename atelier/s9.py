import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
# Vallee des moulins geants au printemps, matin clair
cam.shift_y=.075;cam.angle=math.radians(66);co.location=(0,0,8);bg.inputs[0].default_value=(.42,.62,1,1);bg.inputs[1].default_value=.85
ZE=-36.5
def riv(y):return 18+27*math.sin((y-268)/70)
MO=[(47,150,1.25,-22),(-62,232,1.25,-24),(150,330,1.35,-18),(-15,430,1.3,-24),(-190,470,1.4,-10),(95,620,1.4,-20),(-120,760,1.4,-14),(300,720,1.5,-4)]
def hs(x,y):
    v=-32+min(60,max(0,abs(x-riv(y)*.5)-40-y*.16)*.24)+7*noise.noise(Vector((x/90,y/90,3)))+2.2*noise.noise(Vector((x/28,y/28,8)))+max(0,y-700)*.05
    ye=min(46,max(11,21-1.25*x+7*noise.noise(Vector((x/9,0,4)))));a=5.7-.095*y-(max(0,y-ye)**1.4)*.55+.8*noise.noise(Vector((x/13,y/13,1)))*min(1,y/14);h=max(v,a) if abs(v-a)>6 else max(v,a)+(6-abs(v-a))**2/24
    d=abs(x-riv(y))/(10+y*.03);t=max(0,1-d*.5);h=h*(1-t*t*(3-2*t))+(ZE-2)*t*t*(3-2*t) if y>55 else h
    for mx,my,s,z in MO:
        q=math.hypot(x-mx,(y-my)*.9)/(34*s)
        if q<1.6:k=max(0,1-max(0,q-.45)/1.15);k=k*k*(3-2*k);h=h*(1-k)+z*k
    return h
# prairie : bandes de champs de fleurs + herbe
PR=base('pre',rough=.95);nt=PR.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];b.inputs['Specular IOR Level'].default_value=.15;at=N(PR,'ShaderNodeVertexColor');at.layer_name='c';no=N(PR,'ShaderNodeTexNoise',Scale=.9,Detail=9,Roughness=.7);g_=N(PR,'ShaderNodeNewGeometry');L.new(g_.outputs['Position'],no.inputs['Vector']);mm=N(PR,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1;rr_=N(PR,'ShaderNodeValToRGB');rr_.color_ramp.elements[0].position=.3;rr_.color_ramp.elements[1].position=.7;rr_.color_ramp.elements[0].color=(.45,.48,.42,1);rr_.color_ramp.elements[1].color=(1.25,1.2,1.1,1);L.new(no.outputs[0],rr_.inputs[0]);L.new(at.outputs[0],mm.inputs[6]);L.new(rr_.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(PR,'ShaderNodeBump',Strength=.8,Distance=.5);L.new(no.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
T_=sol(hs,PR,3,1500,460,560,.9)
G1,G2=Vector((.105,.24,.035)),Vector((.21,.34,.06));FL=[Vector(c_) for c_ in((.78,.10,.20),(.90,.52,.05),(.42,.16,.66),(.86,.32,.52),(.88,.80,.70),(.72,.05,.06))]
me=T_.data;cl_=me.color_attributes.new('c','FLOAT_COLOR','POINT');B_=[]
for v in me.vertices:
    x,y,z=v.co;q=noise.noise(Vector((x/45,y/45,5)))*.5+.5;c_=G1.lerp(G2,min(1,max(0,q*1.3)))
    ch=noise.cell(Vector((x/62+.2*math.sin(y/50),y/95,2)));nr=v.normal.z
    if y>85 and ch>.05 and abs(x-riv(y))>13+y*.03 and nr>.86 and z<30: # champs en rangs
        u=(x*.9+y*.35)/(2.6 if y<260 else 7);s_=u-math.floor(u);ix=int(abs(math.floor((x*.9+y*.35)/21)+int(ch*40)))%6;k=(1 if s_<.72 else .12)*(.92);c_=c_.lerp(FL[ix],k)
    if abs(x-riv(y))<9+y*.028 and y>60:c_=Vector((.30,.26,.15)).lerp(c_,min(1,max(0,(z-ZE-.4)/1.6)))
    B_+=[c_.x,c_.y,c_.z,1]
cl_.data.foreach_set('color',B_)
EAU=bruite('eau',(.010,.05,.07),(.02,.09,.10),.05,.05,.05,.15);EAU.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.4
put(mk([(-900,60,ZE),(900,60,ZE),(900,1500,ZE),(-900,1500,ZE)],[(0,1,2,3)],EAU))
# montagnes enneigees
MT=roc_mat('mont',(.045,.06,.11),(.14,.17,.25),.012,(.86,.90,.98),.52,.16,.8,12,40,330,1.)
def hm(x,y):
    e=min(1,max(0,(y-1500)/900));return -60+e*(430*crete(x/1250+3.1,y/1250,7,4)+90*noise.noise(Vector((x/500,y/500,0))))*(.55+.55*min(1,abs(x+120)/900))
grille(hm,MT,-2600,2600,1500,3400,560,260)
# moulin
PI=bruite('pierre',(.50,.44,.36),(.80,.75,.66),.55,.9,.9,.12,(1,1,2.2));BO=bruite('bois',(.075,.038,.018),(.23,.125,.06),1.6,.8,.6,.06,(1,1,.25));TU=bruite('tuile',(.10,.20,.34),(.17,.33,.50),1.1,.7,.9,.15,(1,1,4));TR=bruite('tuiler',(.40,.12,.06),(.62,.24,.12),1.4,.8,.9,.12,(1,1,4));BL=base('bl',(.86,.82,.74),.8);VI=base('vit',(.05,.08,.12),.08)
def maison(x,y,z,w,l,h,rz,mt):
    def f():
        boite((0,0,-3),(w,l,h+3),PI);e=.7;V=[(-w/2-e,-l/2-e,h-.5),(w/2+e,-l/2-e,h-.5),(w/2+e,l/2+e,h-.5),(-w/2-e,l/2+e,h-.5),(0,-l/2-e,h+w*.62),(0,l/2+e,h+w*.62)];put(mk(V,[(0,4,5,3),(1,2,5,4),(3,2,1,0)],mt));put(mk([(-w/2,-l/2,h-.6),(w/2,-l/2,h-.6),(0,-l/2,h+w*.55),(-w/2,l/2,h-.6),(w/2,l/2,h-.6),(0,l/2,h+w*.55)],[(0,1,2),(5,4,3)],BL))
        boite((w*.25,l*.2,h),(1,1,w*.72),PI)
        for i in(-1,1):boite((i*w*.24,-l/2,h*.42),(1.1,.2,1.5),VI);boite((i*w*.24,-l/2-.08,h*.36),(1.5,.3,.25),BO)
        boite((0,-l/2,0),(1.4,.25,2.5),BO)
        for i in(-1,0,1):
            for s in(-1,1):boite((s*w/2,i*l*.3,h*.42),(.2,1.1,1.5),VI)
    put(groupe(f),(x,y,z),(0,0,rz))
def moulin(x,y,z,s,th):
    H=58;pr=[(15.5,-6),(15,0),(13.4,9),(11.9,20),(10.7,32),(9.8,44),(9.2,H-4),(9.6,H-3.4),(9.6,H-2)];rad=lambda h:float(np.interp(h,[p[1] for p in pr],[p[0] for p in pr]))
    def f():
        tourne(pr,PI,n=96);tourne([(10.6,H-2.4),(11,H-1.6),(10.4,H+2),(8.8,H+6.5),(5.8,H+10.5),(2.2,H+12.8),(.5,H+13.6),(.35,H+16),(.02,H+16.2)],TU,n=72);tourne([(.9,H+13.4),(.9,H+14.2),(.05,H+14.6)],BL,n=20)
        for h,e in((20,5.2),(41,3.2)): # galeries
            r=rad(h);tourne([(r*.9,h-.8),(r+e,h-.45),(r+e,h),(r*.9,h)],BO,n=72,sm=False);n=int((r+e)*2.6)
            for k in range(n):
                a=2*math.pi*k/n;q=Vector((math.cos(a)*(r+e-.2),math.sin(a)*(r+e-.2),h));barre(q,q+Vector((0,0,1.7)),.11,BL)
                if k%2==0:barre(q-Vector((0,0,.4)),Vector((math.cos(a)*rad(h-5),math.sin(a)*rad(h-5),h-5.5)),.20,BO)
            tourne([(r+e-.05,h+1.55),(r+e-.05,h+1.8),(r+e-.4,h+1.8),(r+e-.4,h+1.55)],BL,n=72,sm=False)
        for h in(4,12.5,25,33,47): # fenetres
            m_=9 if h<30 else 7
            for k in range(m_):
                a=2*math.pi*(k+.5*(int(h)%2))/m_;r=rad(h+1.2);u=Vector((math.cos(a),math.sin(a),0));boite(u*(r-.1)+Vector((0,0,h)),(.7,1.5,2.7),VI,a);boite(u*(r)+Vector((0,0,h-.35)),(1.1,2.3,.35),BO,a);boite(u*r+Vector((0,0,h+2.6)),(1.0,2.2,.35),BO,a);t=Vector((-u.y,u.x,0))
                for q in(-1.25,1.25):boite(u*(r+.05)+t*q+Vector((0,0,h)),(.5,.85,2.7),TU,a)
        for a,l,w in((-2.4,13,9),(-.55,15,9)):pass
        barre((0,-7,H+2.5),(0,-15.3,H+2.5),1.0,BO,16);tourne([(1.6,0),(1.9,.8),(1.2,2.0),(.05,2.6)],BO,(0,0,0),20)
    o=put(groupe(f),(x,y,z),(0,0,th),s);h=Vector((x,y,z))+s*Vector((math.sin(th)*15.4,-math.cos(th)*15.4,H+2.5));return h
HU=[]
for (x,y,s,z),th in zip(MO,(-.42,.50,-.55,.25,.6,-.3,.4,-.5)):
    h=moulin(x,y,z,s,th);HU.append(px(h)+[round(math.cos(th+math.atan2(h.x,h.y))/math.cos(math.atan2(h.x,h.y)),3),round((h.z-8)/h.y*math.sin(th),3),s])
random.seed(8)
for mx,my,s,z in MO[:6]:
    for k in range(9 if my<500 else 6):
        a=random.uniform(2.9,6.5);r=random.uniform(23,40)*s;x=mx+math.cos(a)*r;y=my+math.sin(a)*r
        if abs(x-riv(y))>16:maison(x,y,hs(x,y)-.3,random.uniform(6.5,8.5),random.uniform(9,13),random.uniform(4.5,6.5),random.uniform(-.9,.9),random.choice((TR,TR,TU)))
# arbres : rose, blanc, vert tendre
FE=[feuil('a0',(.10,.24,.03),(.28,.46,.08)),feuil('a1',(.70,.26,.40),(.95,.58,.68)),feuil('a2',(.72,.66,.62),(.95,.90,.86)),feuil('a3',(.05,.16,.03),(.16,.32,.06))]
def arb(i):
    def f():tube(lis([(0,0,-1),(.2,0,2),(-.1,.2,4.5),(.2,0,7)],4),interp([.55,.38,.32,.15],13),BO,8)
    o=groupe(f);return o,couronne(4.6,6.5,5200,.62,FE[i])
AR=[arb(i) for i in(0,1,2,3,1,0)];n=0
def plante(x,y,s,i=None):
    t_,c_=AR[random.randrange(6) if i is None else i];z=hs(x,y);ro=random.uniform(0,6);put(t_,(x,y,z),(0,0,ro),s);put(c_,(x,y,z+4.2*s),(0,0,ro),s)
for _ in range(1500):
    y=95*(9.5)**random.random();x=random.uniform(-.75,.75)*y;z=hs(x,y);d=abs(x-riv(y))
    if d<17+y*.035 or (y<420 and d<48 and random.random()<.8) or any(math.hypot(x-a,y-b_)<24*s for a,b_,s,_z in MO):continue
    if d<30+y*.05 or noise.noise(Vector((x/60,y/60,30)))>.16:
        plante(x,y,random.uniform(.8,1.5)*(1+y/900));n+=1
# premier plan : touffes de fleurs et d'herbe
def fmat(nm,c_,tr=.35):return feuil(nm,tuple(v*.75 for v in c_),c_,tr)
HE=feuil('he',(.05,.15,.015),(.20,.36,.05),.45);CO=[fmat('c%d'%i,c_) for i,c_ in enumerate(((.95,.30,.42),(1.,.62,.08),(.52,.24,.85),(.98,.93,.86),(.90,.10,.10)))];JA=base('ja',(.95,.60,.05),.7)
def fleur(V,F,M,p,h,sd,ty,lean):
    b=len(V);q=p+Vector((lean.x,lean.y,h));s=Vector((1,0,0));w_=.012
    V+=[tuple(p-s*w_),tuple(p+s*w_),tuple(q+s*w_),tuple(q-s*w_)];F.append((b,b+1,b+2,b+3));M.append(0)
    up=(Vector((lean.x,lean.y,h*.8))+Vector((0,-.25,0))).normalized();u=up.orthogonal().normalized();v=up.cross(u)
    if ty<2: # tulipe / coupe
        n_=6
        for k in range(n_):
            a=k*2*math.pi/n_;d=u*math.cos(a)+v*math.sin(a);t=up.cross(d);b=len(V);R_=.055;V+=[tuple(q),tuple(q+d*R_+t*R_*.62+up*.06),tuple(q+d*R_*.8+up*.16),tuple(q+d*R_-t*R_*.62+up*.06)];F.append((b,b+1,b+2,b+3));M.append(1)
    else: # marguerite / anemone
        n_=9
        for k in range(n_):
            a=k*2*math.pi/n_;d=u*math.cos(a)+v*math.sin(a);t=up.cross(d);b=len(V);R_=.13;V+=[tuple(q),tuple(q+d*R_*.7+t*.036+up*.02),tuple(q+d*R_+up*.0),tuple(q+d*R_*.7-t*.036+up*.02)];F.append((b,b+1,b+2,b+3));M.append(1)
        b=len(V);V+=[tuple(q+(u*math.cos(k*1.047)+v*math.sin(k*1.047))*.036+up*.02) for k in range(6)];F.append(tuple(range(b,b+6)));M.append(2)
def touffe(i,nf,ty,col):
    random.seed(100+i);V=[];F=[];M=[]
    for _ in range(120):
        p=Vector((random.gauss(0,.33),random.gauss(0,.33),-.05));h=random.uniform(.22,.55);l=Vector((random.gauss(0,.14),random.gauss(0,.14),0));b=len(V);w_=random.uniform(.008,.016);a=random.uniform(0,3.14);s=Vector((math.cos(a),math.sin(a),0))*w_;m=p+l*.35+Vector((0,0,h*.6));V+=[tuple(p-s),tuple(p+s),tuple(m+s*.7),tuple(m-s*.7),tuple(p+l+Vector((0,0,h)))];F+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)];M+=[0,0]
    for _ in range(nf):fleur(V,F,M,Vector((random.gauss(0,.33),random.gauss(0,.33),0)),random.uniform(.40,.75),i,ty,Vector((random.gauss(0,.07),random.gauss(0,.07),0)))
    me=mk(V,F,HE);me.materials.append(col);me.materials.append(JA);me.polygons.foreach_set('material_index',M);return me
TO=[[touffe(j*4+k,(6 if j!=3 else 9) if j<5 else 0,(0,0,3,3,0,0)[j],CO[j%5]) for k in range(3)] for j in range(6)]
random.seed(4);f_=rayon();k=0
for _ in range(15000):
    y=5*(10.5)**(random.random()**.8);x=random.uniform(-.74,.74)*y;ye=min(46,max(11,21-1.25*x+7*noise.noise(Vector((x/9,0,4)))))
    if y>ye+3:continue
    q=noise.noise(Vector((x/3.5,y/5,11)))*2.2+noise.noise(Vector((x/1.2,y/1.6,3)));j=5 if q<-.35 else 3 if q<.0 else 0 if q<.28 else 5 if q<.5 else 2 if q<.85 else 1 if q<1.15 else 4
    if random.random()<.42:j=random.choice((5,5,5,3,2))
    put(random.choice(TO[j]),(x,y,hs(x,y)-.02),(0,0,random.uniform(0,6)),random.uniform(.8,1.25)*(1+y/70));k+=1
print('arbres',n,'touffes',k)
soleil((.62,.45,-.50),4.6,(1,.86,.66),.01)
json.dump(HU,open('s9/moyeux.json','w'));print(HU)
rendre('s9',W0)
