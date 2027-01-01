import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src','lib4.src','lib5.src'):exec(open(_f).read())
import json
MASK=W0[:];W0=[q for q in W0 if q!='masque'];t0=time.time()
# Port des vaisseaux volants au crepuscule : quais au bord du vide, ville en gradins, mer de nuages
CAMZ=20.;SH=-.055;cam.shift_y=SH;cam.angle=math.radians(66);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.34,.36,.66,1);bg.inputs[1].default_value=.50
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
nz=lambda x,y,e,s=0:noise.noise(Vector((x/e,y/e,s)))
xe=lambda y:-14+15*ss(40,95,y)+62*ss(80,250,y)+1.2*nz(0,y,13)   # bord du quai
# ---------- matieres
def teintes(nm,L_,sc_,r=.85,b=.4,d=.03,st=(1,1,1)):return [teinte(bruite(nm+str(i),a,b_,sc_,r,b,d,st),.485,.515,.78,1.15) for i,(a,b_) in enumerate(L_)]
CR=teintes('crep',(((.34,.20,.17),(.50,.32,.27)),((.46,.40,.33),(.64,.57,.48)),((.13,.23,.25),(.22,.35,.36)),((.44,.29,.14),(.62,.43,.24)),((.27,.22,.34),(.40,.34,.47))),.8)
BO=teinte(bruite('bois',(.060,.036,.022),(.19,.115,.070),2.2,.75,.6,.04),.485,.515,.75,1.25);BC=teinte(bruite('boisc',(.17,.105,.060),(.36,.24,.14),2.2,.75,.5,.03),.485,.515,.8,1.15)
PI=teinte(bruite('pierre',(.12,.11,.125),(.33,.30,.31),.9,.85,.8,.06),.48,.52,.75,1.15);AR=[bruite('ard%d'%i,a,b_,1.8,.5,.6,.03) for i,(a,b_) in enumerate((((.060,.080,.11),(.16,.20,.26)),((.085,.090,.125),(.21,.21,.27)),((.050,.085,.10),(.13,.20,.22))))]
def ecaille(nm,c1,c2,rw=.34,bw=.30,r=.78): # toiture en ecailles (rangs sur z)
    m=bruite(nm,c1,c2,.9,r,.4,.05);nt=m.node_tree;L=nt.links;tc=[n for n in nt.nodes if n.type=='TEX_COORD'][0];br=N(m,'ShaderNodeTexBrick',Scale=1.);br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.55,.55,.55,1);br.inputs['Mortar'].default_value=(.05,.05,.05,1);br.inputs['Brick Width'].default_value=bw;br.inputs['Row Height'].default_value=rw;br.inputs['Mortar Size'].default_value=.03;cx=N(m,'ShaderNodeSeparateXYZ');cy=N(m,'ShaderNodeCombineXYZ');ad=N(m,'ShaderNodeMath');L.new(tc.outputs['Object'],cx.inputs[0]);L.new(cx.outputs[0],ad.inputs[0]);L.new(cx.outputs[1],ad.inputs[1]);L.new(ad.outputs[0],cy.inputs[0]);L.new(cx.outputs[2],cy.inputs[1]);L.new(cy.outputs[0],br.inputs['Vector']);b=nt.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;mm=N(m,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.8;L.new(old,mm.inputs[6]);L.new(br.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(m,'ShaderNodeBump',Strength=.8,Distance=.07);L.new(br.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return teinte(m,.47,.53,.7,1.2)
def appareil(m,bw,rh,f=.6):
    nt=m.node_tree;L=nt.links;tc=[n for n in nt.nodes if n.type=='TEX_COORD'][0];br=N(m,'ShaderNodeTexBrick',Scale=1.);br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.55,.53,.55,1);br.inputs['Mortar'].default_value=(.22,.21,.22,1);br.inputs['Brick Width'].default_value=bw;br.inputs['Row Height'].default_value=rh;br.inputs['Mortar Size'].default_value=.022;cx=N(m,'ShaderNodeSeparateXYZ');cy=N(m,'ShaderNodeCombineXYZ');ad=N(m,'ShaderNodeMath');L.new(tc.outputs['Object'],cx.inputs[0]);L.new(cx.outputs[0],ad.inputs[0]);L.new(cx.outputs[1],ad.inputs[1]);L.new(ad.outputs[0],cy.inputs[0]);L.new(cx.outputs[2],cy.inputs[1]);L.new(cy.outputs[0],br.inputs['Vector']);b=nt.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;mm=N(m,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=f;L.new(old,mm.inputs[6]);L.new(br.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(m,'ShaderNodeBump',Strength=.7,Distance=.05);L.new(br.outputs[0],bp.inputs['Height']);o=b.inputs['Normal'].links[0].from_socket;L.new(o,bp.inputs['Normal']);L.new(bp.outputs[0],b.inputs['Normal'])
appareil(PI,.85,.40,.8)
TO=[ecaille('tz0',(.07,.20,.18),(.17,.38,.33)),ecaille('tz1',(.050,.065,.10),(.13,.16,.23)),ecaille('tz2',(.20,.075,.060),(.38,.16,.12))]
OR=base('laiton',(.72,.44,.17),.32);OR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.85;FE=base('fer',(.03,.03,.035),.45);NOI=base('noir',(.015,.014,.018),.7)
F1=base('f1',(.9,.6,.3),.4,(1,.50,.16),1.9);F2=base('f2',(.9,.6,.3),.4,(1,.60,.26),1.2);F0=base('f0',(.05,.06,.10),.10);LA=base('la',(1,.7,.35),.5,(1,.50,.16),9)
ET=[etoffe('et0',(.66,.10,.08),(.82,.72,.55),.8),etoffe('et1',(.08,.30,.33),(.80,.74,.60),.8),etoffe('et2',(.76,.50,.16)),etoffe('et3',(.46,.12,.26)),etoffe('et4',(.74,.66,.54))]
FEU=[feuil('fl0',(.030,.075,.035),(.09,.17,.065)),feuil('fl1',(.34,.06,.16),(.66,.20,.34)),feuil('fl2',(.50,.34,.10),(.80,.60,.25))];COU=[couronne(1.,.8,800,.20,f_) for f_ in FEU];TRO=bruite('tro',(.10,.07,.05),(.24,.17,.12),3,.9,.8,.05)
ROC=roc_mat('roc',(.085,.070,.085),(.30,.245,.255),.10,(.10,.125,.075),.60,.25,1,.8,None,None,1.7)
DAL=bruite('dalle',(.13,.12,.135),(.31,.285,.29),.9,.70,.5,.04)
nt=DAL.node_tree;L=nt.links;br=N(DAL,'ShaderNodeTexBrick',Scale=1.);br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.58,.58,.60,1);br.inputs['Mortar'].default_value=(.16,.16,.17,1);br.inputs['Brick Width'].default_value=1.25;br.inputs['Row Height'].default_value=.72;br.inputs['Mortar Size'].default_value=.03;g=N(DAL,'ShaderNodeNewGeometry');L.new(g.outputs['Position'],br.inputs['Vector']);b=nt.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;mm=N(DAL,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.85;L.new(old,mm.inputs[6]);L.new(br.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(DAL,'ShaderNodeBump',Strength=.7,Distance=.05);L.new(br.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
LP=[]
def g_(f):return groupe(f)
# ---------- fenetres, portes
def fen(w,h,lum,arc=True,vo=None):
    baie(w,h,lum,BC,.13,.14,not arc);boite((0,-.10,0),(.05,.05,h*.97),BO);boite((0,-.10,h*.45),(w,.05,.05),BO);boite((0,-.16,-.16),(w+.5,.40,.13),PI)
    if vo:
        for s in(-1,1):boite((s*(w*.76+.14),-.10,0),(w*.46,.07,h*.86),vo)
def hublot(r,lum):
    o=tourne([(.01,0),(r,0)],lum,(0,-.06,0),20);o.rotation_euler=(math.pi/2,0,0);o=tourne([(r,0),(r,.16),(r+.16,.16),(r+.18,-.1)],OR,(0,-.02,0),20);o.rotation_euler=(math.pi/2,0,0);boite((0,-.10,-r),(.05,.05,2*r),OR);boite((0,-.10,-.025),(2*r,.05,.05),OR)
VO=teintes('vol',(((.05,.15,.16),(.10,.26,.27)),((.22,.05,.05),(.36,.11,.09)),((.30,.20,.08),(.46,.32,.15))),2)
WI=[g_(lambda l=l,a=a,v=v:fen(1.05,1.75,l,a,v)) for l,a,v in((F1,True,None),(F2,True,VO[0]),(F0,True,VO[1]),(F1,False,VO[2]),(F0,True,None),(F2,False,None),(F1,True,VO[1]))];HU=[g_(lambda l=l:hublot(.55,l)) for l in(F1,F0,F2)]
def porte(m):baie(1.5,2.7,m,PI,.28,.22);boite((0,-.10,0),(.06,.05,2.5),NOI);hh=g_(lambda:hublot(.22,F1));put(hh,(0,-.06,1.9));boite((0,-.5,-.12),(2.1,1.,.2),PI)
PO=[g_(lambda v=v:porte(v)) for v in VO]
def vitrine():baie(2.5,2.3,F1,BO,.2,.2,True);[boite((x,-.1,0),(.06,.06,2.3),BO) for x in(-.62,0,.62)];boite((0,-.1,1.6),(2.5,.06,.06),BO);boite((0,-.2,-.5),(2.9,.35,.5),BO)
VI=g_(vitrine)
def lampe(p,h=3.4,s=1.):
    p=Vector(p);barre(p,p+Vector((0,0,h)),.07*s,FE,7);tourne([(.16,0),(.10,.5)],FE,p,8);tourne([(.06,0),(.20,.05),(.28,.50),(.08,.62)],LA,p+Vector((0,0,h)),8,s,False);tourne([(.36,.58),(.05,.86),(.02,1.05)],FE,p+Vector((0,0,h)),8,s,False);LP.append(p+Vector((0,-.1,h+.3)))
def cloche(w,d,z,h,m,e=.5): # toit en cloche a quatre pans
    P=[(1.,0),(.90,.07),(.74,.20),(.60,.38),(.50,.58),(.42,.80),(.36,.94),(.30,1.)];V=[]
    for r,t in P:
        for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1)):V.append((a*((w/2+e)*r),b_*((d/2+e)*r),z+h*t))
    n=len(P);F=[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(n-1) for k in range(4)]+[tuple((n-1)*4+k for k in range(4))];put(mk(V,F,m));boite((0,0,z-.22),(w+2*e+.1,d+2*e+.1,.24),BO)
    for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1)):tube([Vector((a*((w/2+e)*r),b_*((d/2+e)*r),z+h*t+.03)) for r,t in P],[.09]*n,OR if m is TO[1] else BO,6)
    return lambda t:np.interp(t,[q[1] for q in P],[q[0] for q in P])
def bulbe(p,r,h,m,zb=0): # tourelle a bulbe
    p=Vector(p);tourne([(r*.5,zb-1.6),(r,zb),(r,h),(r*1.12,h+.05),(r*1.12,h+.25)],CR[1],p,20);tourne([(r*1.10,0),(r*1.28,.35*r),(r*1.22,.8*r),(r*.85,1.35*r),(r*.42,1.85*r),(r*.16,2.4*r),(.05,3.1*r)],m,p+Vector((0,0,h+.25)),24);tourne([(.05,0),(.14,.15),(.04,.3),(.02,1.0)],OR,p+Vector((0,0,h+.2+3.1*r)),8)
    for k in range(7):a=-2.4+k*.8;o=put(WI[random.choice((0,1,4))] if r>1.3 else HU[random.choice((0,1))],p+Vector((math.sin(a)*r*1.0,-math.cos(a)*r*1.0,h*.55 if r<=1.3 else h-2.4)),(0,0,a),.8 if r>1.3 else .7)
def cheminee(x,y,z,h):boite((x,y,z),(.9,.9,h),PI);boite((x,y,z+h),(1.15,1.15,.18),PI);[tourne([(.17,0),(.13,.7),(.17,.75)],CR[0],(x+q,y,z+h+.18),8) for q in(-.22,.22)]
def maison(i):
    random.seed(500+i);w=random.uniform(6.4,9.4);d=random.uniform(8,10);n=random.choice((2,3,3,4));cr=CR[i%5];he=3.25;ty=i%3;tm=TO[(0,1,1,2,0,1,0)[i%7]]
    def f():
        boite((0,0,-7),(w+.3,d+.3,7+he),PI)
        for s in range(4): # rez-de-chaussee
            a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));o=(d if s%2==0 else w)/2+.15;L_=w if s%2==0 else d
            if s in(0,3):
                if (i+s)%2:
                    put(VI,nn*o+t*-L_*.20+Vector((0,0,.75)),(0,0,a));A=nn*(o+.05)-t*L_*.20;q=random.choice(ET[:2]);toile(A-t*1.8+Vector((0,0,2.75))+nn*1.7,A+t*1.8+Vector((0,0,2.75))+nn*1.7,A+t*1.8+Vector((0,0,3.35)),A-t*1.8+Vector((0,0,3.35)),q,.05,8,i,.03)
                else:
                    for u in(-.32,-.06):put(WI[random.choice((0,1,3,4))],nn*o+t*L_*u+Vector((0,0,1.05)),(0,0,a))
                put(PO[i%3],nn*o+t*L_*.28+Vector((0,0,.1)),(0,0,a));tourne([(.03,0),(.15,.05),(.17,.32),(.03,.46)],LA,nn*(o+.45)+t*L_*.10+Vector((0,0,2.5)),8);barre(nn*o+t*L_*.10+Vector((0,0,3.)),nn*(o+.5)+t*L_*.10+Vector((0,0,3.)),.03,FE,5)
        for e in range(1,n):
            z=e*he;k=.22*e;boite((0,0,z),(w+k,d+k,he),cr);boite((0,0,z-.12),(w+k+.35,d+k+.35,.24),BO)
            for s in range(4):
                a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));t=Vector((math.cos(a),math.sin(a),0));o=(d if s%2==0 else w)/2+k/2;L_=(w if s%2==0 else d)+k;nf=max(2,int(L_/2.5))
                for sg in(-1,1):boite(nn*o+t*sg*(L_/2-.12)+Vector((0,0,z)),(.26,.16,he),BO,a)
                for q in range(nf):
                    u=((q+.5)/nf-.5)*L_;put(random.choice(WI),nn*o+t*u+Vector((0,0,z+.85)),(0,0,a))
                    if random.random()<.25:put(COU[random.choice((0,1,2))],nn*(o+.28)+t*u+Vector((0,0,z+.72)),(0,0,q),(.55,.20,.28))
                if s in(0,3) and random.random()<.30: # balcon
                    boite(nn*(o+.6)+Vector((0,0,z-.02)),(L_*.62,1.2,.14),BO,a)
                    for q in range(11):b0=nn*(o+1.15)+t*(q/10-.5)*L_*.6+Vector((0,0,z+.1));barre(b0,b0+Vector((0,0,.95)),.025,FE,4)
                    b0=nn*(o+1.15)+Vector((0,0,z+1.05));barre(b0-t*L_*.31,b0+t*L_*.31,.045,BO,5)
        z=n*he;k=.22*(n-1);ww,dd=w+k,d+k
        if ty<2:
            h=ww*random.uniform(.85,1.15);pr=cloche(ww,dd,z,h,tm)
            for s in(0,1,3): # lucarnes rondes
                a=s*math.pi/2;nn=Vector((math.sin(a),-math.cos(a),0));o=((dd if s%2==0 else ww)/2+.5)*pr(.24);q=nn*(o-.1)+Vector((0,0,z+h*.20));boite(q-nn*.7,(1.5,1.9,1.5),cr,a);put(HU[random.choice((0,2,1))],q+nn*.27+Vector((0,0,.75)),(0,0,a));o_=tourne([(.95,-1.2),(.95,.5)],tm,(0,0,0),18);o_.rotation_euler=(math.pi/2,0,a);o_.location=q+Vector((0,0,1.0))-nn*.0
            tourne([(.3,0),(.35,.3),(.12,.5),(.2,.8),(.04,1.1),(.02,2.4)],OR,(0,0,z+h),10);cheminee(ww*.28,dd*.2,z+h*.15,h*.75)
        else:
            h=ww*.85;toit(ww,-dd/2,dd/2,z,h,AR,BO,BC,.6,.6,i,1.15,None,.42)
            for y,sg in((-dd/2,-1),(dd/2,1)):put(mk([(-ww/2,y,z-.1),(ww/2,y,z-.1),(ww*.22,y,z+h*.5),(0,y,z+h-.3),(-ww*.22,y,z+h*.5)],[(0,1,2,3,4)],cr));put(HU[0],(0,y+sg*.03,z+h*.38),(0,0,0 if sg<0 else math.pi))
            cheminee(ww*.26,dd*.1,z+h*.2,h*.95);barre((0,-dd/2-1.6,z+h*.68),(0,-dd/2+.5,z+h*.68),.10,BO,6);barre((0,-dd/2-1.5,z+h*.68),(0,-dd/2-1.5,z-1.2),.025,BC,4);boite((0,-dd/2-1.5,z-2.),(.9,.9,.8),BC,.3)
        if i%4==0:bulbe((-ww/2,-dd/2,0),1.45,z+1.2,TO[(i//4)%2],he+.8)
    return groupe(f),w+1.0,d,n*he
MA=[maison(i) for i in range(16)];print('maisons',round(time.time()-t0),flush=True)
# ---------- falaise, quai, gradins
def ruban(e0,e1,z0,z1,m,y0,y1,n=160,ex=0.,nv=1,amp=0.): # bande le long du bord (decalages e0,e1), parement vertical compris
    V=[];F=[]
    for i in range(n+1):
        y=y0+(y1-y0)*i/n
        for j in range(nv+1):t=j/nv;V.append((xe(y)+e0+(e1-e0)*t+amp*(.5+nz(y*1.,t*60,9,4)+.6*nz(y,t*40,3.5,8))*(1-.0*t),y,z0+(z1-z0)*t))
    w=nv+1;put(mk(V,[(i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j) for i in range(n) for j in range(nv)],m,nv>1))
ruban(0,120,0,0,DAL,6,262,200)
V=[];F=[];n=420;nv=70
for i in range(n+1): # falaise sous le quai
    y=14+250*i/n
    for j in range(nv+1):t=j/nv;z=-.8-95*t;q=Vector((0,y*.07,z*.05));V.append((xe(y)+.3+10*t+5.*noise.fractal(q,1,2.1,6)*min(1,t*6)-2.6*(1-abs(noise.noise(q*2.3+Vector((5,0,0))))*2)*min(1,t*6),y,z))
put(mk(V,[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(n) for j in range(nv)],ROC,True))
ruban(-.5,-.5,-1.2,.35,PI,10,262);ruban(-.5,.35,.35,.35,PI,10,262);ruban(.35,.35,.35,0,PI,10,262)
NIV=[(0,0),(17,9.5),(31,20),(45,32),(60,46),(76,62)]
YN=[0,62,74,88,102,116]
LIE=[couronne(1.,.8,260,.42,feuil('fl5',(.05,.09,.03),(.14,.20,.06),.3)),couronne(1.,.8,260,.42,feuil('fl6',(.30,.07,.10),(.52,.17,.16),.3))]
def lierre(x,y,z,nx_,ny_,w,h,n): # coulee de lierre sur un mur de normale (nx,ny)
    for _ in range(n):
        u=random.gauss(0,.4);t=random.random()**1.3
        if abs(u)>1-.5*t:continue
        put(random.choice((LIE[0],LIE[0],LIE[1])),(x-ny_*u*w+nx_*.1,y+nx_*u*w+ny_*.1,z-t*h),Vector((nx_,ny_,.3)).to_track_quat('Z','Y').to_euler(),random.uniform(.35,.8))
random.seed(19)
for (e,z),yd in zip(NIV[1:],YN[1:]):
    ruban(e-5.2,e-5.2,z-16,z+.9,PI,yd,262,120);ruban(e-5.2,e-4.7,z+.9,z+.9,PI,yd,262,120);ruban(e-4.8,e+12,z,z,DAL,yd,262,120)
    xa=xe(yd)+e-5.2;put(mk([(xa,yd,z-18),(xa+40,yd,z-18),(xa+40,yd,z+.9),(xa,yd,z+.9)],[(0,1,2,3)],PI));boite((xa+20,yd-.1,z+.85),(40.4,.7,.22),PI);boite((xa,yd,z-17),(1.3,1.3,18.6),PI)
    for q in range(4):put(WI[(0,4,3,1)[q]],(xa+4+q*4.6,yd-.03,z-5.2),(0,0,0),1.15)
    for q in range(3):lierre(xa+2+q*6.5,yd,z+1,0,-1,1.8,6.5,60)
    for k in range(32):
        y=yd+4+k*7.5
        if y>258:break
        boite((xe(y)+e-5.4,y,z-14),(.8,1.3,14.4),PI);boite((xe(y)+e-5.5,y,z+.4),(1.1,1.6,.9),PI)
        if k%3==1:lierre(xe(y+3)+e-5.2,y+3,z+1,-1,0,1.7,6,45)
        elif k%3==2:put(WI[random.choice((0,1,2))],(xe(y+3.7)+e-5.22,y+3.7,z-4.2),(0,0,-math.pi/2),1.15)
random.seed(41);HZ=[];CHP=[]
def rang(e,z,y0,y1,sk=0.,last=None):
    y=y0
    while y<y1:
        i=random.randrange(16);me,w,d,h=MA[i];s=random.uniform(.94,1.08);yy=y+w*s/2;dx=(xe(yy+3)-xe(yy-3))/6
        if random.random()>sk:
            x=xe(yy)+e+d/2+random.uniform(-.3,.5);put(me,(x,yy,z),(0,0,-math.pi/2-math.atan(dx)),s);HZ.append((x,yy));CHP.append((x+random.uniform(-1,1),yy,z+h*s+7.))
        else:put(COU[0],(xe(yy)+e+3,yy,z+2.5),(0,0,y),(3,3,3.4));barre((xe(yy)+e+3,yy,z),(xe(yy)+e+3,yy,z+3.5),.25,TRO,8)
        y+=w*s+random.choice((.1,.2,.3,1.6))
rang(15.5,0,42,255,.06)
for k,(e,z) in enumerate(NIV[1:]):rang(e,z,YN[k+1]+1,258,.07)
for k,(e,z) in enumerate(NIV): # lampadaires des rues hautes, arbres
    for y in range(YN[k]+2 if k else 40,250,16 if k else 13):lampe((xe(y)+(e-4. if k else 1.3),y,z),3.2)
    if k:
        for _ in range(12):y=random.uniform(YN[k],250);q=random.uniform(.9,1.5);p=Vector((xe(y)+e-2.6,y,z));tourne([(.5,0),(.62,.5),(.66,.6)],PI,p,10);barre(p,p+Vector((0,0,1.8)),.07,TRO,6);put(COU[random.choice((0,0,1,2))],p+Vector((0,0,1.4)),(0,0,y),q)
def escalier(y,e0,z0,e1,z1,w=2.6): # volees perpendiculaires
    n=int((z1-z0)/.19);
    for k in range(n):t=k/n;boite((xe(y)+e0+(e1-e0)*t,y,z0+(z1-z0)*t-1.2),((e1-e0)/n+.03,w,1.4),PI)
# ---------- jetees, grues
def planche(x0,x1,y,w,m=BO):
    n=int(abs(x1-x0)/.42)
    for k in range(n):x=x0+(x1-x0)*(k+.5)/n;boite((x,y+random.uniform(-.08,.08),.02+random.uniform(-.015,.015)),(.39,w,.12),m,random.uniform(-.008,.008))
def jetee(y,l,w=5.,grue=None):
    x0=xe(y)+.6;x1=x0-l;planche(x1,x0,y,w)
    for s in(-1,1):barre((x0,y+s*w*.42,-.3),(x1,y+s*w*.42,-.3),.24,BO,6)
    for k in range(int(l/6)+1):
        x=x0-2-k*6.;tourne([(.20,0),(.17,.7),(.24,.8),(.05,.95)],FE,(x,y-w*.44,.1),8);tourne([(.20,0),(.17,.7),(.24,.8),(.05,.95)],FE,(x,y+w*.44,.1),8)
        if k:
            for s in(-1,1):barre((x,y+s*w*.4,-.3),(x0+2.,y+s*w*.3,-6-(x0-x)*.62),.24,BO,6);barre((x,y+s*w*.4,-.3),(x+3.,y+s*w*.4,-3.6),.13,BO,5)
            barre((x,y-w*.5,-.4),(x,y+w*.5,-.4),.2,BO,6);barre((x,y-w*.4,-.4),(x,y+w*.4,-4),.10,BO,5)
        if k%2:lampe((x+1.2,y+w*.42,.1),2.9)
    for _ in range(int(l*.55)):
        x=random.uniform(x1+1,x0-3);yy=y+random.choice((-1,1))*random.uniform(.9,w*.36);caisse(x,yy,.1)
    return x0,x1
def caisse(x,y,z):
    q=random.random();s=random.uniform(.6,1.15)
    if q<.5:
        a=random.uniform(-.3,.3);boite((x,y,z),(s,s,s*.9),BC,a);[boite((x,y,z+h),(s+.05,s+.05,.07),BO,a) for h in(.02,s*.9-.07)]
        if random.random()<.4:boite((x+.05,y,z+s*.9),(s*.7,s*.7,s*.6),BC,a+.4)
    elif q<.8:tourne([(.34,0),(.44,.5),(.34,1.)],BC,(x,y,z),14);[tourne([(r,zz),(r,zz+.07)],FE,(x,y,z),14) for r,zz in((.395,.2),(.395,.75))]
    elif q<.92:
        for k in range(3):tube([Vector((x+math.cos(a)*(.42-.05*k),y+math.sin(a)*(.42-.05*k),z+.07+.11*k)) for a in np.linspace(0,6.283,17)],[.06]*17,ET[4] if 0 else BC,5)
    else:tourne([(.3,0),(.38,.35),(.30,.55),(.12,.75),(.16,.8)],ET[2],(x,y,z),10)
def grue(x,y,z,rz,h=9.,l=8.):
    def f():
        boite((0,0,0),(2.6,2.6,.5),PI);boite((0,0,.5),(1.0,1.0,h),BO)
        for s in(-1,1):barre((s*1.1,-1.1,.5),(0,0,h*.55),.13,BO,6);barre((s*1.1,1.1,.5),(0,0,h*.55),.13,BO,6)
        boite((0,0,h*.62),(2.4,2.0,2.0),BC);cl=sc.collection.objects[-1];put(WI[5],(0,-1.02,h*.62+.5),(0,0,0),.6);put(WI[5],(1.22,0,h*.62+.5),(0,0,math.pi/2),.6)
        V=[(-1.5,-1.3,0),(1.5,-1.3,0),(1.5,1.3,0),(-1.5,1.3,0),(0,0,1.5)];put(mk([(a,b,c_+h*.62+2.) for a,b,c_ in V],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],TO[1]))
        a=Vector((0,0,h*.9));e=Vector((-l,0,h*1.25));barre(a,e,.16,BO,6);barre(Vector((0,0,h+1.8)),e,.03,BC,4);barre((0,0,h*.8),(0,0,h+1.9),.14,BO,6);barre((0,0,h+1.8),(2.6,0,h*.7),.03,BC,4)
        for k in range(5):q=a.lerp(e,(k+.5)/5);barre(q,Vector((0,0,h+1.8)).lerp(e,(k+1)/5),.05,BO,4)
        barre(e,e-Vector((0,0,h*.72)),.03,BC,4);tourne([(.1,0),(.2,.1),(.2,.4),(.05,.5)],FE,e-Vector((0,0,h*.72)),8)
        for s in(-1,1):barre(e-Vector((0,0,h*.72)),e-Vector((s*.9,s*.4,h*.72+1.4)),.02,BC,4)
        for k in range(3):boite(e-Vector((k*.9-.9,0,h*.72+2.4)),(.85,1.2,.9),(BC,BO)[k%2])
    put(groupe(f),(x,y,z),(0,0,rz))
random.seed(6)
J1=jetee(66,33);J2=jetee(112,40,5.5);J3=jetee(158,40);J4=jetee(205,38)
grue(xe(88)+3.2,88,0,.15);grue(J2[1]+5,112,0,-.5,8,7);grue(xe(136)+3.5,136,0,-.1,10,9);grue(xe(182)+3.,182,0,.1,9,8)
for _ in range(150): # marchandises sur le quai
    y=random.uniform(44,235);x=xe(y)+random.uniform(2.6,11.5)
    if random.random()<.45 and abs(x-xe(y)-7)<2.4:continue
    for k in range(random.choice((1,1,2,3,4))):caisse(x+random.uniform(-1,1),y+random.uniform(-1,1),0)
def etal(x,y,rz,k): # echoppe du quai
    def f():
        for a in(-1.3,1.3):
            for b_ in(-.9,.9):barre((a,b_,0),(a,b_,2.5),.05,BO,5)
        boite((0,-.7,.0),(2.6,.7,.9),BC);toile((-1.6,-1.5,2.35),(1.6,-1.5,2.35),(1.6,1.1,2.9),(-1.6,1.1,2.9),ET[k%4],.12,9,k,.05)
        for q in range(9):tourne([(.05,0),(.14,.08),(.10,.2),(.0,.22)],random.choice((VO[1],VO[2],ET[2],OR)),(-1.1+q*.27,-.75,.9),8)
        tourne([(.03,0),(.13,.05),(.15,.3),(.03,.4)],LA,(.9,-1.0,1.9),8)
    put(groupe(f),(x,y,0),(0,0,rz));LP.append(Vector((x-.6,y-1.2,2.2)))
for k,(dx,y) in enumerate(((9.5,51),(6.2,57.5),(10.5,70),(5.8,79),(10.5,100),(6,120),(10,145),(7,168))):etal(xe(y)+dx,y,-1.2+.3*(k%3),k)
def guirl(a,b_,n,fl=1.3,pt=True):
    a,b_=Vector(a),Vector(b_);P=[a.lerp(b_,t)-Vector((0,0,fl*4*t*(1-t))) for t in np.linspace(0,1,24)];tube(P,[.018]*24,FE,4)
    for k in range(n):t=(k+.5)/n;q=a.lerp(b_,t)-Vector((0,0,fl*4*t*(1-t)+.26));tourne([(.03,0),(.11,.05),(.12,.17),(.03,.25)],LA,q,8)
    if pt:LP.append(a.lerp(b_,.5)-Vector((0,0,fl+.5)))
for k,(x,y,rz) in enumerate(((-3.5,47.5,-.5),(.5,51.5,-.7),(-5.2,54.5,-.2),(2.6,57.5,-.9),(-1.5,61.5,-.4))):etal(x,y,rz,k)
for _ in range(60):
    x,y=random.uniform(-7,7),random.uniform(43,64);caisse(x,y,0)
    if random.random()<.4:caisse(x+.9,y+.3,0)
for y in range(47,215,14):guirl((xe(y)+1.3,y,4.1),(xe(y+3)+15.6,y+3,5.6),11,1.1)
# ---------- vaisseaux
CQ=[bruite('coq%d'%i,a,b_,1.1,.5,.5,.04,(.25,1,5)) for i,(a,b_) in enumerate((((.085,.035,.022),(.24,.11,.060)),((.030,.060,.075),(.085,.15,.17)),((.16,.10,.055),(.36,.24,.14)),((.13,.030,.040),(.27,.075,.080))))]
BAL=[etoffe('bal%d'%i,c_,None,1,.30) for i,c_ in enumerate(((.58,.085,.075),(.80,.68,.47),(.055,.27,.30),(.82,.55,.18),(.34,.11,.28),(.74,.70,.66)))];NAG=[etoffe('nag0',(.78,.42,.14),None,1,.45),etoffe('nag1',(.60,.14,.13),None,1,.45),etoffe('nag2',(.70,.62,.48),None,1,.45)]
VX=[vaisseau(k,L_,(CQ[a],OR,BC,BAL[b_],BAL[c_],NAG[d_],F1,LA,BC)) for k,(L_,a,b_,c_,d_) in enumerate(((38,0,0,1,0),(30,1,2,3,2),(26,2,1,0,1),(34,3,4,5,0)))]
print('vaisseaux',round(time.time()-t0),flush=True);SHP=[]
def pose_v(k,x,y,z,rz,s=1.,am=True):
    me,fl=VX[k];put(me,(x,y,z),(0,0,rz),s).name='navire';L_=(38,30,26,34)[k]*s;SHP.append([px((x,y,z+.16*L_)),px((x-math.cos(rz)*L_*.6,y-math.sin(rz)*L_*.6,z+.36*L_)),L_,y])
    M_=Matrix.Rotation(rz,3,'Z');point(Vector((x,y,z+3.2)),300*s,(1,.55,.22),1.5)
pose_v(0,-39,82,8.5,.14);pose_v(1,-17,126,4.5,-.10);pose_v(2,-4,174,2.5,.12);pose_v(3,8,222,8.,-.15);pose_v(2,-92,190,14.,.5,1.);pose_v(1,-150,330,30,-.35,1.2);pose_v(3,-60,420,52,.2,1.3)
for xa,xb in((-44,-46),(-36,-33),(-30,-26),(-24,-24)):barre((xa,68.2,.9),(xb,79.5,8.9),.035,BC,4)
for k in range(18):barre((-31.5+.0*k,69+k*.58,.3+k*.5),(-30.5,69+k*.58,.3+k*.5),.035,BC,4)
for q in(-31.5,-30.5):barre((q,69,.2),(q,79.4,9.0),.03,BC,4)
# ---------- premier plan : terrasse de la taverne et toits voisins
TZ=11.6
def sph(p,s,m,seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
random.seed(12);X0,X1,Y0,Y1=-27.,-3.2,19.,35.5
boite(((X0+X1)/2,(Y0+Y1)/2,-30),(X1-X0,Y1-Y0,30+TZ-.15),CR[1]);boite(((X0+X1)/2,(Y0+Y1)/2,TZ-.5),(X1-X0+.7,Y1-Y0+.7,.3),BO)
n=int((Y1-Y0)/.32)
for k in range(n):
    x=X0
    while x<X1:l=random.uniform(2.2,4.6);l=min(l,X1-x);boite((x+l/2,Y0+(k+.5)*.32,TZ-.15),(l-.02,.30,.13+random.uniform(-.008,.008)),BC);x+=l
def garde(a,b_):
    a,b_=Vector(a),Vector(b_);n=int((b_-a).length/.28);d=b_-a
    for k in range(n+1):
        p=a.lerp(b_,k/n)
        if k%7==0:barre(p,p+Vector((0,0,1.15)),.07,BO,6);tourne([(.10,0),(.12,.10),(.03,.24)],OR,p+Vector((0,0,1.12)),8)
        else:barre(p+Vector((0,0,.15)),p+Vector((0,0,1.0)),.022,FE,4)
    for h in(.15,1.03):barre(a+Vector((0,0,h)),b_+Vector((0,0,h)),.05,BO,6)
garde((X0,Y1,TZ),(X1,Y1,TZ));garde((X1,Y1,TZ),(X1,Y0,TZ))
def tableT(x,y,k):
    p=Vector((x,y,TZ));tourne([(.30,0),(.06,.06),(.05,.70),(.55,.72),(.60,.75),(.60,.79),(.0,.79)],BO,p,22)
    for j in range(3):
        a=j*2.1+k;q=p+Vector((math.cos(a)*1.0,math.sin(a)*1.0,0));tourne([(.20,.44),(.23,.47),(.22,.50),(0,.50)],VO[k%3],q,14);[barre(q+Vector((math.cos(b_)*.20,math.sin(b_)*.20,0)),q+Vector((math.cos(b_)*.13,math.sin(b_)*.13,.45)),.022,FE,4) for b_ in(0,1.57,3.14,4.71)]
        if j<2:
            u=Vector((math.cos(a),math.sin(a),0));v=Vector((-u.y,u.x,0));[barre(q+u*.18+v*s,q+u*.27+v*s*1.1+Vector((0,0,1.0)),.022,FE,4) for s in(-.15,.15)];barre(q+u*.27-v*.17+Vector((0,0,1.)),q+u*.27+v*.17+Vector((0,0,1.)),.03,BO,5);barre(q+u*.24-v*.17+Vector((0,0,.78)),q+u*.24+v*.17+Vector((0,0,.78)),.02,BO,5)
    tourne([(.03,0),(.09,.02),(.10,.17),(.03,.24)],LA,p+Vector((0,.05,.79)),8);tourne([(.05,0),(.075,.06),(.07,.22),(.03,.28),(.035,.36)],VO[0],p+Vector((.25,-.1,.79)),12)
    for a in(.6,2.6,4.4):tourne([(.035,0),(.05,.10),(.04,.10),(.03,.02)],OR,p+Vector((math.cos(a)*.36,math.sin(a)*.36,.79)),10)
    LP.append(p+Vector((0,-.5,1.35)))
def para(x,y,m,h=2.7,r=1.9):
    p=Vector((x,y,TZ));barre(p,p+Vector((0,0,h+.25)),.045,BC,7);V=[tuple(p+Vector((0,0,h+.15)))];n=40
    for q in range(1,6):
        for k in range(n):a=2*math.pi*k/n;rr=r*q/5*(1-.07*(q/5)*(1-abs(math.cos(a*4)))*1.6);V.append(tuple(p+Vector((math.cos(a)*rr,math.sin(a)*rr,h+.15-.62*(q/5)**1.5))))
    F=[(0,1+k,1+(k+1)%n) for k in range(n)]+[(1+(q-1)*n+k,1+q*n+k,1+q*n+(k+1)%n,1+(q-1)*n+(k+1)%n) for q in range(1,5) for k in range(n)];me=mk(V,F,m,True);uv=me.uv_layers.new(name='UVMap')
    for lp in me.loops:v=me.vertices[lp.vertex_index].co;uv.data[lp.index].uv=(((math.atan2(v.y-y,v.x-x)/(2*math.pi))%1)*8*.8 if 0 else ((math.atan2(v.y-y,v.x-x)+math.pi)/(2*math.pi))*6.4,0)
    put(me);tourne([(.05,0),(.07,.1),(.01,.22)],OR,p+Vector((0,0,h+.2)),8)
for k,(x,y) in enumerate(((-16.2,32.8),(-11.4,33.2),(-6.0,32.6),(-13.6,29.4),(-8.2,28.9),(-18.5,29.3),(-6.2,24.6),(-11.6,24.9),(-16.8,25.2),(-9.0,21.6),(-14.4,21.5))):tableT(x,y,k)
TAP=[bruite('tap%d'%i,a,b_,5,.95,.3,.01) for i,(a,b_) in enumerate((((.17,.030,.035),(.27,.055,.055)),((.33,.20,.09),(.46,.31,.15)),((.035,.085,.11),(.060,.14,.17)),((.40,.33,.24),(.55,.47,.35))))]
para(-16.2,33.4,ET[0]);para(-6.0,33.2,ET[1]);para(-11.6,25.4,etoffe('et9',(.70,.40,.10),(.80,.72,.55),.8),2.8,2.0)
def pot(x,y,k,s=1.,z=TZ):tourne([(.24,0),(.34,.45),(.38,.5),(.34,.52)],CR[0],(x,y,z),12,s);put(COU[k],(x,y,z+.55*s),(0,0,x),(.52*s,.52*s,.72*s))
for k,x in enumerate(np.linspace(X0+1,X1-.5,12)):pot(x,Y1-.45,(0,1,2,0,1)[k%5],random.uniform(.75,1.15))
for k,y in enumerate((24,26.4,28.8,31)):pot(X1-.45,y,(1,0,2,1)[k],1.)
for x in(-20.5,-12,-3.4):barre((x,Y1-.1,TZ),(x,Y1-.1,TZ+3.3),.06,BO,7)
guirl((-20.5,Y1-.1,TZ+3.2),(-12,Y1-.1,TZ+3.2),12,.55);guirl((-12,Y1-.1,TZ+3.2),(-3.4,Y1-.1,TZ+3.2),12,.55)
p=Vector((-9.4,34.2,TZ)) # longue-vue de laiton sur trepied
for a in(0,2.1,4.2):barre(p+Vector((math.cos(a)*.5,math.sin(a)*.5,0)),p+Vector((0,0,1.25)),.03,BO,5)
for (x,y,l,w_,m1,m2) in((-16.5,25,6.5,4.2,TAP[0],TAP[1]),(-6.3,24.4,4.6,3.6,TAP[2],TAP[3])):boite((x,y,TZ+.005),(l,w_,.03),m1,.02);boite((x,y,TZ+.03),(l*.86,w_*.80,.012),m2,.02);boite((x,y,TZ+.04),(l*.72,w_*.6,.012),m1,.02)
for x in(-22.5,-18.2,-8.6,-4.0):barre((x,27.2,TZ),(x,27.2,TZ+3.0),.055,BO,7)
guirl((-22.5,27.2,TZ+2.9),(-18.2,27.2,TZ+2.9),7,.35);guirl((-18.2,27.2,TZ+2.9),(-8.6,27.2,TZ+2.9),13,.6);guirl((-8.6,27.2,TZ+2.9),(-4.0,27.2,TZ+2.9),7,.35)
d=Vector((-.45,1,.12)).normalized();tube([p+Vector((0,0,1.35))+d*t for t in(-.55,-.1,-.09,.35,.36,.75)],[.055,.055,.07,.07,.085,.085],OR,12)
ROU=bruite('chat',(.05,.045,.05),(.13,.12,.13),7,.9,.3,.01,(1,3,1)) # chat gris assis sur la balustrade
q=Vector((X1-.02,30.2,TZ+1.08));sph(q+Vector((0,0,.20)),(.11,.16,.21),ROU);sph(q+Vector((-.02,-.03,.46)),.098,ROU,16);[put(mk([tuple(q+Vector((s*.07-.02,-.03,.52))),tuple(q+Vector((s*.02-.02,-.03,.55))),tuple(q+Vector((s*.06-.02,-.03,.64)))],[(0,1,2)],ROU)) for s in(-1,1)];tube([q+Vector((.02,.12,.08)),q+Vector((.10,.22,-.08)),q+Vector((.12,.24,-.36)),q+Vector((.10,.18,-.52))],[.04,.038,.034,.02],ROU,8)
# toits a droite, tout pres
def voisin():
    w,d_=9.5,11.;z=9.6;boite((0,0,-10),(w,d_,10+z),CR[4]);h=5.2;pr=toit(w,-d_/2,d_/2,z,h,AR,BO,BC,.8,.7,77,1.25,None,.30)
    put(mk([(-w/2,-d_/2,z-.1),(w/2,-d_/2,z-.1),(w*.25,-d_/2,z+h*.44),(0,-d_/2,z+h-.25),(-w*.25,-d_/2,z+h*.44)],[(0,1,2,3,4)],CR[4]));put(WI[0],(0,-d_/2-.03,z+1.),(0,0,0),1.1)
    for s,y in((-1,-1.6),(-1,2.6)): # lucarnes cote gauche
        xx=-w*.27;zz=z+h*.34;boite((xx-.5,y,zz-.8),(2.2,1.7,2.3),CR[4]);put(WI[0],(xx-1.62,y,zz-.30),(0,0,-math.pi/2),.95)
        for sg in(-1,1):V=[(xx-2.0,y,zz+2.45),(xx+1.6,y,zz+2.45),(xx+1.6,y+sg*1.25,zz+1.35),(xx-2.0,y+sg*1.25,zz+1.35)];put(mk(V+[(a,b_,c_-.12) for a,b_,c_ in V],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],AR[1]))
    cheminee(2.0,3.,z+1.5,5.2);barre((-.0,-d_/2-.6,z+h+.1),(0,-d_/2-.6,z+h+2.2),.035,FE,5) # girouette : vaisseau
    b=Vector((0,-d_/2-.6,z+h+1.7));barre(b-Vector((.8,0,0)),b+Vector((.8,0,0)),.025,OR,5);o=sph(b+Vector((0,0,.52)),(.55,.05,.20),OR);put(mk([tuple(b+Vector(v)) for v in((-.45,0,.25),(.45,0,.25),(.32,0,.03),(-.28,0,.03))],[(0,1,2,3)],OR))
put(groupe(voisin),(13.6,30.5,0),(0,0,.10));HZ.append((13.6,30.5))
for i,x,y,rz in ((5,25.5,39,-.25),(10,20.5,50,.12),(1,31,55,-.2),(8,42,47,.1),(3,40,33,-.1)):put(MA[i][0],(x,y,-1.5 if i!=3 else .5),(0,0,rz));LP.append(Vector((x-5,y-6,4)));CHP.append((x+1,y,MA[i][3]+7))
# ---------- pitons-villes au loin
def piton(x,y,z1,r,sd,n):
    pic(x,y,-260,z1,r,sd,(random.uniform(-.2,.2)*r,0),.85,ROC,200,230,1.2,.10,1.,.34);FR=rayon();m=0;k=0
    while m<n and k<n*12:
        k+=1;a=random.uniform(0,6.28);q=r*.62*random.random()**.5;l,nn=FR(x+math.cos(a)*q,y+math.sin(a)*q*.8-r*.1,z1+120)
        if l is None or l.z<z1-r*1.3 or nn.z<.25 and random.random()<.7:continue
        put(MA[random.randrange(16)][0],l-Vector((0,0,1.5)),(0,0,random.uniform(-.8,.8)),random.uniform(.8,1.1));m+=1
random.seed(77)
PT=[(-165,520,40,33,3.1,16),(-330,800,120,40,5.2,14),(-52,640,66,34,7.7,16),(46,820,52,44,9.1,14),(-600,1100,190,64,11.3,8),(-215,1300,150,52,13.9,8),(170,1250,170,60,15.5,6),(-960,1700,300,110,17.1,0),(-20,1900,230,90,19.3,0),(-470,2100,260,100,21.7,0)]
for a in PT:piton(*a)
def beffroi(x,y,z,h,r): # phare-tour a cristal
    tourne([(r*1.5,-30),(r*1.3,0),(r,h*.1),(r*.72,h*.8),(r*1.3,h*.84),(r*1.3,h*.87),(r*.6,h*.88),(r*.6,h*.90)],CR[1],(x,y,z),28);tourne([(r*.5,h*.90),(r*.62,h*.95),(r*.5,h*1.0)],LA,(x,y,z),20);tourne([(r*.9,h*1.0),(r*.95,h*1.03),(r*.55,h*1.09),(r*.12,h*1.17),(.1,h*1.28)],TO[0],(x,y,z),24)
    for k in range(7):a=-1.2+k*.75;rr=r*(1-.28*k/7);put(WI[0],(x+math.sin(a)*rr*.98,y-math.cos(a)*rr*.98,z+h*(.12+.09*k)),(0,0,a),1.8)
beffroi(-56,636,68,64,6.5)
# ---------- lumieres
random.seed(1);LP.sort(key=lambda q:q.y)
for q in LP:
    if q.y<210:point(q+Vector((-.1,-.3,.1)),(26 if q.y<37 and q.z>9 else 150 if q.y<90 else 260+q.y),(1,.50,.17),.18)
soleil((.62,-.74,-.17),5.2,(1,.50,.34),.03)
json.dump({'chem':[px(p) for p in CHP],'nav':SHP,'phares':[px((-56,636,68+64*.95))]},open('/home/claude/m5/s17/pts.json','w'))
print('objets',len(sc.collection.objects),'lampes',len(LP),'scene',round(time.time()-t0),flush=True)
rendre('s17',W0)
if 'masque' in MASK:
    NV=[base('nav%d'%k) for k in range(4)]
    for k,(me,_) in enumerate(VX):
        for j in range(len(me.materials)):me.materials[j]=NV[k]
    masque('s17','masque',{'nav0':(1,0,0),'nav1':(0,1,0),'nav2':(0,0,1),'nav3':(0,1,0)});masque('s17','masque2',{'et':(1,0,0),'fl':(0,1,0)})
