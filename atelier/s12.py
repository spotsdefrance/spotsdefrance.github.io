import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
# Cratere-lagon au matin : village de chaux en terrasses, port, ile au phare, cascades, arche geante sur la mer
CAMZ=52.5;cam.shift_y=-.062;cam.angle=math.radians(66);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.36,.58,1,1);bg.inputs[1].default_value=.62
CX,CY,R0=32,345,232
def ann(a,b):return (a-b+180)%360-180
def larg(th): # largeur de la pente habitee
    s=abs(ann(th,-95));return 46+80*(1-min(1,max(0,(s-38)/62))**1.0) if s<135 else 46-24*min(1,(s-135)/20)
def pente(th):
    s=abs(ann(th,-95));u=min(1,max(0,(s-25)/75));return .365+.42*u+.10*min(1,max(0,(s-100)/30))
def haut(th): # hauteur de falaise au-dessus de la pente
    s=abs(ann(th,-95));h=175*min(1,max(0,(s-62)/60))**1.2+22*noise.noise(Vector((th/14.,3,1)))*min(1,s/90)
    if ann(th,-95)<0:h*=.72  # cote gauche plus bas : laisse entrer le soleil
    o=abs(ann(th,54));return h*min(1,max(0,(o-13.5)/7.))**.7 if o<21 else h
def rive(th):return R0+9*noise.noise(Vector((math.cos(math.radians(th))*2.3,math.sin(math.radians(th))*2.3,5)))+5*noise.noise(Vector((th/7.,1,2)))
def ouv(th):return min(1,max(0,(abs(ann(th,54))-11.5)/5.))
def terr(th,d):return (2.2+pente(th)*max(0,d-6)) # z du sol habite a d metres de la rive
def pos(th,d):
    r=rive(th)+d;a=math.radians(th);return Vector((CX+r*math.cos(a),CY+r*math.sin(a),terr(th,d)))
RO=roc_mat('roche',(.20,.135,.085),(.62,.47,.33),.055,(.13,.19,.060),.78,.22,.8,2.2,None,None,2.6)
SO=roc_mat('sol',(.30,.23,.15),(.58,.47,.33),.35,(.12,.17,.06),.55,.35,.5,.15)
def patine(m,k=.8): # strates colorees et coulures verticales
    nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=N(m,'ShaderNodeNewGeometry')
    for sc_,e0,e1,c0_,c1_ in(((.012,.012,.16),.34,.66,(.62,.40,.28),(1.18,1.06,.96)),((.10,.10,.010),.38,.60,(.60,.56,.52),(1.08,1.05,1.0))):
        mp=N(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=sc_;no=N(m,'ShaderNodeTexNoise',Scale=1.,Detail=6,Roughness=.6);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);rr=N(m,'ShaderNodeValToRGB');e=rr.color_ramp.elements;e[0].position=e0;e[1].position=e1;e[0].color=(*c0_,1);e[1].color=(*c1_,1);L.new(no.outputs[0],rr.inputs[0]);mx=N(m,'ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=k;L.new(src,mx.inputs[6]);L.new(rr.outputs[0],mx.inputs[7]);src=mx.outputs[2]
    L.new(src,b.inputs['Base Color'])
patine(RO)
def cratere():
    nt=1100;prof=[];V=[];F=[];M=230
    for i in range(nt):
        th=-95+360*i/nt;a=math.radians(th);rr=rive(th);L=larg(th);H=haut(th);o=ouv(th);p=pente(th);ct,st=math.cos(a),math.sin(a)
        for j in range(M):
            if j<20:d=-46+46*j/20;z=-16*(1-j/20)**1.3
            elif j<80:
                d=L*(j-20)/60;z=2.0*min(1,d/1.5)+p*max(0,d-6)+(.8*noise.noise(Vector((ct*30,st*30,d/9))) if d>6 else 0)
            elif j<200:
                u=(j-80)/120;zb=2+p*max(0,L-6);z=zb+H*u;q=Vector((ct*rr/60,st*rr/60,z/140));q2=Vector((ct*rr/17,st*rr/17,z/60));k=min(1,u*9)*min(1,H/60)
                rid=1-abs(noise.noise(q*2.1))*2.4;col=1-abs(noise.noise(Vector((ct*rr/11,st*rr/11,z/150))))*2.3;ba=noise.noise(Vector((noise.noise(q)*1.5,z/9.,3)))
                d=L+H*.20*u+k*(-20*rid*.8-26*noise.noise(q*.8)-7*col-4.5*ba-3.5*noise.fractal(q2*2,1,2.1,5))
            else:
                u=(j-200)/30;zb=2+p*max(0,L-6);z=zb+H+10*math.sin(min(1,u*2)*1.57)*(H>20)+ (9*noise.noise(Vector((ct*20,st*20,u*4))))*min(1,H/60)*min(1,u*3);d=L+H*.20+(180*u**1.5)
            if j>=20:z=z*o+(-14)*(1-o)
            V.append((CX+(rr+d)*ct,CY+(rr+d)*st,z))
    for i in range(nt):
        i2=(i+1)%nt;F+=[(i*M+j,i*M+j+1,i2*M+j+1,i2*M+j) for j in range(M-1)]
    put(mk(V,F,RO,True))
cratere()
# ---------- eau : couleur selon la profondeur
def lagon():
    m=base('lag',(.02,.3,.35),.06);m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33;nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];at=N(m,'ShaderNodeVertexColor');at.layer_name='c';L.new(at.outputs[0],b.inputs['Base Color'])
    g=N(m,'ShaderNodeNewGeometry');no=N(m,'ShaderNodeTexNoise',Scale=.35,Detail=5,Roughness=.6);mp=N(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.6,1.6,1);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);bp=N(m,'ShaderNodeBump',Strength=.22,Distance=.25);L.new(no.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    V=[];F=[];C=[];nx,ny=420,420
    for j in range(ny):
        y=70+4000*(j/(ny-1))**3+520*(j/(ny-1))
        for i in range(nx):
            x=(i/(nx-1)-.5)*2*(300+y*.75);V.append((x,y,0));dx,dy=x-CX,y-CY;r=math.hypot(dx,dy);th=math.degrees(math.atan2(dy,dx));e=rive(th)-r if abs(ann(th,54))>14 else 90
            e=min(e,math.hypot(x+78,y-292)-15) # haut-fond de l'ile
            e+=26*noise.noise(Vector((x/46,y/46,1)))+12*noise.noise(Vector((x/15,y/15,4)));k=min(1,max(0,e/85));k2=min(1,max(0,(r-R0-20)/700))
            a=np.array((.30,.62,.50));b_=np.array((.030,.40,.42));c3=np.array((.006,.135,.24));c4=np.array((.010,.075,.17))
            q=a+(b_-a)*min(1,k/.35) if k<.35 else b_+(c3-b_)*((k-.35)/.65);q=q+(c4-q)*k2
            if noise.noise(Vector((x/19,y/13,9)))>.28 and k<.8:q=q*.62
            C.append((*q,1))
    me=mk(V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m,True);ca=me.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.array(C,'f4').ravel());put(me)
lagon()
# ---------- materiaux du village
def teinte(m,a=.48,b_=.52,v0=.8,v1=1.1):
    nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;oi=N(m,'ShaderNodeObjectInfo');h=N(m,'ShaderNodeHueSaturation');r=N(m,'ShaderNodeMapRange');r.inputs['To Min'].default_value=a;r.inputs['To Max'].default_value=b_;w_=N(m,'ShaderNodeMath');w_.operation='FRACT';k=N(m,'ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=7.31;L.new(oi.outputs['Random'],k.inputs[0]);L.new(k.outputs[0],w_.inputs[0]);r2=N(m,'ShaderNodeMapRange');r2.inputs['To Min'].default_value=v0;r2.inputs['To Max'].default_value=v1;L.new(w_.outputs[0],r2.inputs[0]);L.new(oi.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],h.inputs[0]);L.new(r2.outputs[0],h.inputs[2]);L.new(src,h.inputs[4]);L.new(h.outputs[0],b.inputs['Base Color']);return m
CH=[teinte(bruite('ch%d'%i,a,b_,.55,.9,.35,.05,(1,1,.55),.30,.72)) for i,(a,b_) in enumerate((((.62,.57,.49),(.86,.83,.77)),((.62,.42,.26),(.82,.62,.42)),((.62,.36,.27),(.80,.53,.42)),((.60,.55,.47),(.84,.81,.75)),((.66,.55,.34),(.84,.74,.52))))]
PI=bruite('pi',(.24,.19,.14),(.58,.49,.38),.9,.9,.8,.08,(1,1,2.));DA=bruite('dalle',(.34,.25,.18),(.60,.49,.37),1.3,.9,.4,.03);TC=bruite('tc',(.36,.13,.065),(.62,.27,.14),1.2,.8,.5,.04)
BO=bruite('bois',(.10,.055,.03),(.27,.17,.10),1.6,.8,.6,.05);VE=[base('ve%d'%i,c_,.55) for i,c_ in enumerate(((.03,.20,.30),(.05,.27,.25),(.12,.20,.10),(.33,.09,.05),(.42,.40,.36)))]
def tuiles(nm,c1,c2,ro):
    m=bruite(nm,c1,c2,3.,ro,.3,.03);nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;tc=[n for n in nt.nodes if n.type=='TEX_COORD'][0];sp=N(m,'ShaderNodeSeparateXYZ');L.new(tc.outputs['Normal'],sp.inputs[0]);at=N(m,'ShaderNodeMath');at.operation='ARCTAN2';L.new(sp.outputs[0],at.inputs[0]);L.new(sp.outputs[1],at.inputs[1]);az=N(m,'ShaderNodeMath');az.operation='ARCSINE';L.new(sp.outputs[2],az.inputs[0]);cb=N(m,'ShaderNodeCombineXYZ');L.new(at.outputs[0],cb.inputs[0]);L.new(az.outputs[0],cb.inputs[1])
    br=N(m,'ShaderNodeTexBrick',Scale=1.);br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.62,.70,.74,1);br.inputs['Mortar'].default_value=(.35,.35,.35,1);br.inputs['Brick Width'].default_value=.155;br.inputs['Row Height'].default_value=.085;br.inputs['Mortar Size'].default_value=.006;L.new(cb.outputs[0],br.inputs['Vector']);mm=N(m,'ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.8;L.new(src,mm.inputs[6]);L.new(br.outputs[0],mm.inputs[7]);L.new(mm.outputs[2],b.inputs['Base Color']);bp=N(m,'ShaderNodeBump',Strength=.5,Distance=.03);L.new(br.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
DO=[tuiles('d0',(.020,.20,.24),(.055,.34,.36),.42),CH[0],tuiles('d2',(.45,.17,.08),(.66,.29,.15),.6)];VI=base('vi',(.02,.035,.05),.08);FER=base('fer',(.03,.03,.035),.5)
TI=[feuil('ti%d'%i,a,a,.35) for i,a in enumerate(((.80,.78,.72),(.72,.22,.12),(.10,.32,.46),(.80,.56,.16),(.62,.68,.72),(.60,.30,.36)))]
FE=[feuil('f0',(.045,.10,.025),(.16,.25,.06),.4),feuil('f1',(.08,.12,.06),(.22,.27,.15),.35),feuil('f2',(.020,.055,.018),(.055,.12,.035),.3)];BG=[feuil('b0',(.42,.02,.16),(.75,.08,.32),.45),feuil('b1',(.62,.16,.03),(.85,.36,.08),.45),feuil('b2',(.55,.45,.55),(.8,.75,.8),.45)]
def coins(w,d,r,n=4):
    P=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for k in range(n+1):a=math.radians(a0+90*k/n);P.append((sx*(w/2-r)+r*math.cos(a),sy*(d/2-r)+r*math.sin(a)))
    return P
def bloc(x,y,z,w,d,h,m,par=.75,r=.35,ba=0.): # volume enduit a angles arrondis, avec toit-terrasse et garde-corps
    A=coins(w+ba*2,d+ba*2,r);B=coins(w,d,r);C=coins(w-.12,d-.12,r);D=coins(w-.56,d-.56,max(.08,r-.2));n=len(A);V=[];lv=[(A,0),(B,h*.55),(B,h+par-.08),(C,h+par),(D,h+par),(D,h)]
    for P,zz in lv:V+=[(x+a,y+b,z+zz) for a,b in P]
    F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(lv)-1) for k in range(n)];put(mk(V,F,m));put(mk([(x+a,y+b,z+h+.02) for a,b in D],[tuple(range(n))],DA))
def cote(x,y,w,d,s): # repere d'une facade : centre, axe horizontal, normale
    return {0:((x,y-d/2),(1,0),(0,-1),w),1:((x+w/2,y),(0,1),(1,0),d),2:((x,y+d/2),(-1,0),(0,1),w),3:((x-w/2,y),(0,-1),(-1,0),d)}[s]
def ouverture(c_,u,z,w,h,mv,arc=True,volet=None,porte=False,bal=False):
    (cx,cy),t,n,_=c_;P=lambda a,b,e:(cx+t[0]*a+n[0]*e,cy+t[1]*a+n[1]*e,b)
    def pan(w,h,z,e,m,arc):
        L_=[(-w/2,z),(w/2,z)]+([(w/2*math.cos(math.pi*k/8),z+h-w/2+w/2*math.sin(math.pi*k/8)) for k in range(9)] if arc else [(w/2,z+h),(-w/2,z+h)]);put(mk([P(u+a,b,e) for a,b in L_],[tuple(range(len(L_)))],m))
        return L_
    L_=pan(w,h,z,.02,mv if porte else VI,arc)
    # encadrement en relief
    O=[(a*(1+.32/w),(b-z)*(1+.16/h)+z) if b>z else (a*(1+.32/w),b) for a,b in L_];n_=len(L_);V=[P(u+a,b,e) for Q,e in((L_,.015),(L_,.10),(O,.10),(O,0)) for a,b in Q];put(mk(V,[(i*n_+k,i*n_+(k+1)%n_,(i+1)*n_+(k+1)%n_,(i+1)*n_+k) for i in range(3) for k in range(n_)],CH[0]))
    if porte:
        for q in(-.18,.18):barre(P(u+q*w,z+.1,.05),P(u+q*w,z+h*.8,.05),.03,FER,4)
    else:
        barre(P(u,z,.05),P(u,z+h,.05),.035,mv,4);barre(P(u-w/2,z+h*.5,.05),P(u+w/2,z+h*.5,.05),.03,mv,4);q=P(u,z-.14,.16);boite(q,(w+.4 if t[0] else .36,.36 if t[0] else w+.4,.12),CH[0])
        if volet:
            for s in(-1,1):
                hh=h*(.78 if arc else 1);V=[P(u+s*(w/2+.18+a),z+b,e) for e in(.05,.12) for a,b in((0,0),(w*.48,0),(w*.48,hh),(0,hh))];put(mk(V,[(0,1,2,3),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],volet))
                for q in range(1,8):barre(P(u+s*(w/2+.2),z+hh*q/8,.125),P(u+s*(w/2+.16+w*.48),z+hh*q/8,.125),.018,volet,3)
    if bal:
        W_=w+1.2;q=P(u,z-.25,.55);boite(q,(W_ if t[0] else 1.1,1.1 if t[0] else W_,.16),BO)
        for a in np.linspace(-W_/2,W_/2,9):barre(P(u+a,z-.1,1.05),P(u+a,z+.85,1.05),.022,FER,4)
        for zz in(.85,.4):
            barre(P(u-W_/2,z+zz,1.05),P(u+W_/2,z+zz,1.05),.035,FER,4)
            for s in(-1,1):barre(P(u+s*W_/2,z+zz,0),P(u+s*W_/2,z+zz,1.05),.03,FER,4)
        for a in(-W_*.36,-W_*.1,W_*.3):pot(P(u+a,z-.08,.82),.17)
def touffe(p,r,m,n=60,l=.22,ap=.8): # petit bouquet de feuilles
    V=[];F=[]
    for _ in range(n):d=rv(.35);q=Vector(p)+Vector((d.x*r,d.y*r,d.z*r*ap))*random.random()**.4;feuille(V,F,q,(d+rv()*.8).normalized(),Vector((0,0,1)),l*random.uniform(.7,1.3),l*.36)
    put(mk(V,F,m))
def pot(p,s=.25,fl=None):
    tourne([(s*.6,0),(s*.9,s*1.3),(s*1.08,s*1.35),(s*1.08,s*1.6),(s*.8,s*1.6)],TC,p,10);touffe(Vector(p)+Vector((0,0,s*2.5)),s*1.7,fl or random.choice((FE[0],FE[0],BG[0],BG[1],FE[1])),42,s*.8)
def dome(x,y,z,r,m,h=1.):
    tourne([(r*1.06,0),(r*1.06,.35),(r,.38)]+[(r*math.cos(a),.38+r*h*math.sin(a)) for a in np.linspace(.02,1.50,12)]+[(.12,.38+r*h+.05),(.10,.38+r*h+.5),(.22,.38+r*h+.62),(.10,.38+r*h+.85),(.01,.38+r*h+1.3)],m,(x,y,z),28)
def linge(a,b_,n=6):
    a,b_=Vector(a),Vector(b_);d=(b_-a);L_=d.length;d.normalize();P=[a.lerp(b_,t)-Vector((0,0,.35*4*t*(1-t))) for t in np.linspace(0,1,12)];tube(P,[.018]*12,FER,4);u=.25
    while u<L_-1.:
        w=random.uniform(.5,1.1);h=random.uniform(.6,1.25);t=u/L_;V=[];sd=random.random()*9
        for i in range(6):
            for j in range(5):
                x=u+w*i/5;q=a+d*x-Vector((0,0,.35*4*(x/L_)*(1-x/L_)+h*j/4));V.append(q+d.cross(Vector((0,0,1)))*(.12*math.sin(i*1.4+sd)*(j/4)))
        put(mk(V,[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(5) for j in range(4)],random.choice(TI),True));u+=w+random.uniform(.12,.4)
def pergola(x,y,z,w,d,h=2.5,fl=None):
    for sx in(-1,1):
        for sy in(-1,1):barre((x+sx*w/2,y+sy*d/2,z),(x+sx*w/2,y+sy*d/2,z+h),.08,BO,6)
        barre((x+sx*w/2,y-d/2-.3,z+h),(x+sx*w/2,y+d/2+.3,z+h),.08,BO,4)
    for k in range(int(d/.5)+1):yy=y-d/2+k*d/int(d/.5);barre((x-w/2-.4,yy,z+h+.1),(x+w/2+.4,yy,z+h+.1),.05,BO,4)
    fl=fl or random.choice((FE[0],BG[0],BG[2]))
    for _ in range(int(w*d*1.3)):touffe((x+random.uniform(-.5,.5)*w,y+random.uniform(-.5,.5)*d,z+h+.25-random.random()**3*.5),.55,fl if random.random()<.72 else FE[0],46,.24,.5)
def table(x,y,z):
    tourne([(.5,.72),(.52,.76),(.01,.76)],CH[0],(x,y,z),14);barre((x,y,z),(x,y,z+.72),.05,FER,6);tourne([(.09,.76),(.11,.9),(.05,1.0),(.06,1.06)],TC,(x+.1,y,z),8)
    for a in(.6,3.5):
        q=Vector((x+math.cos(a)*.95,y+math.sin(a)*.95,z));boite(q+Vector((0,0,.42)),(.42,.42,.05),BO,a);
        for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):barre(q+Vector((i*.17,j*.17,0)),q+Vector((i*.17,j*.17,.42)),.025,BO,4)
        u=Vector((math.cos(a),math.sin(a),0))*.2;v=Vector((-u.y,u.x,0));put(mk([q+u-v+Vector((0,0,.45)),q+u+v+Vector((0,0,.45)),q+u*1.2+v+Vector((0,0,.95)),q+u*1.2-v+Vector((0,0,.95))],[(0,1,2,3)],BO))
def escalier(x,y,z,h,w,s=1,m=None): # escalier plein le long d'un mur, vers +x*s
    n=max(2,int(h/.2))
    for k in range(n):boite((x+s*(k*.29),y,z),(.30,w,h*(k+1)/n),m or CH[0])
def store(c_,u,z,w,m,p=1.6):
    (cx,cy),t,n,_=c_;V=[];nb=8
    for k in range(nb+1):
        a=u-w/2+w*k/nb
        for e,zz in((0,z),(p,z-.65),(p,z-.95)):V.append((cx+t[0]*a+n[0]*e,cy+t[1]*a+n[1]*e,zz))
    for k in range(nb):put(mk(V,[(k*3,k*3+1,k*3+4,k*3+3),(k*3+1,k*3+2,k*3+5,k*3+4)],m if k%2 else TI[0]))
def maison(i):
    random.seed(1200+i);w,d=random.uniform(6.2,9.4),random.uniform(6.2,8.6);m=CH[random.choice((0,0,3,3,0,1,2,4))];ve=random.choice(VE);h1=random.uniform(3.2,3.9);ty=i%6
    def garnir(x,y,z,w,d,h,bas,cs=(0,1,2,3)):
        for s in cs:
            c_=cote(x,y,w,d,s);W_=c_[3];nf=max(1,int(W_/2.6));pu=random.randrange(nf) if bas and (s in(0,random.randrange(4))) else -1
            for k in range(nf):
                u=-W_/2+(k+.5)*W_/nf+random.uniform(-.25,.25)
                if k==pu:
                    ouverture(c_,u,z+.05,1.2,2.35,ve,True,None,True)
                    if random.random()<.5:store(c_,u,z+3.0,2.4,random.choice(TI[1:]),1.4)
                    q=(c_[0][0]+c_[1][0]*(u+1.1)+c_[2][0]*.4,c_[0][1]+c_[1][1]*(u+1.1)+c_[2][1]*.4,z+.02);pot(q,.26)
                elif random.random()<.84:
                    b=(not bas) and random.random()<.3;ouverture(c_,u,z+(.45 if b else 1.05),.95,2.1 if b else random.uniform(1.25,1.55),ve,random.random()<.5,ve if random.random()<.6 else None,False,b)
    def toit(x,y,z,w,d,riche=True):
        q=random.random()
        if w>3.6 and d>3.6 and q<.42 and riche:pergola(x+random.uniform(-.1,.1)*w,y+random.uniform(-.1,.1)*d,z,w*.52,d*.5);table(x,y,z)
        elif q<.62:linge((x-w*.4,y-d*.3,z+1.7),(x+w*.38,y+d*.28,z+1.75));barre((x-w*.4,y-d*.3,z),(x-w*.4,y-d*.3,z+1.8),.04,BO,5);barre((x+w*.38,y+d*.28,z),(x+w*.38,y+d*.28,z+1.85),.04,BO,5)
        elif q<.74 and riche:table(x,y,z)
        for _ in range(random.randint(2,5)):
            s=random.choice((-1,1));e=random.choice((-1,1));pot((x+s*(w/2-.65),y+e*random.uniform(0,d/2-.6),z),random.uniform(.2,.36))
        if random.random()<.55:cx,cy=x+random.choice((-1,1))*(w/2-.8),y+random.choice((-1,1))*(d/2-.8);boite((cx,cy,z),(.7,.7,1.9),m);tourne([(.45,0),(.45,.12),(.22,.35),(.2,.7)],TC,(cx,cy,z+1.9),8)
        if random.random()<.35:tourne([(.5,0),(.62,.4),(.62,.9),(.5,1.2),(.16,1.3)],random.choice((TC,CH[0])),(x+w*.28,y-d*.25,z),14) # citerne
    def f():
        bloc(0,0,-5,w+.2,d+.2,5,PI,.02,.3,.25);bloc(0,0,0,w,d,h1,m,.02 if ty in(1,3) else .8,.4,.06);garnir(0,0,0,w,d,h1,True)
        if ty in(0,1,3,4,5):
            if ty==0:w2,d2,x2,y2=w*.55,d*.9,-w*.20,0
            elif ty==5:w2,d2,x2,y2=w*.6,d*.6,w*.18,d*.17
            elif ty==4:w2,d2,x2,y2=w*.48,d*.62,w*.24,-d*.14
            else:w2,d2,x2,y2=w*.96,d*.96,0,0
            h2=random.uniform(2.9,3.3);bloc(x2,y2,h1,w2,d2,h2,random.choice((m,m,CH[0])),.75 if ty!=3 else .1,.38);garnir(x2,y2,h1,w2,d2,h2,False)
            if ty==3:
                r=min(w2,d2)*.40;tourne([(r*1.08,0),(r*1.08,1.3)],CH[0],(x2,y2,h1+h2),12,1,False);dome(x2,y2,h1+h2+1.3,r*1.02,DO[i%3],.85)
                for k in range(6):a=k*math.pi/3;boite((x2+math.cos(a)*r*1.08,y2+math.sin(a)*r*1.08,h1+h2+.35),(.12,.42,.75),VI,a)
            elif ty==1:
                toit(x2,y2,h1+h2,w2,d2)
            else:
                toit(x2,y2,h1+h2,w2,d2,False)
                if ty==0:toit(w*.28,0,h1,w*.4,d*.9,False)
                if ty==5:toit(-w*.1,-d*.3,h1,w*.6,d*.34,False)
                if ty==4:toit(-w*.24,0,h1,w*.46,d*.85)
                if ty==4:escalier(-w*.1,d*.36,h1,h2+.1,.9,1,m)
        else:
            r=min(w,d)*.27;dome(-w*.22,-d*.1,h1,r,DO[(i//6)%3],1.);toit(w*.24,0,h1,w*.45,d*.8)
        if random.random()<.6:escalier(-w/2+.5,-d/2-.55,0,h1*.8,1.0,1,m)
        for _ in range(random.randint(0,2)): # bougainvillier qui grimpe
            s=random.randrange(4);c_=cote(0,0,w,d,s);u=random.choice((-1,1))*(c_[3]/2-.6);bm=random.choice((BG[0],BG[0],BG[1],FE[0]))
            for k in range(11):zz=h1*1.18*(k/10);touffe((c_[0][0]+c_[1][0]*(u+random.uniform(-.5,.5)*(k/6))+c_[2][0]*.15,c_[0][1]+c_[1][1]*(u+random.uniform(-.5,.5)*(k/6))+c_[2][1]*.15,zz),.35+.055*k,bm if k>3 else FE[0],62,.25)
    return groupe(f),max(w,d)
print('maisons');MA=[maison(i) for i in range(24)]
def cypres(h=9,r=.95):
    V=[];F=[]
    for _ in range(3600):
        t=random.random();a=random.uniform(0,6.283);q=r*(math.sin(math.pi*min(1,t*1.02)**.62)**.8)*random.uniform(.65,1.05)*(1+.18*math.sin(a*3+t*9));p=Vector((math.cos(a)*q,math.sin(a)*q,.5+t*h));feuille(V,F,p,Vector((math.cos(a)*.35,math.sin(a)*.35,1)).normalized(),Vector((math.cos(a),math.sin(a),0)),.42,.11)
    return mk(V,F,FE[2])
CY_=[cypres(random.uniform(8,11),random.uniform(.8,1.15)) for _ in range(3)]
def arbre(m,h,r):
    def f():
        tube([Vector((0,0,-.6)),Vector((.15,.05,h*.35)),Vector((-.1,.12,h*.7)),Vector((.1,0,h))],[.24,.17,.13,.08],BO,8)
        for a in(0,2.1,4.2):barre((0,.1,h*.6),(math.cos(a)*r*.6,math.sin(a)*r*.6,h*1.05),.06,BO,5)
    a=groupe(f);b=couronne(r,r*.9,2600,.30,m)
    def g():put(a);put(b,(0,0,h*.72))
    return groupe(g)
AR=[arbre(FE[1],2.3,2.0),arbre(FE[0],2.6,2.2),arbre(FE[1],1.9,1.6),arbre(BG[0],2.0,1.5)]
# ---------- implantation
random.seed(31);ST=[(9.,8,118,.0)] # ruelle-escalier principale : x,y0,y1
def ruelle(y):return 7.5+5.5*math.sin(y/27.+.4)
nb=0;d=11.
OCC=[]
def libre(p,r):
    return all((p.x-a)**2+(p.y-b)**2>(r+c_)**2 for a,b,c_ in OCC)
NEAR=[(-13.5,21,7,.12),(20.5,24,11,-.25),(-24,34,3,.3),(-7.5,40,4,-.1),(24.5,40,9,.2)]
for x,y,i,rz in NEAR:OCC.append((x,y,MA[i][1]*.55))
while d<118:
    th=-95-165
    while th<-95+136:
        me,w=MA[random.randrange(24)];s=random.uniform(.92,1.10);w*=s;da=math.degrees((w+random.uniform(.2,1.5))/(rive(th)+d));t=th+da/2;th+=da
        if d>larg(t)-3 or abs(ann(t,54))<20:continue
        if (ann(t,-95)<-112 or ann(t,-95)>0 and ann(t,-95)>126) and noise.noise(Vector((t/8.,d/40,7)))<.02:continue
        p=pos(t,d+random.uniform(-1.6,1.6));dd=math.hypot(p.x,p.y)
        if dd<17 or abs(p.x-ruelle(p.y))<w*.5+2.2 and p.y<125 or not libre(p,w*.46):continue
        rz=math.radians(t+90+random.choice((0,90,180,270))+random.uniform(-9,9));q=random.random()
        if q<.15: # jardin
            put(random.choice(AR+[AR[0]]),p,(0,0,random.uniform(0,6)),random.uniform(.9,1.5))
            if random.random()<.6:put(random.choice(CY_),p+Vector((2.2,1,0)),(0,0,0),random.uniform(.8,1.1))
            continue
        put(me,(p.x,p.y,p.z-.2+random.uniform(0,1.2)),(0,0,rz),s);nb+=1;OCC.append((p.x,p.y,w*.40))
        if random.random()<.30:e=random.uniform(0,6);put(random.choice(CY_+AR),(p.x+math.cos(e)*w*.68,p.y+math.sin(e)*w*.68,p.z-.4),(0,0,e),random.uniform(.7,1.15))
    d+=11.2
def solz(x,y):
    r=math.hypot(x-CX,y-CY);th=math.degrees(math.atan2(y-CY,x-CX));return terr(th,r-rive(th))
for x,y,i,rz in NEAR:put(MA[i][0],(x,y,solz(x,y)+.8),(0,0,rz),1.)
print('nb',nb)
# ruelle en escalier avec murets et pots
V=[];F=[]
y=6.
while y<122:
    x=ruelle(y);z=solz(x,y)+.35;boite((x,y,z-2.),(3.,.62,2.),DA)
    if int(y*2)%3==0:
        for s in(-1,1):boite((x+s*1.75,y,z-2),(.42,1.9,2.75),CH[0])
    if int(y*2)%17==0:pot((x+1.2,y,z),.3)
    y+=.6
for y in(20,37,58,80,103):put(random.choice(CY_),(ruelle(y)+random.choice((-2.9,2.9)),y,solz(ruelle(y),y)-.3),(0,0,y),1.05)
# quai, pontons, barques
V=[];F=[];n=220
for i in range(n+1):
    t=-95-100+205*i/n;a=math.radians(t);r=rive(t)
    for rr,z in((r-3.5,-3),(r-3.5,1.5),(r+7.5,1.7)):V.append((CX+rr*math.cos(a),CY+rr*math.sin(a),z))
for i in range(n):b=i*3;F+=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
put(mk(V,F,DA))
CO=[base('co%d'%i,c_,.45) for i,c_ in enumerate(((.75,.74,.70),(.05,.25,.42),(.62,.12,.07),(.80,.52,.12),(.06,.38,.36)))]
def barque(i,voile=False):
    def f():
        V=[];n=20;L_=3.4
        for k in range(n+1):
            u=k/n*2-1;w=1.05*(1-abs(u)**2.4)**.8+.02;z=.55+.65*abs(u)**3;V+=[(-w,u*L_,z),(-w*.7,u*L_*.95,-.3),(w*.7,u*L_*.95,-.3),(w,u*L_,z)]
        put(mk(V,[(a*4+j,(a+1)*4+j,(a+1)*4+j+1,a*4+j+1) for a in range(n) for j in range(3)],CO[i%5],True));put(mk([(v[0]*.95,v[1]*.96,.28) for v in V[0::4]]+[(v[0]*.95,v[1]*.96,.28) for v in V[3::4]],[(a,a+1,n+2+a,n+1+a) for a in range(n)],BO))
        tube([Vector((v[0],v[1],v[2])) for v in V[0::4]],[.06]*(n+1),CO[0],5);tube([Vector((v[0],v[1],v[2])) for v in V[3::4]],[.06]*(n+1),CO[0],5)
        for yy in(-1.3,.2,1.6):boite((0,yy,.42),(1.7,.32,.07),BO)
        if voile:barre((0,.6,.2),(0,.6,6.6),.07,BO,6);barre((0,.6,1.2),(0,-2.9,1.3),.05,BO,5);tube([Vector((.0,-t*3.3+.5,1.42+.05*math.sin(t*9))) for t in np.linspace(0,1,9)],[.16]*9,TI[0],7)
    return groupe(f)
BA=[barque(i,i%2==1) for i in range(8)]
for t,L_ in((-101.5,46),(-90,40),(-121,38),(-72,42),(-140,30),(-55,30)):
    a=math.radians(t);r=rive(t);u=Vector((math.cos(a),math.sin(a),0));v=Vector((-u.y,u.x,0));c0=Vector((CX,CY,0));n=int(L_/.5)
    for k in range(n):q=c0+u*(r-3-k*.5);boite(q+Vector((0,0,1.15+random.uniform(-.02,.02))),(.44,2.5,.1),BO,a)
    for k in range(0,n+1,8):
        for s in(-1,1):q=c0+u*(r-3-k*.5)+v*s*1.2;barre(q-Vector((0,0,2)),q+Vector((0,0,2.1)),.13,BO,6)
    for k in range(int(L_/5.5)):
        for s in(-1,1):
            if random.random()<.82:q=c0+u*(r-8-k*5.5)+v*s*(5.0+random.uniform(-.3,.5));put(random.choice(BA),(q.x,q.y,0),(0,0,a+random.uniform(-.1,.1)),random.uniform(.9,1.15))
for _ in range(26):
    t=random.uniform(-190,-5);r=rive(t)-random.uniform(16,85);a=math.radians(t);put(random.choice(BA),(CX+r*math.cos(a),CY+r*math.sin(a),0),(0,0,random.uniform(0,6)),random.uniform(1,1.3))
# auvents du marche sur le quai
for k in range(26):
    t=-128+k*2.9;a=math.radians(t);r=rive(t)+1.2;p=Vector((CX+r*math.cos(a),CY+r*math.sin(a),1.6))
    if random.random()<.7:
        def f():
            for i,j in((-1.4,-1),(1.4,-1),(1.4,1),(-1.4,1)):barre((i,j,0),(i,j,2.1),.05,BO,4)
            store(((0,1.2),(1,0),(0,-1),3),0,2.9,3.2,TI[1+k%5],2.5);boite((0,0,0),(2.4,1.2,.85),BO)
        put(groupe(f),p,(0,0,a+math.pi/2))
# ---------- ile au phare
IX,IY=-78,292
P=[Vector((IX+2*math.sin(z*.3),IY,z)) for z in np.linspace(-12,17,90)];roche(P,[19-(z+12)*.22+3*math.sin(z*.6) for z in np.linspace(-12,17,90)],RO,5.3,1.2,.12,260,.9)
bpy.context.view_layer.update();ry=rayon()
def pose_ile(me,dx,dy,rz,s=1.,e=.3):
    l,_=ry(IX+dx,IY+dy,60);
    if l:put(me,(l.x,l.y,l.z-e),(0,0,rz),s);return l
zt=max((ry(IX+a,IY+b,80)[0] or Vector((0,0,0))).z for a in(-3,0,3) for b in(-3,0,3))
def phare():
    tourne([(7.5,-6),(7.5,1.2),(7.9,1.3),(7.9,2.0),(7.2,2.0),(7.2,1.2)],PI,n=24,sm=False);tourne([(4.6,0),(4.1,8),(3.5,20),(3.15,30),(3.9,30.8),(4.6,31.2),(4.6,32),(4.3,32),(4.3,31.3)],CH[0],n=40);tourne([(4.02,9),(3.9,11.5)],DO[0],n=40);tourne([(3.72,17),(3.58,19.5)],DO[0],n=40)
    for k in range(20):a=k*math.pi/10;barre((4.45*math.cos(a),4.45*math.sin(a),32),(4.45*math.cos(a),4.45*math.sin(a),33.1),.05,FER,4)
    tourne([(4.45,33.05),(4.45,33.15)],FER,n=30);tourne([(2.4,31.3),(2.4,35)],VI,n=12,sm=False)
    for k in range(12):a=k*math.pi/6;barre((2.45*math.cos(a),2.45*math.sin(a),31.3),(2.45*math.cos(a),2.45*math.sin(a),35),.09,CH[0],4)
    dome(0,0,35,2.7,DO[0],.9)
    for z,a in((4,-1.6),(13,-1.2),(22,-1.9),(27,-1.3)):r=4.6-z*.05+.05;c_=((r*math.cos(a),r*math.sin(a)),(-math.sin(a),math.cos(a)),(math.cos(a),math.sin(a)),1);ouverture(c_,0,z,.9,1.7,VE[0])
put(groupe(phare),(IX,IY,zt-1.2),(0,0,0),1.12)
for dx,dy,i,rz in((-10,-5,2,.2),(9.5,-6,3,1.4),(1,-12.5,8,.1),(12,4,5,.5)):pose_ile(MA[i][0],dx,dy,rz,.85,.2)
for _ in range(26):
    a=random.uniform(0,6.283);r=random.uniform(7,16);pose_ile(random.choice(CY_+AR),math.cos(a)*r,math.sin(a)*r,a,random.uniform(.7,1.1),.3)
# pont de pierre de la rive gauche vers l'ile
def pont(a,b_,z0,z1,na,lar=3.2):
    a,b_=Vector(a),Vector(b_);L_=(b_-a).length;u=(b_-a)/L_;v=Vector((-u.y,u.x,0));n=na*24;V=[];F=[]
    for i in range(n+1):
        t=i/n;q=(t*na)%1 if i<n else 0;e=abs(q-.5)*2;R_=L_/na*.5*.82;top=z0+(z1-z0)*t+5*math.sin(math.pi*t);s=abs(q-.5)*L_/na;zb=top-1.2-R_*.95+(math.sqrt(max(0,1-(s/R_)**2))*R_*.95) if s<R_ else -4;p=a+u*L_*t
        for sg in(-1,1):V+=[tuple(p+v*sg*lar/2)[:2]+(max(-4,zb),),tuple(p+v*sg*lar/2)[:2]+(top,),tuple(p+v*sg*lar/2)[:2]+(top+.95,),tuple(p+v*sg*(lar/2-.35))[:2]+(top+.95,),tuple(p+v*sg*(lar/2-.35))[:2]+(top,)]
    for i in range(n):
        A=i*10;B=A+10
        for o in(0,5):F+=[(A+o+k,B+o+k,B+o+k+1,A+o+k+1) for k in range(4)]
        F+=[(A,A+5,B+5,B),(A+4,B+4,B+9,A+9)]
    put(mk(V,F,PI))
tp=pos(-170,2);pont((tp.x,tp.y,0),(IX-13,IY+2,0),2,7,9)
# piton du monastere
PIT=(62,556)
P=[];Q=[]
for i in range(300):t=i/299;P.append(Vector((PIT[0]+4*math.sin(t*5),PIT[1]+3*math.cos(t*4),-12+171*t)));Q.append(33*(1-.30*t+.05*math.sin(t*17))*(1 if t<.97 else .9))
roche(P,Q,RO,9.4,1.2,.07,340,.85)
# ---------- arche geante et piton
a=math.radians(54);u=Vector((math.cos(a),math.sin(a),0));v=Vector((-u.y,u.x,0));c0=Vector((CX,CY,0))+u*(R0+34)
arche(c0-v*76+Vector((0,0,-20)),c0+v*78+Vector((0,0,-20)),172,33,6.1,RO,320,420,.50,2.6,.07,.85)
for dx,dy,h,r,sd in((330,900,120,34,3.3),(520,1250,190,55,8.1),(250,1500,90,40,5.2)):pic(dx,dy,-10,h,r,sd,(4,3),.55,RO,160,200)
CON=[]
for i in range(4): # encorbellements de roche sous les maisons de falaise
    P=[Vector((.5*math.sin(z+i),0,-z)) for z in np.linspace(0,13,30)];o=roche(P,[5.6*(1-(z/13)**1.3*.86) for z in np.linspace(0,13,30)],RO,3.7+i*2.1,1.3,.10,60,.9);CON.append(o.data);bpy.data.objects.remove(o)
def console(p,a):put(CON[random.randrange(4)],p,(0,0,random.uniform(0,6)),(1.05,1.05,random.uniform(.7,1.2)))
# habitations troglodytes et maisons accrochees aux falaises
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();random.seed(9);nt_=0
for _ in range(1500):
    t=random.uniform(38,205)
    if abs(ann(t,54))<24:continue
    z=random.uniform(14,120)*random.uniform(.5,1);a=math.radians(t);dr=Vector((math.cos(a),math.sin(a),0));ok,loc,nn,ix,ob,_m=sc.ray_cast(dg,Vector((CX,CY,z))+dr*40,dr)
    if not ok or ob.data.materials[0]!=RO or nn.z>.75:continue
    g=noise.noise(Vector((t/9.,z/28.,2.)))
    if g<.05:continue
    if g>.20 and random.random()<.6:put(MA[random.randrange(24)][0],loc-dr*1.2-Vector((0,0,1.)),(0,0,a+math.pi/2+math.pi+random.uniform(-.2,.2)),.85);console(loc-dr*1.6-Vector((0,0,4.4)),a);nt_+=1
    else:
        nf=Vector((nn.x,nn.y,0)).normalized();tt=Vector((-nf.y,nf.x,0))
        w,h=random.uniform(1.4,2.2),random.uniform(2.2,3.4);q=loc+nf*.35;L_=[(-w/2,0),(w/2,0)]+[(w/2*math.cos(math.pi*k/8),h-w/2+w/2*math.sin(math.pi*k/8)) for k in range(9)];put(mk([q+tt*x+Vector((0,0,y)) for x,y in L_],[tuple(range(11))],VI));n_=11;O=[(x*1.35,y*1.12) for x,y in L_];put(mk([q+tt*x+nf*e+Vector((0,0,y)) for Q,e in((L_,0),(L_,.3),(O,.3),(O,-1.2)) for x,y in Q],[(i*n_+k,i*n_+(k+1)%n_,(i+1)*n_+(k+1)%n_,(i+1)*n_+k) for i in range(3) for k in range(n_)],CH[0]))
        if random.random()<.4:boite(q+nf*.6-Vector((0,0,.2)),(3.2,1.5,.2),BO,math.atan2(tt.y,tt.x));touffe(q+nf*.9+Vector((0,0,.2)),.8,random.choice((FE[0],BG[0])),60,.4)
        nt_+=1
print('falaise',nt_)
def monastere():
    random.seed(5)
    for (x,y,z,w,d,h) in((0,0,0,17,13,9),(-9,-3,0,9,10,6.5),(9.5,-2,0,8,11,7.5),(-2,-7.5,0,11,5,5),(4,2,9,10,9,4),(-14,1,0,6,8,4.5),(15,2,0,6,8,5)):
        m_=random.choice((CH[0],CH[0],CH[3],CH[1]));bloc(x,y,z-9 if z==0 else z,w,d,h+(9 if z==0 else 0),m_,.9,.4)
        for s in(0,1,3):
            c_=cote(x,y,w,d,s);nf=int(c_[3]/2.3)
            for e in range(int(h/3.)):
                for k in range(nf):
                    if random.random()<.85:ouverture(c_,-c_[3]/2+(k+.5)*c_[3]/nf,z+e*3.+.8,.95,1.7,VE[0],True)
    tourne([(4.9,13),(4.9,16.5),(5.2,16.6),(5.2,17)],CH[0],(4,2,0),16,1,False);dome(4,2,17,4.9,DO[0],1.05)
    for k in range(10):a=k*math.pi/5+.3;ouverture(((4+4.95*math.cos(a),2+4.95*math.sin(a)),(-math.sin(a),math.cos(a)),(math.cos(a),math.sin(a)),1),0,13.8,1.,2.1,VE[0])
    for x,y,z,r_ in((-9,-3,6.5,2.9),(9.5,-3,7.5,2.6),(-3,-7.5,5,1.7),(1,-7.5,5,1.7)):tourne([(r_*1.05,0),(r_*1.05,1.6)],CH[0],(x,y,z+.3),14,1,False);dome(x,y,z+1.9,r_,DO[0 if r_>2 else 2],1.)
    bloc(-5.5,3,9,3.6,3.6,11,CH[0],.3,.2) # clocher
    for s in range(4):
        c_=cote(-5.5,3,3.6,3.6,s);ouverture(c_,0,16.,1.5,2.8,VE[0])
    dome(-5.5,3,20.3,1.7,DO[0],1.2)
    for x,y,h_ in((-18,-3,1),(19,-3,1.1),(-6,-11,.8),(12,-9,.9),(6,-10.5,.8)):put(CY_[0],(x,y,-1.5),(0,0,x),h_)
MO=groupe(monastere)
def sommet(x0,x1,y0,y1,k=40):
    b_=None
    for i in range(k):
        for j in range(k):
            x,y=x0+(x1-x0)*i/k,y0+(y1-y0)*j/k;ok,l,nn,*_=sc.ray_cast(dg,Vector((x,y,500)),Vector((0,0,-1)))
            if ok and (b_ is None or l.z>b_.z):b_=l.copy()
    return b_
def ausol(x,y):
    ok,l,*_=sc.ray_cast(dg,Vector((x,y,500)),Vector((0,0,-1)));return l
MX,MY=PIT;l=ausol(MX,MY);put(MO,(MX,MY,l.z-1.),(0,0,.10),1.25);print('monastere',px((MX,MY,l.z)))
for dx,i in((-15,3),(14,9),(24,15),(-25,8)): # hameau du bord
    for dy in(-14,6):
        l=ausol(MX+dx,MY+dy)
        if l and l.z>120:put(MA[i][0],(l.x,l.y,l.z-1),(0,0,dx*.3),1.)
for x,y,k in((-150,560,14),(-215,470,12),(-20,615,10),(270,500,16)): # hameaux sur le bord de la falaise
    for q in range(k):
        l=ausol(x+random.gauss(0,26),y+random.gauss(0,14))
        if l and l.z>70:put(MA[random.randrange(24)][0],(l.x,l.y,l.z-1.2),(0,0,random.uniform(0,6)),1.1);put(random.choice(CY_),(l.x+6,l.y-3,l.z-1),(0,0,0),1.2)
# verdure des falaises et du bord
COU=[couronne(5,3.2,1500,.75,FE[i%2]) for i in range(4)]
for _ in range(2600):
    t=random.uniform(25,215);a=math.radians(t);r=rive(t)+random.uniform(0,150);x,y=CX+r*math.cos(a),CY+r*math.sin(a);ok,loc,nn,ix,ob,_m=sc.ray_cast(dg,Vector((x,y,400)),Vector((0,0,-1)))
    if ok and nn.z>.62 and loc.z>5 and ob.data.materials[0]==RO:put(random.choice(COU),loc-Vector((0,0,.8)),(0,0,random.uniform(0,6)),random.uniform(.4,1.25))
# cascades : on releve le point haut de chute
import json
CA=[]
for t,w in((132,11.),(118,6.),(104,17.),(147,7.)):
    a=math.radians(t);dr=Vector((math.cos(a),math.sin(a),0));best=None;zmax=8+.95*haut(t)
    ok,loc,nn,*_=sc.ray_cast(dg,Vector((CX,CY,zmax*.86))+dr*30,dr)
    if ok:
        lo=loc-dr*3;pt=px(lo);pb=px((lo.x,lo.y,0.));CA.append((pt[0],pt[1],pb[0],pb[1],w*1478/lo.y,pt[2]))
        boite(lo+dr*2.2-Vector((0,0,1.2)),(w*1.0,6,1.0),RO,a+math.pi/2)
ECU=base('ecu',(.42,.60,.60),.25)
for t,w in((104,15.),(132,11.)): # ruisseaux jusqu'au lagon
    V=[]
    for k in range(24):
        d=34-k*1.6;q=pos(t+.5*math.sin(k*.5),d);a=math.radians(t);v=Vector((-math.sin(a),math.cos(a),0))*w*(.42+.05*math.sin(k*1.1));V+=[tuple(q+v+Vector((0,0,.75))),tuple(q-v+Vector((0,0,.75)))]
    put(mk(V,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(23)],ECU,True))
json.dump(CA,open('s12/chutes.json','w'));print('chutes',CA)
soleil((.62,.60,-.60),4.7,(1,.84,.64),.012)
if W0!=['geo']:rendre('s12',W0)
