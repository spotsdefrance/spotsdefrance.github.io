import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
# Ville des ponts sous la pluie : maisons empilees au-dessus d'un canal, viaducs habites, crepuscule bleu
CAMZ=21;cam.shift_y=.045;cam.angle=math.radians(66);co.location=(1.5,0,CAMZ);bg.inputs[0].default_value=(.20,.31,.52,1);bg.inputs[1].default_value=.42
def teinte(m,a=.46,b_=.55,v0=.65,v1=1.3): # variation de couleur par maison
    nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;oi=N(m,'ShaderNodeObjectInfo');h=N(m,'ShaderNodeHueSaturation');r=N(m,'ShaderNodeMapRange');r.inputs['To Min'].default_value=a;r.inputs['To Max'].default_value=b_;w_=N(m,'ShaderNodeMath');w_.operation='FRACT';k=N(m,'ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=7.31;L.new(oi.outputs['Random'],k.inputs[0]);L.new(k.outputs[0],w_.inputs[0]);r2=N(m,'ShaderNodeMapRange');r2.inputs['To Min'].default_value=v0;r2.inputs['To Max'].default_value=v1;L.new(w_.outputs[0],r2.inputs[0]);L.new(oi.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],h.inputs[0]);L.new(r2.outputs[0],h.inputs[2]);L.new(src,h.inputs[4]);L.new(h.outputs[0],b.inputs['Base Color']);return m
PI=bruite('pierre',(.085,.085,.095),(.24,.225,.215),.42,.55,.9,.12,(1,1,2.6))
CRP=[teinte(bruite('crepi%d'%i,a,b_,.7,.75,.4,.03)) for i,(a,b_) in enumerate((((.34,.25,.16),(.52,.41,.28)),((.30,.13,.09),(.46,.23,.16)),((.14,.20,.24),(.25,.34,.38)),((.42,.38,.32),(.60,.55,.47))))]
BO=bruite('bois',(.022,.013,.009),(.075,.045,.030),1.6,.5,.6,.05);VO=[base('vo%d'%i,c_,.5) for i,c_ in enumerate(((.03,.10,.09),(.14,.03,.025),(.035,.06,.13)))]
TU=bruite('tuile',(.085,.040,.034),(.24,.105,.075),.9,.30,.5,.06,(1,1,2.))
nt=TU.node_tree;L=nt.links;tc=[n for n in nt.nodes if n.type=='TEX_COORD'][0];br=N(TU,'ShaderNodeTexBrick',Scale=1.);br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.55,.55,.55,1);br.inputs['Mortar'].default_value=(0,0,0,1);br.inputs['Brick Width'].default_value=.42;br.inputs['Row Height'].default_value=.38;br.inputs['Mortar Size'].default_value=.035;cx=N(TU,'ShaderNodeSeparateXYZ');cy=N(TU,'ShaderNodeCombineXYZ');L.new(tc.outputs['Object'],cx.inputs[0]);L.new(cx.outputs[1],cy.inputs[0]);L.new(cx.outputs[2],cy.inputs[1]);L.new(cy.outputs[0],br.inputs['Vector']);b=nt.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;mm=N(TU,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.75;L.new(old,mm.inputs[6]);L.new(br.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(TU,'ShaderNodeBump',Strength=.7,Distance=.06);L.new(br.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);teinte(TU,.42,.62,.55,1.35)
F1=base('fen1',(.9,.6,.3),.3,(1,.50,.16),1.45);F0=base('fen0',(.02,.03,.045),.08)
F2=base('fen2',(.05,.05,.06),.15,(1,.56,.20),1.6);nt=F2.node_tree;oi=N(F2,'ShaderNodeObjectInfo');g_=N(F2,'ShaderNodeMath');g_.operation='GREATER_THAN';g_.inputs[1].default_value=.5;nt.links.new(oi.outputs['Random'],g_.inputs[0]);g2=N(F2,'ShaderNodeMath');g2.operation='MULTIPLY';g2.inputs[1].default_value=1.15;nt.links.new(g_.outputs[0],g2.inputs[0]);nt.links.new(g2.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Strength'])
LA=base('la',(1,.7,.35),.5,(1,.52,.17),9);FE=base('fer',(.015,.016,.018),.4)
def pignon(w,y0,y1,z,h,mt,mm_,e=.55): # toit a deux pans + pignons
    V=[(-w/2-e,y0-e,z-.55),(0,y0-e,z+h),(w/2+e,y0-e,z-.55),(-w/2-e,y1+e,z-.55),(0,y1+e,z+h),(w/2+e,y1+e,z-.55)];V+=[(x,y,zz-.28) for x,y,zz in V]
    put(mk(V,[(0,1,4,3),(1,2,5,4),(9,10,7,6),(10,11,8,7),(0,6,7,1),(1,7,8,2),(4,10,9,3),(5,11,10,4),(3,9,6,0),(2,8,11,5)],mt))
    for y in(y0,y1):put(mk([(-w/2,y,z-.1),(w/2,y,z-.1),(0,y,z+h-.25)],[(0,1,2)],mm_))
def fenetre(x,y,z,w,h,vo,lum):
    boite((x,y,z),(w,.12,h),lum);boite((x,y-.06,z+h*.5-.03),(w,.14,.07),BO);boite((x,y-.06,z),(.07,.14,h),BO)
    for s in(-1,1):boite((x+s*(w/2+.06),y-.05,z-.06),(.13,.24,h+.12),BO)
    boite((x,y-.12,z-.16),(w+.35,.42,.14),BO);boite((x,y-.05,z+h),(w+.3,.25,.14),BO)
    if vo:
        for s in(-1,1):boite((x+s*(w/2+.14+w*.24),y-.1,z),(w*.46,.09,h),vo)
def maison(i):
    random.seed(300+i);w=random.uniform(6.2,9.2);d=10;n=random.choice((3,3,4,4,5));cr=CRP[i%4];vo=random.choice(VO+[None]);he=3.35;y=0;z=0
    def f():
        nonlocal y,z
        boite((0,d/2,-6),(w,d,6+he+.3),PI);col=random.random()<.75
        nf=2 if w<7 else 3
        boite((w*.24,-.06,.1),(1.5,.2,2.5),BO);boite((w*.24,-.12,2.65),(1.9,.5,.2),BO)
        for k in range(nf-1):fenetre(-w*.26+k*w*.26*(nf>2),-.05,.95,1.25,1.5,None,random.choice((F1,F2,F0)))
        for e in range(1,n):
            y-=.38;z=e*he+.3;boite((0,(y+d)/2,z),(w+(0 if e<2 else .1),d-y,he),cr);boite((0,(y+d)/2,z-.12),(w+.35,d-y+.25,.30),BO)
            for k in range(int(w/1.1)+1):boite((-w/2+k*w/int(w/1.1),y-.05,z-.35),(.2,.6,.22),BO)
            if col: # colombages
                for x in np.linspace(-w/2+.1,w/2-.1,nf+1):boite((x,y-.02,z),(.22,.14,he),BO)
                for s in(-1,1):
                    a=(s*(w/2-.15),y-.05,z+.15);b_=(s*(w/2-w/nf*.42),y-.05,z+he-.2);barre(a,b_,.09,BO,4)
                boite((0,y-.02,z+he*.96),(w,.12,.2),BO)
            for k in range(nf):fenetre(-w/2+(k+.5)*w/nf,y-.05,z+.85,min(1.35,w/nf*.5),1.65,vo if not col else None,random.choice((F1,F2,F2,F0)))
            for s in(-1,1):
                for yy in(2.5,6.5):boite((s*(w/2+.05),yy,z+.9),(.12,1.2,1.5),random.choice((F1,F0,F2,F0)))
            if random.random()<.25 and e==1: # enseigne et bac a fleurs
                boite((w/2-.9,y-.9,z+1.2),(.1,1.0,.8),VO[1])
        z+=he;h=w*random.uniform(.85,1.25);pignon(w,y,d,z,h,TU,cr);fenetre(0,y-.05,z+h*.18,1.0,1.4,None,random.choice((F1,F2)))
        cxx=random.choice((-1,1))*w*.25;boite((cxx,d*.6,z),(1.1,1.3,h*.95+1.0),PI);boite((cxx,d*.6,z+h*.95+1),(1.35,1.55,.25),PI)
        for q in(-.25,.25):tourne([(.17,0),(.14,.8)],TU,(cxx+q,d*.6,z+h*.95+1.2),8)
        if random.random()<.6: # lucarne sur le cote
            for s in(-1,1):boite((s*w*.30,d*.45,z+h*.10),(1.5,1.5,h*.42),cr);boite((s*(w*.30+.76),d*.45,z+h*.22),(.1,.9,1.1),random.choice((F1,F2)))
    return groupe(f),w
MA=[maison(i) for i in range(16)]
xc=lambda y:13*math.sin(y/115.+.2)-3+max(0,y-250)*.04
LARG=lambda y:21+3*math.sin(y/37.)
random.seed(77)
def rang(cote,ec,z,y0,y1,zmin=None,sk=0.): # file de maisons le long du canal
    y=y0
    while y<y1:
        me,w=random.choice(MA);s=random.uniform(.92,1.12);w*=s
        yy=y+w/2;x=xc(yy)+cote*(LARG(yy)+ec+random.uniform(-.5,.5));dx=(xc(yy+4)-xc(yy-4))/8;a=math.atan2(1,dx) # tangente
        rz=(-math.pi/2 if cote<0 else math.pi/2);rz=rz-(math.atan(dx));rz={-1:math.pi/2,1:-math.pi/2}[cote]-math.atan(dx)
        if random.random()>=sk:put(me,(x,yy,z+random.uniform(-.8,.8)),(0,0,rz),s)
        y+=w+random.uniform(-.1,.5)
# quais, murs et terrasses
def terrasse(cote,ec0,ec1,z,m,zb=-3,n=150,y0=2,y1=480):
    V=[];F=[]
    for i in range(n):
        y=y0+(y1-y0)*i/(n-1);x=xc(y)+cote*(LARG(y)+ec0);x2=xc(y)+cote*(LARG(y)+ec1);V+=[(x,y,zb),(x,y,z),(x2,y,z)]
    for i in range(n-1):
        b=i*3;q=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2)];F+=q
    put(mk(V,F,m))
PA=bruite('pave',(.035,.036,.042),(.12,.12,.125),2.4,.16,.8,.05)
NIV=[(0,2.2),(17,15.5),(33,31),(50,47),(68,64)]
for c_ in(-1,1):
    terrasse(c_,-5.5,1.5,2.2,PA)
    for k,(ec,z) in enumerate(NIV[1:]):terrasse(c_,ec-3.6,ec+2,z,PI,z-20);
    for k,(ec,z) in enumerate(NIV):
        rang(c_,ec,z,(17 if c_<0 else 24)+k*5,440-k*20,sk=.04)
        # parapet
        if k:
            for i in range(130):
                y=14+i*3.2;boite((xc(y)+c_*(LARG(y)+ec-3.5),y,z),(.4,2.9,1.0),PI)
# eau
EAU=bruite('eau',(.006,.012,.018),(.012,.022,.030),.05,.085,.05,.10);put(mk([(-200,-5,0),(200,-5,0),(200,700,0),(-200,700,0)],[(0,1,2,3)],EAU))
CI=base('ci',(0,0,0),1,(.42,.50,.66),.62);o=put(mk([(-600,640,-20),(600,640,-20),(600,640,420),(-600,640,420)],[(0,1,2,3)],CI));o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False
# viaducs habites
def viaduc(y,zt,ep,na,x0,x1,rayon_=.80,mais=True,sd=0):
    V=[];F=[];pas=(x1-x0)/na;nx=na*28+1;zl=[]
    for i in range(nx):
        x=x0+(x1-x0)*i/(nx-1);u=((x-x0)/pas)%1;v=abs(u-.5)*2;R_=pas*.5*rayon_;q=abs(u-.5)*pas;zl.append(zt-3.0-R_*1.15+math.sqrt(max(0,1-(q/R_)**2))*R_*1.15 if q<R_ else -4)
    for i in range(nx):
        x=x0+(x1-x0)*i/(nx-1)
        for yy in(y-ep/2,y+ep/2):V+=[(x,yy,zl[i]),(x,yy,zt)]
    for i in range(nx-1):
        a=i*4;b=a+4;F+=[(a,b,b+1,a+1),(b+2,a+2,a+3,b+3),(a+1,b+1,b+3,a+3),(a+2,b+2,b,a)]
    put(mk(V,F,PI));boite(((x0+x1)/2,y-ep/2-.25,zt-.9),(x1-x0,.7,.8),PI);boite(((x0+x1)/2,y-ep/2-.2,zt),(x1-x0,.45,1.1),PI)
    for k in range(na+1): # contreforts
        x=x0+k*pas;boite((x,y-ep/2-.5,-4),(pas*(1-rayon_)*.8,1.6,zt+1),PI);boite((x,y-ep/2-.5,zt-3),(pas*(1-rayon_)*1.15,2.2,.8),PI)
    if mais:
        random.seed(900+sd);x=x0+2
        while x<x1-3:
            me,w=random.choice(MA);s=random.uniform(.85,1.0);w*=s
            if random.random()>.10:put(me,(x+w/2,y-ep/2+2.3,zt),(0,0,0),s)
            x+=w+.1
    for k in range(int((x1-x0)/9)):q=Vector((x0+4+k*9,y-ep/2-.1,zt+1.1));lamp(q,1.0,2.6)
LP=[]
def lampion():
    tourne([(.16,0),(.10,.4),(.06,1)],FE,n=8);tourne([(.05,1),(.05,1.02)],FE,n=8)
def lamp(p,s=1.,h=3.6,ferme=True):
    p=Vector(p);barre(p,p+Vector((0,0,h)),.07*s,FE,6);tourne([(.10,0),(.26,.10),(.34,.72),(.10,.86)],LA,p+Vector((0,0,h)),8,s,False);tourne([(.45,.80),(.05,1.22),(.02,1.45)],FE,p+Vector((0,0,h)),8,s,False);LP.append(p+Vector((0,0,h+.4)))
viaduc(150,31,13,4,-75,92,.80,True,1);viaduc(262,52,15,5,-100,120,.80,True,2)
# passerelles plus fines et proches, une seule arche
def petitpont(y,z,l,fl):
    xm=xc(y);V=[];n=40
    for i in range(n+1):
        u=i/n;x=xm-l/2+l*u;zz=z+fl*math.sin(math.pi*u);e=.8+5*abs(2*u-1)**2.6
        for yy,q in((-2,0),(2,0),(2,-e),(-2,-e)):V.append((x,y+yy,zz+q))
    put(mk(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)],PI))
    for i in range(n):
        u=(i+.5)/n;x=xm-l/2+l*u;zz=z+fl*math.sin(math.pi*u)
        for yy in(-1.85,1.85):boite((x,y+yy,zz-.1),(l/n+.05,.3,1.15),PI)
    for u in(.2,.5,.8):lamp((xm-l/2+l*u,y-1.85,z+fl*math.sin(math.pi*u)+1),1.,2.4)
petitpont(92,3.0,46,4.6)
for y in range(26,330,17):
    for c_ in(-1,1):lamp((xc(y)+c_*(LARG(y)-4.6),y+(c_>0)*7,2.2),1.15,3.8)
# barques
def barque(p,rz,s=1,tau=True):
    def f():
        V=[];n=20
        for i in range(n+1):
            u=i/n*2-1;w=1.35*(1-abs(u)**2.6)**.8+.02;z=.55+.75*abs(u)**3
            V+=[(-w,u*5.2,z),(-w*.75,u*5.0,-.35),(w*.75,u*5.0,-.35),(w,u*5.2,z)]
        put(mk(V,[(i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1) for i in range(n) for j in range(3)],BO,True));put(mk([(v[0]*.97,v[1]*.97,.35) for v in V[0::4]]+[(v[0]*.97,v[1]*.97,.35) for v in V[3::4]],[(i,i+1,n+2+i,n+1+i) for i in range(n)],BO))
        if tau:
            V=[(1.25*math.cos(math.pi*k/10),y,.55+1.5*math.sin(math.pi*k/10)) for y in(-1.8,2.6) for k in range(11)];put(mk(V,[(k,k+1,12+k,11+k) for k in range(10)],VO[int(p[1])%3],True))
    put(groupe(f),p,(0,0,rz),s)
for k,(y,c_,d_) in enumerate(((34,-1,8.0),(47,1,8.4),(60,-1,7.6),(74,1,7.8),(110,-1,7.6),(122,1,8.),(190,1,8.),(205,-1,8))):barque((xc(y)+c_*(LARG(y)-d_),y,.0),.05*c_-math.atan((xc(y+4)-xc(y-4))/8),1.15,k%3!=2);
barque((xc(56)+2.5,58,0),.35,1.1,True);q=Vector((xc(56)+3.8,54.5,1.0));lamp(q,.8,1.2)
# grande tour de l'horloge et cathedrale au fond
def fleche(x,y,r,h,ht,n=8,sm=False):
    pr=[(r*1.1,0),(r*1.1,h*.10),(r,h*.11),(r*.96,h*.45),(r*1.08,h*.46),(r*1.05,h*.49),(r*.92,h*.50),(r*.88,h*.93),(r*1.12,h*.955),(r*1.12,h)];tourne(pr,PI,(x,y,0),n,1,sm,ph=math.pi/8);tourne([(r*1.18,h),(r*.72,h+ht*.22),(r*.36,h+ht*.58),(.12,h+ht),(.05,h+ht*1.10)],TU,(x,y,0),n,1,sm,ph=math.pi/8)
    for hh in(.2,.32,.58,.70,.84):
        for k in range(n):
            a=2*math.pi*(k+.0)/n;u=Vector((math.cos(a),math.sin(a),0))
            if u.y<.3:boite(Vector((x,y,h*hh))+u*r*.90,(.9,r*.20,h*.055),F1 if random.random()<.72 else F0,a)
random.seed(4);TX,TY=xc(400)+2,430
fleche(TX,TY,17,132,64);
for dx,dy,r,h,t in((-30,6,9,96,44),(30,6,9,96,44),(-52,24,8,72,38),(54,24,8,76,36),(-17,-14,6.5,80,34),(18,-14,6.5,80,34),(-80,40,11,88,46),(86,44,12,96,50)):fleche(TX+dx,TY+dy,r,h,t)
boite((TX,TY+10,0),(110,26,58),PI)
CAD=base('cad',(1,.9,.7),.5,(1,.72,.36),1.9);o=tourne([(.01,0),(9.6,0)],CAD,(TX,TY-17.6,116),64);o.rotation_euler=(math.pi/2,0,0)
o=tourne([(9.6,-.2),(9.6,.8),(10.8,.8),(10.8,-.2)],FE,(TX,TY-17.4,116),64);o.rotation_euler=(math.pi/2,0,0)
for k in range(12):a=k*math.pi/6;p=Vector((TX,TY-18.3,116));u=Vector((math.sin(a),0,math.cos(a)));barre(p+u*7.4,p+u*9.0,.35,FE,4)
for a,l,r in((-.55,8.0,.38),(1.15,5.4,.55)):u=Vector((math.sin(a),0,math.cos(a)));barre((TX,TY-18.5,116),Vector((TX,TY-18.5,116))+u*l,r,FE,4)
# lumieres
random.seed(1);LP.sort(key=lambda q:q.y)
for q in LP:
    if q.y<200:point(q+Vector((0,-.3,.1)),150+q.y*2.4,(1,.50,.17),.25)
print('lampes',len(LP))
soleil((-.25,.55,-.80),.55,(.50,.66,1),.6);soleil((.1,-.75,-.42),.55,(.62,.62,.85),.5)
rendre('s11',W0)
