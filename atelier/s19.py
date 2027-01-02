import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src'):exec(open(_f).read())
import json
MASK=W0[:];W0=[q for q in W0 if q!='masque']
# Collines de the en spirale sous la pluie fine : je suis a l'etage de la maison d'un potier ; dehors sa cour mouillee, le long four qui grimpe la pente, puis les collines enroulees comme des coquilles et le volcan endormi
CAMZ=11.;SH=-.070;FOV=60;cam.shift_y=SH;cam.angle=math.radians(FOV);co.location=(0,0,CAMZ);ZV=-22.
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
nz=lambda x,y,e,s=0:noise.noise(Vector((x/e,y/e,s)))
TAU=2*math.pi;t0=time.time()
nt=w.node_tree;L=nt.links;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements
for p_,c_ in((.0,(.80,.82,.74)),(.10,(.84,.86,.78)),(.35,(.62,.72,.73)),(1.,(.46,.58,.62))):
    q=e[0] if p_==0 else (e[1] if p_==1. else e.new(p_));q.color=(*c_,1)
L.new(sp.outputs[2],rp.inputs[0]);L.new(rp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.80
# ---------- matieres (tout est mouille)
def mou(m,r_):m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=r_;return m
TU=[mou(bruite('tui%d'%i,a,b_,1.6,.3,.5,.03),.28) for i,(a,b_) in enumerate((((.035,.055,.070),(.10,.135,.155)),((.050,.070,.075),(.14,.17,.175)),((.045,.060,.045),(.11,.145,.095))))]
BO=teinte(mou(bruite('bois',(.060,.034,.020),(.19,.110,.060),2.4,.5,.6,.04),.45),.48,.52,.75,1.2);BC=bruite('boisc',(.20,.12,.065),(.38,.25,.14),3,.5,.4,.03);NOI=base('noir',(.018,.014,.012),.6)
CR=[bruite('cre%d'%i,a,b_,.9,.8,.5,.03) for i,(a,b_) in enumerate((((.46,.39,.29),(.68,.60,.47)),((.40,.27,.15),(.58,.42,.26)),((.50,.47,.42),(.72,.69,.62))))]
F1=base('f1',(.9,.65,.35),.5,(1,.58,.24),1.35);F0=base('f0',(.30,.28,.24),.5);LA=base('la',(1,.7,.35),.5,(1,.50,.18),5);BRA=base('braise',(1,.4,.1),.5,(1,.30,.06),6)
PI=teinte(mou(bruite('pierre',(.085,.090,.088),(.27,.275,.26),1.5,.4,.8,.05),.30),.48,.52,.7,1.2);ARG=roc_mat('argil',(.22,.105,.055),(.42,.235,.135),.9,(.085,.115,.035),.62,.5,.8,.08)
CER=[mou(bruite('cer%d'%i,a,b_,2.5,.2,.15,.01),r_) for i,(a,b_,r_) in enumerate((((.16,.30,.24),(.32,.47,.39),.12),((.28,.13,.055),(.50,.27,.12),.22),((.030,.055,.10),(.07,.13,.22),.10),((.54,.50,.42),(.74,.70,.60),.18),((.20,.070,.035),(.36,.14,.07),.25)))]
THE=[feuil('fl0',(.065,.155,.028),(.215,.370,.065),.35),feuil('fl1',(.100,.200,.030),(.320,.460,.090),.38),feuil('fl2',(.050,.120,.030),(.155,.275,.065),.3)];BAM=[feuil('fl3',(.07,.15,.03),(.24,.35,.085),.45),feuil('fl4',(.13,.18,.03),(.36,.40,.10),.45)];ARB=[feuil('fl5',(.030,.075,.030),(.095,.170,.055),.35),feuil('fl6',(.055,.095,.025),(.16,.22,.060),.35)];KAK=[feuil('fl7',(.16,.15,.025),(.40,.30,.05),.4),feuil('fl8',(.34,.13,.02),(.60,.27,.04),.4)];TRO=bruite('tro',(.045,.036,.030),(.15,.12,.095),2.6,.7,.8,.05,(1,1,.3));CAN=bruite('canne',(.13,.19,.05),(.30,.36,.12),1.2,.4,.2,.02);ORA=base('ora',(.80,.24,.03),.3);ROU=base('etr',(.52,.055,.035),.45);COR=bruite('corde',(.25,.18,.10),(.45,.35,.22),6,.8,.3,.01);VER=base('vert',(.10,.22,.05),.5)
EAU=mou(bruite('eau',(.018,.032,.028),(.030,.050,.042),.2,.03,.0,.01),.03)
def colo(nm,ech=1.2,bu=.6,di=.08,ro=.75):
    m=bruite(nm,(.55,.55,.55),(1.25,1.25,1.25),ech,ro,bu,di);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;vc=N(m,'ShaderNodeVertexColor');vc.layer_name='c';mm=N(m,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1;L.new(src,mm.inputs[6]);L.new(vc.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);return m
COL=colo('colline')
def npgrid(V,C,nx,ny,m,boucle=False): # V (ny,nx,3)
    me=bpy.data.meshes.new('n');i=np.arange(nx-1) if not boucle else np.arange(nx);j=np.arange(ny-1);J_,I_=np.meshgrid(j,i,indexing='ij');I2=(I_+1)%nx;f=np.stack([J_*nx+I_,J_*nx+I2,(J_+1)*nx+I2,(J_+1)*nx+I_],-1).reshape(-1,4)
    me.vertices.add(nx*ny);me.vertices.foreach_set('co',V.reshape(-1).astype('f4'));me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i4'));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(f),4,'i4'));me.materials.append(m);me.update();me.polygons.foreach_set('use_smooth',[True]*len(f))
    if C is not None:
        a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([C,np.ones(C.shape[:2]+(1,))],-1).astype('f4').ravel())
    return me
# bruit vectorise
_R=np.random.default_rng(5);_G=_R.random((512,512)).astype('f4')
def vn(x,y):
    i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);g=lambda a,b:_G[b%512,a%512];return ((g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v)*2-1
def fb_(x,y,o=4):
    s=0;a=.55
    for k in range(o):s=s+a*vn(x*2**k+17*k,y*2**k+31*k);a*=.5
    return s
SSS=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
g_=groupe;LP=[]
def sph(p,s,m,seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
# ---------- toits de tuiles rondes, releves aux angles
def tuiles(W_,y0,y1,z,h,e=.9,ey=.7,sd=0,pas=.30,m=None,rel=.35,det=True):
    L_=W_/2+e;ya,yb=y0-ey,y1+ey;M=TU[sd%3] if m is None else m
    def P(u,y):t=abs(2*(y-ya)/(yb-ya)-1);return Vector((L_*u,y,z+h*max(0,1-u)**1.28-.42*(u-.0)*.5+rel*(u**3)*(.35+t**4)+.22*t**3*(1-u)))
    nr=max(3,int(math.hypot(L_,h)/.42))
    for s in(-1,1):
        V=[];F=[];n=int((yb-ya)/pas)
        for r in range(nr): # rangs de tuiles plates
            for q,(u,dz) in enumerate(((r/nr,.0),((r+1.08)/nr,.05))):
                for k in range(n+1):y=ya+(yb-ya)*k/n;p=P(min(1.02,u),y);V.append((s*p.x,y,p.z+dz))
            b=2*r*(n+1);F+=[(b+k,b+k+1,b+n+1+k+1,b+n+1+k) for k in range(n)]
        put(mk(V,F,M));V=[];F=[];q=6
        for k in range(n+1): # couvre-joints ronds
            y=ya+(yb-ya)*k/n;b0=len(V)
            for r in range(nr):
                for u,ra in((r/nr,.075),((r+.97)/nr,.098)):
                    p=P(min(1.02,u),y)
                    for a in range(q):g=math.pi*a/(q-1);V.append((s*p.x,y+math.cos(g)*ra,p.z+math.sin(g)*ra*1.05+.02))
            F+=[(b0+i*q+a,b0+i*q+a+1,b0+(i+1)*q+a+1,b0+(i+1)*q+a) for i in range(2*nr-1) for a in range(q-1)]
            if det:p=P(1.02,y);V2=len(V);V+=[(s*(p.x+.02),y+math.cos(a_)*.11,p.z+.05+math.sin(a_)*.11) for a_ in np.linspace(0,TAU,9)[:-1]];F.append(tuple(range(V2,V2+8)))
        put(mk(V,F,M,True));V=[] # sous-face
        for y in np.linspace(ya,yb,13):
            for u in np.linspace(0,1,7):p=P(u,y);V.append((s*p.x,y,p.z-.13))
        put(mk(V,[(j*7+i,j*7+i+1,(j+1)*7+i+1,(j+1)*7+i) for j in range(12) for i in range(6)],BO))
        for y in(ya,yb):
            T=[P(u,y) for u in np.linspace(0,1,9)];V=[];[V.extend([(s*p.x,y-.06,p.z-.30),(s*p.x,y-.06,p.z+.05),(s*p.x,y+.06,p.z+.05),(s*p.x,y+.06,p.z-.30)]) for p in T];put(mk(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(8) for j in range(4)],BO))
        if det:
            for y in np.arange(ya+.25,yb,.55):a=P(.55,y);b_=P(.99,y);barre((s*a.x,y,a.z-.19),(s*b_.x,y,b_.z-.19),.055,BC,4)
    Y=np.linspace(ya-.1,yb+.1,15)
    for k,(rr,zz) in enumerate(((.17,.06),(.14,.20),(.12,.33))):tube([Vector((0,y,P(0,min(yb,max(ya,y))).z+zz)) for y in Y],[rr]*15,TU[(sd+k%2)%3] if m is None else m,8)
    for y,sg in((ya-.1,-1),(yb+.1,1)):p=P(0,ya);tourne([(.05,0),(.24,.05),(.26,.36),(.14,.55),(.05,.72)],M,(0,y,p.z+.02),10)
    return P
def claire(w,h,lum,nx=4,nz_=5): # fenetre de papier a claire-voie
    boite((0,-.02,0),(w,.06,h),lum)
    for k in range(nx+1):boite((-w/2+k*w/nx,-.06,0),(.035 if 0<k<nx else .10,.05,h),BO)
    for k in range(nz_+1):boite((0,-.065,k*h/nz_-.02),(w+.1,.05,.035 if 0<k<nz_ else .10),BO)
WI=[g_(lambda:claire(1.7,1.5,F1)),g_(lambda:claire(1.7,1.5,F0)),g_(lambda:claire(1.1,1.1,F1,3,3)),g_(lambda:claire(1.0,2.1,F1,2,5)),g_(lambda:claire(1.0,2.1,F0,2,5))]
def lant(p,s=1.):p=Vector(p);tourne([(.05,0),(.17,.05),(.22,.20),(.17,.36),(.05,.42)],LA,p,10,s);barre(p+Vector((0,0,.42*s)),p+Vector((0,0,.75*s)),.012,NOI,4)
def maison(i,W_,d,h,hr,cr,det=True,vera=True):
    random.seed(300+i)
    def f():
        boite((0,0,-5),(W_+.5,d+.5,5.3),PI);boite((0,0,.3),(W_,d,h-.3),cr)
        for s in range(4):
            a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));o=(d if s%2==0 else W_)/2;l=W_ if s%2==0 else d;n=max(2,int(l/2.1))
            for k in range(n+1):boite(nn*o+t*(k/n-.5)*(l-.12)+Vector((0,0,.2)),(.17,.14,h-.2),BO,a)
            for z in(.25,1.05,h-.35):boite(nn*o+Vector((0,0,z)),(l+.1,.12,.15),BO,a)
            for k in range(n):
                u=((k+.5)/n-.5)*l;r=random.random()
                if r<.72:put(WI[0 if r<.42 else 1] if h>2.9 and l/n>1.9 else WI[2],nn*(o+.04)+t*u+Vector((0,0,1.25)),(0,0,a),min(1,(l/n-.3)/1.7) if l/n>1.9 else .9)
                elif r<.9:put(WI[3 if r<.82 else 4],nn*(o+.04)+t*u+Vector((0,0,.35)),(0,0,a),.95)
        for y in(-d/2,d/2):put(mk([(-W_/2,y,h-.1),(W_/2,y,h-.1),(W_*.16,y,h+hr*.74),(-W_*.16,y,h+hr*.74)],[(0,1,2,3)],cr));boite((0,y,h+.2),(.16,.16,hr*.7),BO);boite((0,y,h+hr*.30),(W_*.55,.14,.14),BO)
        tuiles(W_,-d/2,d/2,h,hr,1.0,.8,i,.30 if det else .6,None,.38,det)
        if vera:
            boite((0,-d/2-.75,.1),(W_+.4,1.5,.16),BC)
            for k in range(5):barre((-W_/2+k*W_/4,-d/2-1.4,-.6),(-W_/2+k*W_/4,-d/2-1.4,1.0),.055,BO,5)
            boite((0,-d/2-1.4,.95),(W_+.3,.07,.07),BO);lant((-W_*.30,-d/2-1.0,h-.95));lant((W_*.30,-d/2-1.0,h-.95))
    return g_(f)
MA=[maison(0,6.4,8.4,3.3,2.7,CR[0]),maison(1,5.4,6.6,3.,2.4,CR[1]),maison(2,4.6,5.6,2.8,2.1,CR[2]),maison(3,7.4,5.6,3.,2.5,CR[0])]
def pavillon(r,h,n=6,et=1): # kiosque a the : toit conique releve
    def f():
        z=0
        for q in range(et):
            rr=r*(1-.24*q);tourne([(0,.0),(rr*1.06,0),(rr*1.06,.25),(0,.25)],PI if q==0 else BC,(0,0,z),n,1,False)
            for k in range(n):a=(k+.5)*TAU/n;barre((math.cos(a)*rr*.86,math.sin(a)*rr*.86,z),(math.cos(a)*rr*.86,math.sin(a)*rr*.86,z+h),.10*r/2.4,ROU if et>1 else BO,7)
            tourne([(rr*.62,.25),(rr*.62,h)],F1 if et>1 else BC,(0,0,z),n,1,False) if et>1 else None
            for zz in(1.,):
                for k in range(n):
                    if k!=n//2:a,b_=(k+.5)*TAU/n,(k+1.5)*TAU/n;barre((math.cos(a)*rr*.86,math.sin(a)*rr*.86,z+zz),(math.cos(b_)*rr*.86,math.sin(b_)*rr*.86,z+zz),.05,BO,5)
            V=[];F=[];M=9;K=n*8;hr=r*(.95 if q==et-1 else .42);ri=.06 if q==et-1 else .55
            for j in range(M+1):
                t=j/M
                for k in range(K):g=(k/8+.5)*TAU/n;an=abs(((k/8)%1)*1.);co_=math.cos(math.pi/n)/math.cos(((k/8)%1-.5)*TAU/n);c_=abs((k/8)%1-.5)*2;R_=rr*1.5*(ri+(1-ri)*t)*(co_*1.06);V.append((R_*math.cos(g),R_*math.sin(g),z+h+hr*(1-t)**1.5+.30*r/2.4*t**3*c_**3))
            F=[(j*K+k,(j+1)*K+k,(j+1)*K+(k+1)%K,j*K+(k+1)%K) for j in range(M) for k in range(K)];put(mk(V,F,TU[(n+q)%3],True))
            for k in range(n):g=(k+.5)*TAU/n;tube([Vector((rr*1.5*(ri+(1-ri)*t)*1.06*math.cos(g),rr*1.5*(ri+(1-ri)*t)*1.06*math.sin(g),z+h+hr*(1-t)**1.5+.30*r/2.4*t**3+.05)) for t in np.linspace(0,1,8)],[.09*r/2.4]*8,TU[1],6)
            for k in range(0,n,2):g=(k+.5)*TAU/n;lant((rr*1.45*math.cos(g),rr*1.45*math.sin(g),z+h-.55),1.2)
            z+=h+hr*.9
        tourne([(.10,0),(.22,.12),(.10,.3),(.16,.5),(.02,.9)],CER[4],(0,0,z-hr*.9+hr-.05),10,r/2.4)
    return g_(f)
PV=[pavillon(2.3,2.5),pavillon(3.,3.,8,3),pavillon(1.9,2.3,4)]
print('maisons',round(time.time()-t0),flush=True)
# ---------- vegetation
COU=[couronne(1.,.75,1500,.15,f_) for f_ in(THE[0],THE[2],ARB[0],ARB[1],KAK[0],KAK[1])]
def haie(i,l,n,lf,f_): # troncon de haie de the, dessus taille rond ; le long de x
    random.seed(40+i);V=[];F=[]
    for _ in range(n):
        x=random.uniform(-l/2,l/2);a=random.uniform(-.15,math.pi+.15);b=.55*(1+.16*math.sin(x*4.2+i)+.08*math.sin(x*9+i));d=Vector((random.gauss(0,.35),math.cos(a),math.sin(a)+.25)).normalized();feuille(V,F,Vector((x,math.cos(a)*b*1.05,.10+max(0,math.sin(a))*b*1.35+random.uniform(-.06,.03))),(d+rv()*.5).normalized(),Vector((0,0,1)),lf*random.uniform(.7,1.3),lf*.3)
    return mk(V,F,f_)
HP_=[haie(i,2.1,1100,.14,THE[i%3]) for i in range(4)];HL=[haie(4+i,3.4,330,.34,THE[i%3]) for i in range(6)]
def arbre(i,h,ks,nb=15,ron=.17): # tronc, charpentieres, nuages de feuilles
    random.seed(60+i)
    def f():
        P=[Vector((.06*h*math.sin(t*3+i),.05*h*math.sin(t*4+i),h*.72*t)) for t in np.linspace(0,1,10)];tube(P,[.030*h*(1-.72*t)+.04*(t<.05) for t in np.linspace(0,1,10)],TRO,10,.2)
        for j in range(nb):
            a=j*2.4+random.uniform(-.3,.3);u=.38+.62*j/(nb-1);p=P[min(9,int(u*9))];l=h*(.36*(1-u)**.6+.10)*random.uniform(.85,1.15);q=p+Vector((math.cos(a)*l,math.sin(a)*l,l*.45));tube([p,p.lerp(q,.5)+Vector((0,0,.06*h*(1-u))),q],[.011*h,.007*h,.004*h],TRO,6);put(COU[random.choice(ks)],q-Vector((0,0,.03*h)),(random.uniform(-.2,.2),random.uniform(-.2,.2),j),(h*random.uniform(.9,1.2)*ron,h*random.uniform(.9,1.2)*ron,h*.11))
        put(COU[ks[0]],P[-1]-Vector((0,0,.02*h)),(0,0,2),(h*.19,h*.19,h*.15))
    return g_(f)
AP=[arbre(0,9,(2,3)),arbre(1,7.5,(3,2)),arbre(2,11,(2,2,3))]
def loin_(i,h,f_):
    random.seed(90+i);c_=couronne(h*.32,h*.5,420,h*.10,f_);d_=couronne(h*.36,h*.3,240,h*.10,f_)
    return g_(lambda:(put(c_,(0,0,h*.34)),put(d_,(0,0,h*.2)),barre((0,0,-1),(0,0,h*.5),h*.022,TRO,5)))
AL=[loin_(i,h,f_) for i,(h,f_) in enumerate(((9,ARB[0]),(7,ARB[1]),(10,ARB[0]),(6,THE[2]),(7,KAK[0])))]
def kaki():
    random.seed(7);h=6.4
    P=[Vector((.5*math.sin(t*2.6),.3*math.sin(t*4),h*.6*t)) for t in np.linspace(0,1,10)];tube(P,[.17*(1-.6*t) for t in np.linspace(0,1,10)],TRO,10,.2)
    for j in range(17):
        a=j*2.4+random.uniform(-.3,.3);u=.35+.65*j/16;p=P[min(9,int(u*9))];l=h*(.40*(1-u)**.5+.12)*random.uniform(.8,1.15);q=p+Vector((math.cos(a)*l,math.sin(a)*l,l*.55));m_=p.lerp(q,.5)+Vector((0,0,.25));tube([p,m_,q],[.05,.035,.015],TRO,6)
        for _ in range(3):o=q+rv()*.35;put(COU[random.choice((4,4,5))],o-Vector((0,0,.2)),(random.uniform(-.4,.4),0,j),random.uniform(.35,.6))
        for _ in range(7):o=p.lerp(q,random.uniform(.45,1.1))+rv()*.42;sph(o,(.115,.115,.095),ORA,10)
KA=g_(kaki)
def bambou(i,n,h):
    random.seed(20+i);V=[];F=[];FE=[[],[]]
    def f():
        for k in range(n):
            a=random.uniform(0,TAU);r=random.random()**.5*1.5;b=Vector((math.cos(a)*r,math.sin(a)*r,0));H_=h*random.uniform(.7,1.05);d=Vector((math.cos(a)*.35+random.gauss(0,.12),math.sin(a)*.35+random.gauss(0,.12),0));P=[b+d*(t**2.4)*H_*.34+Vector((0,0,H_*t*(1-.10*t*t))) for t in np.linspace(0,1,20)];tube(P,[(.055-.040*t/19)*(1.12 if t%2 else 1.) for t in range(20)],CAN,6,0,False)
            for j in range(6,20):
                for _ in range(3):
                    q=P[j].lerp(P[min(19,j+1)],random.random());e_=rv(.1);e_.z*=.5;l=random.uniform(.5,1.15);g=q+e_*l;VF=FE[random.random()<.3]
                    barre(q,g,.008,CAN,3)
                    for _ in range(15):o=q.lerp(g,random.uniform(.25,1.05));V,F=VF if VF else (VF.extend([[],[]]) or VF);feuille(V,F,o,(e_*.6+rv()*.7+Vector((0,0,-.55))).normalized(),Vector((.1,0,1)),random.uniform(.24,.40),.028)
        for z,VF in enumerate(FE):
            if VF:put(mk(VF[0],VF[1],BAM[z]))
    return g_(f)
BB=[bambou(0,15,10.5),bambou(1,12,8.5),bambou(2,11,11.5)]
print('plantes',round(time.time()-t0),flush=True)
# ---------- collines en coquille : terrasse unique qui monte en spirale
NH=0
def colline(cx,cy,R_,H_,step,rt,pw=1.15,sd=0,f0=(.30,),proche=False,z0=ZV,haies=True,amp=.10,nr=None,sens=1):
    global NH
    rn=lambda th:1+amp*(np.sin(2*th+sd)+.6*np.sin(3*th+2*sd)+.35*np.sin(5*th+sd*3))
    def ba(r,th):r=r/rn(th);return H_*np.clip(1-(r-rt)/(R_-rt),0,None)**pw-np.maximum(0,r-R_)*.35
    nr_=nr or int((R_-rt)*1.25/max(.16,step/H_*(R_-rt)/16));nt_=540;r=np.concatenate([np.linspace(0,rt*.98,6),np.linspace(rt,R_*1.12,nr_)]);th=np.linspace(0,TAU,nt_,endpoint=False);RR,TH=np.meshgrid(r,th,indexing='ij');RQ=RR*rn(TH);B=ba(RQ,TH);t=B/step+sens*TH/TAU;k=np.floor(t);f=t-k;g=SSS(.70,1.,f);Z=step*(k+g)-sens*step*TH/TAU;bl=SSS(rt*1.0,rt*1.06,RR);Z=np.where(RR<rt,H_,Z*bl+H_*(1-bl));X=cx+RQ*np.cos(TH);Y=cy+RQ*np.sin(TH)
    n1=fb_(X*.5,Y*.5);n2=fb_(X*2.,Y*2.);Z=Z+.16*n1+.06*n2;X=X+.25*n2*g*np.cos(TH);Y=Y+.25*n2*g*np.sin(TH)
    her=np.array([.090,.150,.040]);ter=np.array([.170,.110,.060]);roc=np.array([.095,.105,.070]);mu=(SSS(.72,.80,f)*(1-SSS(.96,1.,f)))[...,None];C=ter*(1-SSS(-.1,.25,n1))[...,None]+her*SSS(-.1,.25,n1)[...,None];C=C*(1-mu)+(roc*(1-SSS(-.45,.05,n2))[...,None]+her*.8*SSS(-.45,.05,n2)[...,None])*mu;C=np.where((RR<rt)[...,None],her*1.2,C)
    V=np.stack([X,Y,Z+z0],-1);put(npgrid(V,C,nt_,len(r),COL,True))
    Q=[]
    def pt(Th,ff): # point de la spirale (angle deroule)
        b=H_-step*(1-ff)-step*Th/TAU
        if b<=0:return None
        th_=(sens*-1*Th)%TAU if 0 else None
        return b
    # la terrasse : t=k+f, base=step*(k+f-s*th/TAU) ; th deroule
    for ff in f0:
        for kk in range(-1,int(H_/step)+2):
            tt=0.
            while tt<TAU:
                b=step*(kk+ff-sens*tt/TAU);rn_=float(rn(np.float64(tt)))
                if not(.35<b<H_*.985):tt+=.05;continue
                r_=(rt+(R_-rt)*(1-(b/H_)**(1/pw)))*rn_;l=2.1 if proche else 3.4;dth=l*.97/r_;x,y_=cx+r_*math.cos(tt),cy+r_*math.sin(tt);z=step*kk-sens*step*tt/TAU+z0
                fac=-(math.cos(tt)*(x)+math.sin(tt)*(y_))/math.hypot(x,y_)
                if fac>-.30:
                    Q.append((x,y_,z,tt,fac))
                    if haies and nz(x,y_,9,sd)>-.33 and abs(x)<y_*.68+6:put(random.choice(HP_ if proche else HL),(x,y_,z-.05),(0,0,tt+math.pi/2),(1,random.uniform(.9,1.1),random.uniform(.8,1.1)) if proche else (1,random.uniform(1.25,1.6),random.uniform(1.25,1.7)));NH+=1
                tt+=dth
    return Q
random.seed(19)
G=(-70,338,60,76) # la grande coquille
QG=colline(G[0],G[1],G[2],G[3],5.6,7.5,1.22,1.,(.20,.50),amp=.085)
QA=colline(64,165,46,34,3.3,7.,1.2,2.2,(.20,.50),sens=-1)
QB=colline(-98,196,44,27,3.2,8.,1.25,4.,(.20,.50))
QC=colline(18,262,40,21,3.1,6.,1.25,5.2,(.22,.50),sens=-1)
QD=colline(118,300,58,58,4.6,7.,1.05,.7,(.25,.50))
QE=colline(-170,330,62,50,4.4,8.,1.1,3.,(.25,.50),sens=-1);QF=colline(40,410,60,46,4.4,8.,1.1,6.,(.3,));QH=colline(210,440,80,92,6.5,8.,1.,2.,(.3,),sens=-1);QI=colline(-30,128,27,10,2.5,5.,1.3,.4,(.20,.50),True)
print('collines, haies',NH,round(time.time()-t0),flush=True)
# ---------- fond de vallee : rizieres en courbes de niveau, riviere
nx,ny=640,420;gx=np.linspace(-290,290,nx);gy=85+(520-85)*np.linspace(0,1,ny)**1.25;X,Y=np.meshgrid(gx,gy);RIV=18+26*np.sin(Y/62.)+10*np.sin(Y/27.+1);dr=np.abs(X-RIV);n=fb_(X/70+3,Y/70,3)*5.2+4.2*SSS(8,110,dr)+fb_(X/22,Y/22+9,2)*.8;st=.9;t=n/st;k=np.floor(t);f=t-k;lev=k*st;rim=SSS(.80,.88,f)*(1-SSS(.93,1.,f));Z=ZV+lev+SSS(.90,1.,f)*st+rim*.32-.25*(1-SSS(.72,.82,f));riv=1-SSS(5.,8.,dr);Z=Z*(1-riv)+(ZV-2.6)*riv+0*Z;Z=np.where(Y>470,Z,Z)
her=np.array([.090,.165,.042]);ter=np.array([.15,.095,.055]);C=her+(ter-her)*(SSS(-.2,.3,fb_(X/5,Y/5))*.7)[...,None];ri=SSS(-.05,.2,fb_(X/48+40,Y/48+7,2))[...,None]*(1-SSS(.72,.80,f))[...,None];C=C*(1-ri)+np.array([.15,.27,.05])*ri;put(npgrid(np.stack([X,Y,Z],-1),C,nx,ny,COL))
Wz=np.where((f<.9)&(riv<.02),ZV+lev-.10,-60.);me=npgrid(np.stack([X,Y,Wz],-1),None,nx,ny,EAU)
import bmesh
bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[q for q in bm.faces if max(v.co.z for v in q.verts)-min(v.co.z for v in q.verts)>.02 or q.verts[0].co.z<-50],context='FACES');bm.to_mesh(me);bm.free();put(me)
put(mk([(-90,85,ZV-1.1),(110,85,ZV-1.1),(110,520,ZV-1.1),(-90,520,ZV-1.1)],[(0,1,2,3)],EAU))
def hv(x,y):i=min(nx-1,max(0,int(round((x+290)/580*(nx-1)))));j=min(ny-1,max(0,int(np.searchsorted(gy,y))));return float(Z[j,i])
# ---------- la grande coquille habitee
random.seed(3);OCC=[]
def libre(x,y,d):return all(math.hypot(x-a,y-b)>d for a,b in OCC)
def pente(Q,n,sc,dmin,mods,fmin=.25,dz=.0):
    c_=[q for q in Q if q[4]>fmin and q[2]>ZV+4];random.shuffle(c_);k=0
    for x,y,z,tt,fa in c_:
        if k>=n:break
        if not libre(x,y,dmin) :continue
        put(random.choice(mods),(x,y,z+dz),(0,0,tt+math.pi/2+random.uniform(-.15,.15)),sc*random.uniform(.9,1.1));OCC.append((x,y));k+=1
        LP.append(Vector((x,y,z+2.2))+Vector((math.cos(tt),math.sin(tt),0))*4.8*sc)
pente(QG,26,1.0,8.5,MA[1:],.30,.5);pente(QA,5,1.,13,MA,.35,.3);pente(QB,5,1.,13,MA,.35,.3);pente(QC,4,1.,13,MA[1:],.4,.3);pente(QD,7,1.05,13,MA,.3,.3);pente(QE,6,1.05,14,MA,.3,.3)
for (x,y,z),i,s in(((64,165,ZV+34),0,1.25),((-98,196,ZV+27),2,1.5),((118,300,ZV+58),1,1.1),((-170,330,ZV+50),0,1.5),((210,440,ZV+92),1,1.3)):put(PV[i],(x,y,z-.1),(0,0,.3),s);LP.append(Vector((x-1,y-5,z+2)));OCC.append((x,y))
for k in range(0,len(QG),3): # lanternes de la route en spirale
    x,y,z,tt,fa=QG[k]
    if fa>-.05 and k%2==0:x+=math.cos(tt)*1.6;y+=math.sin(tt)*1.6;barre((x,y,z-.5),(x,y,z+2.2),.06,BO,4);tourne([(.05,0),(.24,.08),(.26,.5),(.05,.62)],LA,(x,y,z+2.2),6)
for Q,n,ech_ in((QG,70,.55),(QA,26,.75),(QB,26,.75),(QC,22,.75),(QD,46,.9),(QE,46,.9),(QF,50,1.),(QH,60,1.1)):
    for _ in range(n):x,y,z,tt,fa=random.choice(Q);(put(random.choice(AL),(x,y,z-.2),(0,0,random.uniform(0,6)),ech_*random.uniform(.6,1.1)) if libre(x,y,4.5) else None)
# grand arbre du sommet, avec pagode a son pied
def geante():
    random.seed(12);P=lis([(0,0,-2),(.6,.3,5),(-.8,.2,11),(.5,0,17),(.2,.5,23)],5);tube(P,interp([3.,2.0,1.6,1.1,.5],len(P)),TRO,16,.35)
    for j in range(6):a=j*1.05;tube([Vector((0,0,1.5)),Vector((math.cos(a)*2.6,math.sin(a)*2.6,.3)),Vector((math.cos(a)*4.6,math.sin(a)*4.6,-1.6))],[1.0,.7,.25],TRO,8,.2)
    for j in range(20):
        a=j*2.4+random.uniform(-.2,.2);u=.34+.66*j/19;p=P[min(len(P)-1,int(u*(len(P)-1)))];l=13.5*(1-u)**.55*random.uniform(.8,1.1)+3.;q=p+Vector((math.cos(a)*l,math.sin(a)*l,l*.22));tube([p,p.lerp(q,.5)+Vector((0,0,1.)),q],[.5,.33,.14],TRO,7)
        for o,s in((q,1.),(p.lerp(q,.62)+Vector((random.uniform(-1.5,1.5),random.uniform(-1.5,1.5),1.)),.85)):put(CG[j%2],o,(random.uniform(-.1,.1),random.uniform(-.1,.1),j),(random.uniform(3.6,5.)*s,random.uniform(3.6,5.)*s,random.uniform(2.,2.9)*s))
CG=[couronne(1.,.8,1700,.115,f_) for f_ in(ARB[1],THE[2])];put(g_(geante),(G[0]+1,G[1]+1,ZV+G[3]-.5),(0,0,.4),.95);put(PV[1],(G[0]-6.2,G[1]-7.5,ZV+G[3]-4.2),(0,0,.2),1.05);LP.append(Vector((G[0]-6,G[1]-15,ZV+G[3]+1)))
for k in range(9):a=-2.7+k*.28;x,y=G[0]+9*math.cos(a),G[1]+9*math.sin(a);lant((x,y,ZV+G[3]+4+1.2*math.sin(k*2)),2.0)
# hameau et bosquets au fond de la vallee
for x,y,i,rz in((-14,182,0,.3),(-22,191,3,-.2),(-5,196,2,.5),(-38,232,1,.1),(58,232,0,-.5),(70,236,2,.2),(-118,128,0,.6),(92,118,1,-.5),(5,330,0,.2),(18,338,3,.1)):
    z=hv(x,y)+.5;put(MA[i],(x,y,z),(0,0,rz));OCC.append((x,y));LP.append(Vector((x+math.sin(rz)*6,y-math.cos(rz)*6,z+2)))
for _ in range(520):
    x,y=random.uniform(-.68,.68),random.uniform(95,500);x*=y
    if abs(x-(18+26*math.sin(y/62.)+10*math.sin(y/27.+1)))<9 or not libre(x,y,6.5) or nz(x,y,24,4)+random.uniform(-.25,.25)<.10:continue
    put(random.choice(AL),(x,y,hv(x,y)-.3),(0,0,random.uniform(0,6)),random.uniform(.6,1.1))
# pont courbe rouge sur la riviere
def pont():
    P=[Vector((-9+18*t,0,2.6*math.sin(math.pi*t))) for t in np.linspace(0,1,19)]
    for p,q in zip(P,P[1:]):put(mk([(p.x,-1.3,p.z),(q.x,-1.3,q.z),(q.x,1.3,q.z),(p.x,1.3,p.z),(p.x,-1.3,p.z-.2),(q.x,-1.3,q.z-.2)],[(0,1,2,3),(4,5,1,0)],BC))
    for s in(-1.3,1.3):
        tube([p+Vector((0,s,1.1)) for p in P],[.09]*19,ROU,6);tube([p+Vector((0,s,.55)) for p in P],[.05]*19,ROU,5);tube([p+Vector((0,s,-.1)) for p in P],[.16]*19,ROU,6)
        for p in P[::3]:barre(p+Vector((0,s,-.2)),p+Vector((0,s,1.35)),.10,ROU,6)
yb_=150;xb_=18+26*math.sin(yb_/62.)+10*math.sin(yb_/27.+1);put(g_(pont),(xb_,yb_,ZV+.5),(0,0,.12))
print('vallee',round(time.time()-t0),flush=True)
# ---------- la cour : sommet de notre colline
BX,BY,BR=1.,9.,37.
FQ=[(-4.6,30.2,1.7,1),(4.4,30.4,1.4,2),(-3.2,36.0,1.2,3),(-7.4,33.9,.9,4),(4.5,37.0,1.1,5),(-5.0,41.6,1.4,6),(-1.0,42.6,.8,8),(-1.9,28.0,.6,7)]
def zc0(x,y):return 5.6*ss(7.,21.,x)*ss(27,45,y)+.07*nz(x,y,4,1)+.03*nz(x,y,1.1,2)
def zc(x,y):
    z=zc0(x,y)
    for a,b_,r_,_ in FQ:
        d=math.hypot(x-a,(y-b_)/.62)/r_
        if d<1.5:z-=.13*(1-ss(.45,1.45,d+.35*nz(x,y,.9,a)))
    return z
def bordr(th):return BR*(1+.03*math.sin(3*th+1)+.02*math.sin(5*th))
nt_,nr_=620,300;th=np.linspace(0,math.pi,nt_);V=np.zeros((nr_,nt_,3));C=np.zeros((nr_,nt_,3))
for j in range(nr_):
    for i in range(nt_):
        r=bordr(th[i])*(.28+.72*j/(nr_-1));x,y=BX+r*math.cos(th[i]),BY+r*math.sin(th[i]);V[j,i]=(x,y,zc(x,y))
X,Y=V[...,0],V[...,1];a=SSS(-.15,.25,fb_(X/4.5,Y/4.5))[...,None];b=SSS(.05,.35,fb_(X/1.3+9,Y/1.3))[...,None];b=b*SSS(-.35,.15,fb_(X/.5,Y/.5))[...,None];gr_=(.72+.55*_R.random(X.shape))[...,None];C=(np.array([.105,.082,.060])*(1-a)+np.array([.205,.170,.130])*a)*gr_;C=C*(1-b*.8)+np.array([.060,.092,.030])*b*.8;q_=SSS(1.5,4.5,V[...,2])[...,None];C=C*(1-q_*.8)+np.array([.075,.125,.032])*q_*.8
COU_=colo('cour',2.4,.8,.05,.42);put(npgrid(V,C,nt_,nr_,COU_))
colline(BX,BY,BR+44,22,2.9,BR+1.2,1.05,0.,(.22,.5),True,ZV-.9,True,0.,120)
# dalles et flaques
def dalle(r,sd):return mk([(0,0,.055)]+[(math.cos(a)*r*(1+.15*math.sin(a*3+sd)),math.sin(a)*r*.78*(1+.15*math.cos(a*2+sd)),q) for q in(.045,-.1) for a in np.linspace(0,TAU,11)[:-1]],[(0,1+k,1+(k+1)%10) for k in range(10)]+[(1+k,11+k,11+(k+1)%10,1+(k+1)%10) for k in range(10)],PI)
DA=[dalle(r,i*2.1) for i,r in enumerate((.50,.62,.56,.45,.7))]
CHM=lis([(-2.,20,0),(-1.2,27,0),(1.0,33,0),(1.6,39,0),(.4,45.4,0)],12);random.seed(4)
for p in CHM:
    for _ in range(2):q=p+Vector((random.uniform(-.85,.85),random.uniform(-.3,.3),0));put(random.choice(DA),(q.x,q.y,zc(q.x,q.y)+.01),(0,0,random.uniform(0,6)),random.uniform(.8,1.1))
FLQ=[]
for x,y,r,sd in FQ:
    z=zc0(x,y)-.055;V=[(x+math.cos(a)*r*1.5,y+math.sin(a)*r*.93,z) for a in np.linspace(0,TAU,41)[:-1]];put(mk(V,[tuple(range(40))],EAU));FLQ.append((x,y,r))
# muret blanc coiffe de tuiles, portillon
def muret():
    n=46;GA_=math.pi/2+.015
    for i in range(n):
        a0,a1=.16*math.pi+.80*math.pi*i/n,.16*math.pi+.80*math.pi*(i+1)/n;am=(a0+a1)/2
        if abs(am-GA_)<.050:continue
        r=bordr(am)-.35;x,y=BX+r*math.cos(am),BY+r*math.sin(am);l=r*(a1-a0)+.02;z=zc(x,y);boite((x,y,z-1.2),(l,.34,1.55),PI,am+math.pi/2);boite((x,y,z+.3),(l,.26,.78),CR[2],am+math.pi/2)
        o=put(CHAP,(x,y,z+1.05),(0,0,am+math.pi/2),(l/1.9,1,1))
def chap():
    for s in(-1,1):put(mk([(-.95,0,.26),(.95,0,.26),(.95,s*.42,.0),(-.95,s*.42,.0)],[(0,1,2,3)],TU[0]));[barre((-.95+.12+k*.235,0,.28),(-.95+.12+k*.235,s*.43,.02),.055,TU[1],6) for k in range(8)]
    tube([Vector((x,0,.32)) for x in np.linspace(-.96,.96,5)],[.09]*5,TU[2],7)
CHAP=g_(chap);muret()
gp=math.pi/2+.015;r=bordr(gp)-.35
def portail2():
    av=set(sc.collection.objects);tuiles(1.1,-1.5,1.5,2.75,.55,.45,.15,1,.26,None,.12)
    for q in sc.collection.objects:
        if q not in av:q.rotation_euler=(0,0,math.pi/2)
    for s in(-1.15,1.15):boite((s,0,-.3),(.24,.24,3.0),BO)
    boite((0,0,2.35),(3.1,.2,.2),BO);lant((0,-.3,1.5),1.1)
PX,PY=BX+r*math.cos(gp),BY+r*math.sin(gp);put(g_(portail2),(PX,PY,.02));LP.append(Vector((PX,PY-.6,1.6)))
# atelier a gauche, auvent ouvert vers la cour, etageres de pots
def pot(i): # formes tournees
    P=[[(.0,0),(.16,0),(.30,.22),(.33,.45),(.22,.68),(.14,.74),(.17,.82),(.13,.82)],[(.0,0),(.12,0),(.20,.12),(.21,.26),(.19,.28),(.0,.20)],[(.0,0),(.20,0),(.27,.30),(.25,.62),(.20,.70),(.17,.68),(.0,.5)],[(0,0),(.10,0),(.16,.20),(.09,.42),(.07,.56),(.11,.62),(.08,.60)],[(0,0),(.26,0),(.46,.40),(.50,.80),(.38,1.18),(.30,1.26),(.34,1.34),(.28,1.33),(.0,1.2)],[(0,0),(.09,0),(.24,.09),(.27,.13),(.22,.12),(0,.05)]][i];return P
POTS={(i,k):tourne(pot(i),CER[k],(0,-90,0),22).data for i in range(6) for k in range(5)}
def auvent(): # cote +x
    for y in(-3.9,-1.3,1.3,3.9):barre((3.,y,0),(3.,y,2.75),.10,BO,7)
    boite((3.,0,2.7),(.16,8.2,.18),BO);boite((2.0,0,.02),(2.4,8.2,.10),BC)
    for y in(-2.6,0.,2.6):
        for z in(.55,1.15,1.75,2.3):
            boite((1.25,y,z),(.52,2.3,.05),BC)
            for k in range(6):
                if random.random()<.93:put(POTS[(random.choice((0,1,2,3,3,1)) if z<2 else 1,random.choice((0,0,1,2,3,4)))],(1.27+random.uniform(-.06,.06),y-.95+k*.38,z+.05),(0,0,k),.55 if z<2 else .6)
        for s in(-1.17,1.17):
            for x in(1.02,1.48):boite((x,y+s,.1),(.06,.06,2.5),BO)
random.seed(33);AX,AY,AR_=-15.6,33.2,-.10
def atelier():
    boite((-1.2,0,-2),(6.0,8.8,2.1),PI);boite((-1.5,0,.1),(4.6,8.4,3.0),CR[0])
    for y in(-4.2,-2.1,0,2.1,4.2):boite((.82,y,.1),(.16,.16,3.),BO);boite((-3.8,y,.1),(.16,.16,3.),BO)
    for x in(-3.8,-1.5,.8):boite((x,-4.2,.1),(.17,.14,3.0),BO)
    for z in(1.0,2.8):boite((-1.5,-4.22,z),(4.7,.12,.15),BO)
    for x in(-2.65,-.35):put(WI[0],(x,-4.25,1.2),(0,0,0),.95)
    put(mk([(-3.8,-4.2,3.05),(2.6,-4.2,3.05),(.4,-4.2,5.2),(-1.6,-4.2,5.2)],[(0,1,2,3)],CR[0]));boite((-.6,-4.25,3.2),(.16,.16,2.),BO)
    av=set(sc.collection.objects);tuiles(7.2,-4.2,4.2,2.95,2.9,.55,.9,0,.30)
    for q in sc.collection.objects:
        if q not in av:q.location.x-=.35
    auvent();lant((2.5,-2.6,2.0),1.1);lant((2.5,2.6,2.0),1.1)
    for y in(-1.3,1.3):lant((1.9,y,2.05),.9)
put(g_(atelier),(AX,AY,.05),(0,0,AR_));
for y in(-2.8,0,2.8):LP.append(Vector((AX+2.7,AY+y,2.2)))
# tour de potier et tabouret sous l'auvent ; jarres dans la cour
def jarre(x,y,i,k,s=1.):put(POTS[(i,k)],(x,y,zc(x,y)),(random.uniform(-.02,.02),random.uniform(-.02,.02),x),s)
for x,y,i,k,s in((-10.4,29.3,4,1,1.05),(-9.3,28.7,4,0,1.0),(-9.7,30.1,4,4,.9),(-8.3,29.5,2,3,1.2),(-10.9,37.6,4,2,.95),(-10.0,38.2,4,1,1.05),(-10.8,39.0,4,3,.9),(-9.2,38.9,0,0,1.3),(-8.5,38.1,2,4,1.2),(3.4,43.4,4,0,1.0),(4.4,43.1,4,1,.85),(-3.2,44.5,4,4,1.),(-4.1,44.2,2,0,1.3),(7.7,29.6,4,2,1.0),(8.5,30.4,4,1,1.1),(8.9,29.3,0,3,1.4),(7.9,28.5,2,0,1.2)):jarre(x,y,i,k,s)
def planches(x,y,rz,ks): # treteaux : bols et vases alignes, encore crus
    def f():
        for s in(-1.25,1.25):
            for q in(-.22,.22):barre((s,q*1.5,0),(s,q*.6,.72),.04,BO,5)
        for q in(-.17,.17):boite((0,q,.72),(3.0,.30,.05),BC)
        for a in range(9):
            for q in(-.17,.17):
                if random.random()<.92:put(POTS[(ks[0] if q<0 else ks[1],random.choice((1,3,3,0,4)))],(-1.3+a*.325,q,.77),(0,0,a),.56)
    put(g_(f),(x,y,zc(x,y)),(0,0,rz))
planches(-6.9,36.3,.12,(1,3));planches(-6.3,38.3,.10,(0,1));planches(-7.6,31.6,.5,(5,1))
# parapluies de papier huile
def parapl(m,r=1.25):
    def f():
        V=[(0,0,.46)];n=32
        for k in range(n):a=k*TAU/n;q=r*(1-.035*(k%2));V.append((q*math.cos(a),q*math.sin(a),0))
        V+=[(.55*(1-.02*(k%2))*r*math.cos(k*TAU/n),.55*r*math.sin(k*TAU/n),.30) for k in range(n)];put(mk(V,[(0,1+n+k,1+n+(k+1)%n) for k in range(n)]+[(1+n+k,1+k,1+(k+1)%n,1+n+(k+1)%n) for k in range(n)],m));barre((0,0,-.75),(0,0,.56),.022,BC,6)
        tube([Vector((math.cos(a)*r*.56,math.sin(a)*r*.56,.315)) for a in np.linspace(0,TAU,33)],[.014]*33,NOI,4)
    return g_(f)
PAR=[parapl(etoffe('etp0',(.40,.045,.03))),parapl(etoffe('etp1',(.55,.40,.19)))]
put(PAR[0],(-4.4,33.6,zc(-4.4,33.6)+.62),(.95,.25,.4));put(PAR[1],(5.9,39.4,zc(5.9,39.4)+.58),(-.85,.5,.2))
# bassin de pierre et bec de bambou, lanterne de pierre
def bassin(x,y):
    z=zc(x,y);tourne([(.0,0),(.60,0),(.72,.5),(.66,.62),(.50,.60),(.48,.45),(0,.45)],PI,(x,y,z),14);tourne([(0,.54),(.52,.54)],EAU,(x,y,z),20);barre((x+1.1,y+.2,z),(x+1.1,y+.2,z+1.25),.07,CAN,8);barre((x+1.25,y+.22,z+1.2),(x+.15,y+.03,z+.98),.05,CAN,8);barre((x+.13,y+.02,z+.97),(x+.08,y+.01,z+.55),.014,F0,5)
    for k in range(9):a=k*.7;put(random.choice(DA),(x+math.cos(a)*1.0,y+math.sin(a)*.95,z-.02),(0,0,a),.5)
bassin(5.2,34.6)
def lpierre(x,y,s=1.):
    z=zc(x,y)
    def f():tourne([(0,0),(.42,0),(.40,.18),(.18,.26),(.15,1.0),(.34,1.12),(.34,1.22),(0,1.22)],PI,(0,0,0),6,1,False);tourne([(.20,1.22),(.20,1.56)],LA,(0,0,0),6,1,False);[barre((math.cos(a)*.24,math.sin(a)*.24,1.2),(math.cos(a)*.24,math.sin(a)*.24,1.6),.04,PI,4) for a in np.arange(0,TAU,TAU/6)];tourne([(.62,1.56),(.55,1.66),(.20,1.90),(.10,1.95),(.13,2.08),(.02,2.2)],PI,(0,0,0),6,1,False)
    put(g_(f),(x,y,z),(0,0,.3),s);LP.append(Vector((x-.1,y-.55,z+1.4*s)))
lpierre(3.6,37.9);lpierre(-2.3,40.2,.9);lpierre(8.9,35.6,1.05)
# le four grimpant : sept chambres en dome, bouche a feu, cheminee
KX,KY=10.2,31.6;KD=Vector((.655,.755,0)).normalized();KN=Vector((KD.y,-KD.x,0))
def dome(p,a,b_,h,m,sd):
    V=[];n=44;M=14
    for j in range(M+1):
        t=j/M*math.pi/2
        for k in range(n):g=TAU*k/n;q=(math.cos(t))**.55;e_=1+.05*noise.noise(Vector((math.cos(g)*2,math.sin(g)*2,t*2+sd)));u=KD*(math.copysign(abs(math.cos(g))**.75,math.cos(g))*a*q*e_)+KN*(math.copysign(abs(math.sin(g))**.75,math.sin(g))*b_*q*e_);V.append((p.x+u.x,p.y+u.y,p.z-1.2+(h+1.2)*math.sin(t)))
    put(mk(V,[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(M) for k in range(n)],m,True))
KZ=[];ARCF=g_(lambda:(baie(.62,.95,BRA,PI,.17,.20),[boite((sx*.42,.28,-.2),(.22,.7,.95),ARG) for sx in(-1,1)],boite((0,.30,.72),(1.0,.66,.34),ARG)))
for k in range(7):
    p=Vector((KX,KY,0))+KD*(k*2.25);z=max(zc(p.x,p.y),zc(p.x+KD.x,p.y+KD.y)-.35)+.05;p.z=z;KZ.append(p);dome(p,1.38,1.55+.06*k,1.75+.05*k,ARG,k)
    for sg in(-1,1):
        q=p+KN*sg*(1.46+.06*k);a=math.atan2(KN.y*sg,KN.x*sg)+math.pi/2;o=put(ARCF,(q.x,q.y,z+.12),(0,0,a));LP.append(q+KN*sg*.5+Vector((0,0,.5)))
    for s_ in(-.45,.45):q=p+KN*(1.25)+KD*s_;tourne([(.07,0),(.07,.05)],BRA,(q.x,q.y,z+1.45),8)
    for _ in range(5):a=random.uniform(0,TAU);put(COU[random.choice((1,3))],p+KD*math.cos(a)*1.2+KN*math.sin(a)*1.5+Vector((0,0,random.uniform(-.1,.2))),(0,0,a),random.uniform(.16,.34))
p=KZ[0]-KD*1.35;boite((p.x,p.y,p.z-.3),(1.9,.9,1.95),PI,math.atan2(KD.y,KD.x)+math.pi/2);b0=p-KD*.47;put(g_(lambda:baie(.95,1.15,BRA,PI,.16,.18)),(b0.x,b0.y,p.z+.15),(0,0,math.atan2(-KD.y,-KD.x)+math.pi/2));LP+= [b0-KD*.9+Vector((0,0,.7)),b0-KD*1.6+Vector((0,0,.9))]
p=KZ[-1]+KD*2.2;tourne([(.75,-1),(.62,1.6),(.48,3.9),(.56,4.0),(.56,4.25),(.34,4.25),(.34,3.6)],ARG,(p.x,p.y,zc(p.x,p.y)),16);CHEM=[px((p.x,p.y,zc(p.x,p.y)+4.4))]
def buches(x,y,rz,n,h):
    def f():
        for a in range(n):
            for b in range(h):
                if b<h-1 or random.random()<.7:barre((-.45+random.uniform(-.04,.04),a*.22+(b%2)*.11,.11+b*.20),(.45,a*.22+(b%2)*.11,.11+b*.20),.105*random.uniform(.85,1.05),BC if random.random()<.6 else BO,7)
    put(g_(f),(x,y,zc(x,y)),(0,0,rz))
buches(7.2,34.6,.3,8,5);buches(13.2,31.2,1.3,10,6)
# verdure de la cour
put(KA,(6.6,41.6,zc(6.6,41.6)-.1),(0,0,.5),1.0);put(BB[0],(-23.5,39.5,-.2),(0,0,0));put(BB[1],(-20.5,42.8,-.2),(0,0,2));put(BB[2],(25.5,43.,4.6),(0,0,1));put(BB[1],(22.6,47.4,4.8),(0,0,3));put(BB[0],(29.5,40.5,4.2),(0,0,4));put(BB[2],(-27,35,-.3),(0,0,4))
put(AP[1],(18.5,35.6,zc(18.5,35.6)-.2),(0,0,1),.62)
FGR=[]
for i in range(3): # fougeres et herbes
    V=[];F=[]
    for k in range(16):
        a=k*2.4;el=random.uniform(.5,1.1);d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));p=Vector((0,0,0));l=random.uniform(.5,.9)
        for s in range(9):
            d=(d+Vector((0,0,-.13))).normalized();q=p+d*l/9;sd_=d.cross(Vector((0,0,1))).normalized();ll=.20*math.sin(math.pi*min(1,.2+s/9*.85))
            for sg in(-1,1):b=len(V);V+=[tuple(p),tuple(p+sd_*sg*ll+d*.07-Vector((0,0,.03))),tuple(q)];F.append((b,b+1,b+2))
            p=q
    FGR.append(mk(V,F,(ARB[1],THE[0],THE[1])[i]))
random.seed(71)
for _ in range(3800):
    th_=random.uniform(.18,math.pi-.1);r=bordr(th_)*(1-.62*random.random()**1.6)-.8;x,y=BX+r*math.cos(th_),BY+r*math.sin(th_);bd=bordr(th_)-r;z=zc(x,y)
    if y<25 or abs(x)>.62*y+2:continue
    if min((Vector((x,y,0))-p).length for p in CHM[::5])<1.5 or any(math.hypot(x-a,(y-b)/.7)<c_*1.25 for a,b,c_ in FLQ):continue
    if (Vector((x-AX,y-AY,0))).length<5.5 or any((Vector((x-q.x,y-q.y,0))).length<1.9 for q in KZ):continue
    if bd<2.6 or z>.9 or nz(x,y,3.6,8)>.27:
        r_=random.random()
        if r_<.50:put(random.choice(FGR),(x,y,z),(0,0,random.uniform(0,6)),random.uniform(.5,1.05))
        elif r_<.80:q=random.uniform(.22,.55);put(COU[random.choice((0,1,3))],(x,y,z-.08),(0,0,x),(q,q,q*.9))
        else:q=random.uniform(.2,.5);put(random.choice(DA),(x,y,z-.02),(random.uniform(-.1,.1),0,x),(q,q,q*3))
GAL=[dalle(.10,1),dalle(.07,3),dalle(.14,5)]
for _ in range(2600):
    y=random.uniform(25,45);x=random.uniform(-.62,.62)*y
    if zc(x,y)<1.5 and nz(x,y,2.6,4)>-.05 and not any(math.hypot(x-a,(y-b)/.62)<c_*1.2 for a,b,c_ in FLQ) and not(-21<x<-11.5 and y<38.5):q=random.uniform(.5,1.2);put(random.choice(GAL),(x,y,zc(x,y)-.015),(random.uniform(-.2,.2),0,x*9),(q,q,q*.8))
V=[];F=[] # feuilles du plaqueminier tombees
for _ in range(700):
    a=random.uniform(0,TAU);q=abs(random.gauss(0,2.6));x,y=6.2+q*math.cos(a),40.6+q*math.sin(a)*.9
    if (x-BX)**2+(y-BY)**2<(BR-1)**2:feuille(V,F,Vector((x,y,zc(x,y)+.03)),Vector((random.gauss(0,1),random.gauss(0,1),.2*random.gauss(0,1))).normalized(),Vector((.1,.1,1)),random.uniform(.12,.2),.06)
put(mk(V,F,KAK[1]))
for _ in range(9):a=random.uniform(0,TAU);q=random.uniform(.6,2.4);x,y=6.4+q*math.cos(a),40.4+q*math.sin(a);sph((x,y,zc(x,y)+.08),(.115,.115,.095),ORA,10)
print('cour',round(time.time()-t0),flush=True)
# ---------- volcan et cretes
VX_,VY_,VR_,VH_=330.,1700.,900.,370.
nt_,nr_=900,260;th=np.linspace(math.pi,TAU,nt_);r=np.linspace(.0,1,nr_);RR,TH=np.meshgrid(r,th,indexing='ij');rc=.155;prof=np.where(RR>rc,np.clip(1-(RR-rc)/(1-rc),0,1)**2.1,1-.55*(1-(RR/rc))**.8);gor=1-np.abs(fb_(TH*9,RR*1.4,4))*2.;ech=np.exp(-((TH-4.42)/.085)**2);prof=prof*(1-.24*ech*np.exp(-((RR-rc)/.05)**2));Zv=VH_*(prof+.075*gor*SSS(.1,.4,RR)*(1-RR)+.030*fb_(TH*40,RR*30,4)*(1-RR))-40;X=VX_+VR_*RR*np.cos(TH);Y=VY_+VR_*RR*np.sin(TH)
ve=SSS(.42,.15,0*RR);pr_=SSS(.55,.22,RR) if 0 else 1-SSS(.25,.55,RR);C=np.array([.07,.12,.055])*(1-pr_[...,None])+np.array([.14,.135,.125])*pr_[...,None];C=C*(1+.5*fb_(TH*30,RR*20,4)[...,None]);put(npgrid(np.stack([X,Y,Zv],-1),np.clip(C,0,1),nt_,nr_,colo('volcan',.03,.6,5)))
json_={'chute':None};rr=rc*VR_;cu=(VX_+rr*1.05*math.cos(4.42),VY_+rr*1.05*math.sin(4.42),VH_*.76-40);pi_=(VX_+VR_*.36*math.cos(4.42),VY_+VR_*.36*math.sin(4.42),VH_*(1-(.36-rc)/(1-rc))**2.1-40)
MT=roc_mat('mont',(.05,.08,.045),(.11,.16,.08),.02,(.085,.14,.05),.5,.4,1,8)
grille(lambda x,y:-30+105*crete(x/420,y/420,5,3)*ss(520,900,y)*(.35+.65*ss(50,500,abs(x-90)))+8*nz(x,y,60),MT,-1100,1100,505,1350,330,130)
LP.sort(key=lambda q:q.y)
for q in LP:point(q,(26 if q.y<60 else 120) if q.y<220 else 500,(1,.50,.18),.2)
for p_ in KZ[:3]:point(p_-KD*1.3-KN*2.2+Vector((0,0,1.0)),11,(1,.36,.08),.3)
json.dump({'chem':CHEM+[px(Vector(a)) for a in((-14,182,ZV+8),(58,232,ZV+8),(-118,128,ZV+8),(92,118,ZV+8),(5,330,ZV+9))],'chute':[px(cu),px(pi_)],'flq':[px((x,y,zc(x,y)))+[r] for x,y,r in FLQ],'som':px((G[0],G[1],ZV+G[3]+25))},open('/home/claude/m5/s19/pts.json','w'))
soleil((-.55,-.45,-.62),1.9,(1,.93,.78),.25)
print('objets',len(sc.collection.objects),'scene',round(time.time()-t0),flush=True)
rendre('s19',W0)
if 'masque' in MASK:masque('s19','masque',{'fl':(1,0,0),'etp':(0,1,0),'eau':(0,0,1),'canne':(.6,0,0)})
