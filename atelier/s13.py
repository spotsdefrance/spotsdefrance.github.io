import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v']
for _f in('lib.src','lib2.src','lib3.src'):exec(open(_f).read())
import json
# Village de chalets sous la neige, lac gele, viaduc du petit train, aiguille a l'observatoire, lune immense
CAMZ=65.5;SH=-.012;cam.shift_y=SH;cam.angle=math.radians(64);co.location=(0,0,CAMZ);bg.inputs[0].default_value=(.13,.20,.46,1);bg.inputs[1].default_value=.62
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(min(1,max(0,(v-a)/(b-a))))
xs=lambda y:2+10*math.sin(y/38.+.25) # rue
LX,LY,LA_,LB=34,262,112,62;VY=332 # lac
def base_(y):u=min(1,max(0,y/208.));return 49.5-47.5*(u**1.15*(1-u**6)+u**6*(1-(1-u)**2))
def hf(x,y,det=True):
    z=base_(y);ex=abs(x-xs(min(y,200))*(1-ss(150,240,y)))-(16+30*ss(40,220,y)+42*ss(180,260,y));k=.30+.28*ss(100,300,y)
    if ex>0:z+=k*(math.sqrt(ex*ex+144)-12)*(1.15 if x<0 else .95)
    if y>300:z+=.42*min(150,max(0,y-335-.12*abs(x)))*ss(335,460,y)
    for mx_ in(-186,232):z+=33*math.exp(-((x-mx_)/40)**2-((y-VY)/24)**2)
    if y>420:z+=ss(420,1100,y)*(20+(150-45*math.exp(-((x-330)/300)**2))*crete(x/420.,y/420.,5,3.7)*(.55+.45*ss(60,420,abs(x-90))))
    if det:z+=.55*noise.noise(Vector((x/9,y/9,3)))+.18*noise.noise(Vector((x/2.3,y/2.3,7)))+1.8*noise.noise(Vector((x/31,y/31,1)))*ss(18,50,abs(x-xs(y)))
    d=abs(x-xs(y))
    if y<205:z-=.42*(1-ss(1.9,3.3,d))-.25*math.exp(-((d-3.8)/.8)**2)
    e=((x-LX)/LA_)**2+((y-LY)/LB)**2+.10*noise.noise(Vector((x/22,y/22,9)))
    if e<1.6:z=z*ss(.93,1.55,e)+(-1.2 if e<.93 else .15)*(1-ss(.93,1.55,e))
    return z
NEI=bruite('neige',(.72,.77,.86),(.88,.90,.95),.35,.75,.5,.12);NEI2=bruite('neige2',(.78,.82,.90),(.90,.92,.96),1.4,.7,.35,.05)
def terrain_mat():
    m=roc_mat('mont',(.035,.038,.050),(.15,.15,.18),.05,(.80,.84,.92),.40,.22,.9,2.5,None,None,1.);return m
MT=terrain_mat()
sol(hf,NEI,3,440,460,520,.98)
def loin(): # grandes montagnes : maillage a part, roche et neige
    grille(lambda x,y:hf(x,y,False)-1.0+(5*noise.fractal(Vector((x/26,y/26,2)),1,2.1,4) if y>470 else -2),MT,-1700,1700,430,2300,520,330)
loin()
# chaine lointaine en aiguilles
for x,y,h,r,sd in((-660,1500,560,240,2.2),(-430,1900,520,200,5.1),(-190,1750,640,170,7.7),(840,1900,560,240,6.6),(1080,1600,640,250,9.2),(-900,1700,700,260,4.4)):pic(x,y,-20,h,r,sd,(20,0),1.05,MT,240,220,1.4,.05,1.15,.004)
# ---------- materiaux
def teinte(m,a=.47,b_=.53,v0=.65,v1=1.25):
    nt=m.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;oi=N(m,'ShaderNodeObjectInfo');h=N(m,'ShaderNodeHueSaturation');r=N(m,'ShaderNodeMapRange');r.inputs['To Min'].default_value=a;r.inputs['To Max'].default_value=b_;w_=N(m,'ShaderNodeMath');w_.operation='FRACT';k=N(m,'ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=7.31;L.new(oi.outputs['Random'],k.inputs[0]);L.new(k.outputs[0],w_.inputs[0]);r2=N(m,'ShaderNodeMapRange');r2.inputs['To Min'].default_value=v0;r2.inputs['To Max'].default_value=v1;L.new(w_.outputs[0],r2.inputs[0]);L.new(oi.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],h.inputs[0]);L.new(r2.outputs[0],h.inputs[2]);L.new(src,h.inputs[4]);L.new(h.outputs[0],b.inputs['Base Color']);return m
BO=teinte(bruite('bois',(.10,.045,.022),(.30,.16,.085),1.3,.75,.6,.05,(.35,1,3.5)));BF=bruite('boisf',(.035,.018,.011),(.10,.055,.032),1.8,.7,.5,.04);PI=bruite('pi',(.12,.115,.12),(.36,.34,.33),1.0,.85,.9,.10,(1,1,1.8));CR=teinte(bruite('cr',(.50,.44,.36),(.68,.62,.53),1.,.85,.3,.03),.48,.52,.8,1.1)
F1=base('fen1',(.9,.6,.3),.3,(1,.49,.15),1.9);F0=base('fen0',(.02,.03,.045),.08);F3=base('fen3',(.9,.6,.3),.3,(1,.60,.27),1.5)
F2=base('fen2',(.05,.05,.06),.15,(1,.52,.17),1.6);nt=F2.node_tree;oi=N(F2,'ShaderNodeObjectInfo');g_=N(F2,'ShaderNodeMath');g_.operation='GREATER_THAN';g_.inputs[1].default_value=.42;nt.links.new(oi.outputs['Random'],g_.inputs[0]);g2=N(F2,'ShaderNodeMath');g2.operation='MULTIPLY';g2.inputs[1].default_value=1.6;nt.links.new(g_.outputs[0],g2.inputs[0]);nt.links.new(g2.outputs[0],nt.nodes['Principled BSDF'].inputs['Emission Strength'])
LAM=base('la',(1,.7,.35),.5,(1,.50,.16),10);AMP=base('amp',(1,.7,.35),.5,(1,.55,.20),6);FER=base('fer',(.02,.02,.024),.45);GL=base('gl',(.70,.82,.95),.12);VO=[base('vo%d'%i,c_,.55) for i,c_ in enumerate(((.05,.13,.09),(.24,.035,.03),(.05,.08,.17),(.20,.11,.05)))];SAP=bruite('sap',(.010,.024,.018),(.030,.060,.040),1.5,.9,.6,.08)
FE=[feuil('ff',(.02,.05,.03),(.05,.10,.05),.3)]
def lourd(w,L_,h,z,y0,ep=.55,sd=0,nx=22,ny=16,m=None): # neige epaisse sur un toit a deux pans (faitage le long de y)
    V=[];F=[]
    for j in range(ny+1):
        v=j/ny*2-1
        for i in range(nx+1):
            u=i/nx*2-1;x=u*w/2;y=y0+(v+1)/2*L_;b=max(0,1-abs(u)**14)**.5*max(0,1-abs(v)**12)**.5;t=ep*b*(1+.35*noise.noise(Vector((x*.45+sd,y*.45,sd)))-.10*(1-abs(u)))
            zz=z+h*(1-math.sqrt(u*u+.006)+.077);V.append((x,y+.10*noise.noise(Vector((x,sd,v)))*abs(v)**6,zz+t))
    nx1=nx+1;F=[(j*nx1+i,j*nx1+i+1,(j+1)*nx1+i+1,(j+1)*nx1+i) for j in range(ny) for i in range(nx)];put(mk(V,F,m or NEI2,True))
def toit(w,y0,y1,z,h,mm_,e=1.25,sd=0,ep=.55): # charpente debordante + neige
    W=w+2*e;k=h/(w/2);zb=z-k*e;H=h+k*e;Y0,Y1=y0-e*1.05,y1+e*.8;T=.26
    V=[(-W/2,Y0,zb),(0,Y0,zb+H),(W/2,Y0,zb),(-W/2,Y1,zb),(0,Y1,zb+H),(W/2,Y1,zb)];V+=[(x,y,q-T) for x,y,q in V]
    put(mk(V,[(0,1,4,3),(1,2,5,4),(9,10,7,6),(10,11,8,7),(0,6,7,1),(1,7,8,2),(4,10,9,3),(5,11,10,4),(3,9,6,0),(2,8,11,5)],BF));lourd(W+.16,Y1-Y0+.12,H,zb,Y0-.06,ep,sd)
    for y in(y0,y1):put(mk([(-w/2,y,z-.1),(w/2,y,z-.1),(0,y,z+h-.1)],[(0,1,2)],mm_))
    for s in(-1,1): # poutres de rive et glacons
        for q in(.25,.62):barre((s*W/2*q,Y0+.1,zb+H*(1-q)-.38),(s*W/2*q,y0+.2,zb+H*(1-q)-.38),.11,BF,4)
        n=int((Y1-Y0)/.42)
        for i in range(n):
            if random.random()<.55:l=random.uniform(.15,.75);tourne([(.045,0),(.03,-l*.5),(.003,-l)],GL,(s*(W/2-.02),Y0+.3+i*(Y1-Y0-.5)/n,zb-.14),5)
        for i in range(int(w/.8)):
            if random.random()<.4:x=-w/2+i*.8;l=random.uniform(.12,.5);tourne([(.04,0),(.003,-l)],GL,(x,Y0+.04,zb+H*(1-abs(x)/(W/2))-T-.02),5)
def fen(x,y,z,w,h,vo,lum,s=-1): # s=-1 : facade vers -y, +1 : vers +y
    boite((x,y,z),(w,.10,h),lum);boite((x,y+s*.05,z+h*.52),(w,.10,.06),BF);boite((x,y+s*.05,z),(.06,.10,h),BF)
    for q in(-1,1):boite((x+q*(w/2+.06),y+s*.05,z-.06),(.12,.18,h+.12),BF)
    boite((x,y+s*.05,z+h),(w+.28,.2,.12),BF);boite((x,y+s*.13,z-.14),(w+.4,.36,.12),BF);boite((x,y+s*.15,z-.02),(w+.34,.30,.10),NEI2)
    if vo:
        for q in(-1,1):boite((x+q*(w/2+.15+w*.26),y+s*.06,z),(w*.48,.07,h),vo)
def fenc(x,y,z,d,h,vo,lum,s): # facade laterale
    boite((x,y,z),(.10,d,h),lum);boite((x+s*.05,y,z+h*.52),(.10,d,.06),BF);boite((x+s*.05,y,z),(.10,.06,h),BF)
    for q in(-1,1):boite((x+s*.05,y+q*(d/2+.06),z-.06),(.18,.12,h+.12),BF)
    boite((x+s*.12,y,z-.14),(.34,d+.4,.12),BF);boite((x+s*.13,y,z-.02),(.3,d+.34,.1),NEI2);boite((x+s*.05,y,z+h),(.2,d+.28,.12),BF)
    if vo:
        for q in(-1,1):boite((x+s*.06,y+q*(d/2+.15+d*.26),z),(.07,d*.48,h),vo)
CHE=[]
def chalet(i):
    random.seed(500+i);w=random.uniform(8.,11.5);d=random.uniform(9.5,13);n=random.choice((2,2,3,3));he=2.75;vo=random.choice(VO+[None]);guir=i%3==0;ch=[]
    def f():
        boite((0,0,-6),(w+.5,d+.5,6.0),PI);boite((0,0,0),(w+.1,d+.1,he),PI if i%2 else CR);m0=BO
        for s in(-1,1): # rez-de-chaussee
            boite((w*.18,s*(d/2+.06),0),(1.35,.14,2.2),BF);boite((w*.18,s*(d/2+.10),1.2),(.55,.12,.6),F1);boite((w*.18,s*(d/2+.6),2.35),(2.,1.2,.10),BF);boite((w*.18,s*(d/2+.6),2.45),(2.05,1.25,.24),NEI2)
            fen(-w*.24,s*(d/2+.06),.85,1.3,1.25,vo,random.choice((F1,F1,F2)),s);
            if w>9.5:fen(w*.40,s*(d/2+.06),.85,.8,1.1,None,random.choice((F1,F2,F0)),s)
        for e in range(1,n):
            z=e*he;boite((0,0,z),(w,d,he),m0)
            for q in range(1,int(he/.34)):
                for s in(-1,1):boite((0,s*d/2,z+q*.34),(w+.06,.08,.05),BF);boite((s*w/2,0,z+q*.34),(.08,d+.06,.05),BF)
            for sx in(-1,1):
                for sy in(-1,1):boite((sx*w/2,sy*d/2,z),(.34,.34,he),BF)
            for s in(-1,1):
                nf=3 if w>9.5 else 2
                for k in range(nf):fen(-w/2+(k+.5)*w/nf,s*(d/2+.04),z+.75,1.15,1.35,vo,random.choice((F1,F1,F2,F0,F3)),s)
                # balcon
                yy=s*(d/2+.75);boite((0,yy,z-.12),(w+.3,1.5,.14),BF);yb=s*(d/2+1.45)
                for q in range(int(w/.32)+1):
                    x=-w/2+q*w/int(w/.32);boite((x,yb,z),(.15,.05,.85),BO)
                boite((0,yb,z+.86),(w+.3,.14,.10),BF);boite((0,yb,z+.95),(w+.3,.22,.13),NEI2);boite((0,yb,z+.02),(w+.2,.08,.08),BF)
                for sx in(-1,1):boite((sx*(w/2+.05),yb,z),(.16,.16,he if e<n-1 else 2.2),BF)
        for s in(-1,1):
            for yy in(-d*.25,d*.22):
                for e in range(n):
                    if random.random()<.8:fenc(s*(w/2+.06),yy,e*he+.8,1.1,1.25,vo,random.choice((F1,F2,F0,F1)),s)
        z=n*he;h=w*.5*random.uniform(.56,.78);toit(w,-d/2,d/2,z,h,BO,1.35,i*3.1,random.uniform(.45,.72))
        for s in(-1,1):fen(0,s*(d/2+.04),z+.35,1.3,1.35,None,random.choice((F1,F1,F3)),s)
        if guir: # guirlande le long du toit
            for s in(-1,1):
                for q in np.linspace(.04,1,13):bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(s*(w/2+1.3)*q,-d/2-1.48,z+h*(1-q*(w/2+1.3)/(w/2))-.34-.10*math.sin(q*30)),segments=6,ring_count=4);bpy.context.object.data.materials.append(AMP)
        cx,cy=random.choice((-1,1))*w*.22,random.uniform(-.1,.25)*d;zt=z+h*(1-.44)+1.7;boite((cx,cy,z),(1.05,1.05,zt-z),PI);boite((cx,cy,zt),(1.35,1.35,.16),PI)
        for a in(-.4,.4):boite((cx+a,cy,zt+.16),(.16,1.0,.45),PI)
        boite((cx,cy,zt+.6),(1.3,1.3,.12),PI);tourne([(.80,0),(.78,.18),(.5,.34),(.01,.40)],NEI2,(cx,cy,zt+.72),12);ch.append((cx,cy,zt+.7))
        if random.random()<.7: # lucarne eclairee
            for s in(-1,1):
                if random.random()<.6:
                    x=s*w*.30;zz=z+h*.42;boite((x,d*.12,zz-.8),(2.2,1.9,1.9),BO);fenc(x+s*1.12,d*.12,zz-.02,1.,.9,None,F1,s);boite((x+s*.15,d*.12,zz+1.1),(2.9,2.5,.12),BF);lourd(2.9,2.6,.25,zz+1.2,d*.12-1.3,.42,i,8,8)
        # tas de bois, luge, banc
        for a in range(9):
            for b in range(4):put(BU,(-w/2-.55,-d*.3+a*.27,.15+b*.25),(0,0,0),1.)
        boite((-w/2-.55,-d*.3+1.1,1.18),(1.2,2.7,.24),NEI2)
    b_=tourne([(.13,-.5),(.13,.5),(.01,.5)],BF,n=7);b_.rotation_euler=(0,math.pi/2,0);BU=groupe(lambda:None) if 0 else b_.data;b_.data.transform(Euler((0,math.pi/2,0)).to_matrix().to_4x4());bpy.data.objects.remove(b_)
    me=groupe(f);return me,max(w,d),ch[0],n*he
print('chalets');MA=[chalet(i) for i in range(14)]
# ---------- sapins charges de neige
def sapin(sd,h=11,tiers=11,nn=26):
    random.seed(sd);V=[];F=[];FN=[];mi=[]
    def jupe(z0,r,dz,k,mat,up,jag):
        b=len(V);ph=random.uniform(0,6);V.append((0,0,z0+dz+up))
        for j,(q,dd) in enumerate(((.45,.50),(1.,1.))):
            for i in range(nn):
                a=ph+2*math.pi*i/nn;rr=r*q*(1+(jag*(.5 if i%2 else -.5)+random.uniform(-.10,.10))*(j>0));V.append((math.cos(a)*rr,math.sin(a)*rr,z0+dz*(1-dd)+up-(.10*r if i%2 and j else 0)+random.uniform(-.03,.03)*r))
        for i in range(nn):
            F.append((b,b+1+i,b+1+(i+1)%nn));mi.append(mat);F.append((b+1+i,b+1+nn+i,b+1+nn+(i+1)%nn,b+1+(i+1)%nn));mi.append(mat)
    for t in range(tiers):
        u=t/(tiers-1);z=h*(.08+.80*u);r=h*.235*(1-u)**.85+.22;dz=h*.17*(1-u*.45);jupe(z,r,dz,0,0,0,.42);jupe(z+.02*h,r*.86,dz*.93,0,1,.10,.55)
    me=mk(V,F,SAP);me.materials.append(NEI2);me.polygons.foreach_set('material_index',mi);return me
SA=[sapin(40+i,11,random.choice((10,11,12))) for i in range(5)]
# ---------- lampadaires, bancs
LP=[]
def lamp(p,s=1.,h=3.4,lum=True):
    p=Vector(p);barre(p-Vector((0,0,.5)),p+Vector((0,0,h)),.065*s,FER,6);tourne([(.10,0),(.24,.10),(.31,.68),(.10,.82)],LAM,p+Vector((0,0,h)),8,s,False);tourne([(.44,.76),(.08,1.12),(.02,1.3)],FER,p+Vector((0,0,h)),8,s,False);tourne([(.46,.80),(.40,.98),(.14,1.24),(.01,1.30)],NEI2,p+Vector((0,0,h)),10,s)
    if lum:LP.append(p+Vector((0,0,h+.4)))
# ---------- implantation
random.seed(21);OCC=[];CHEM=[]
def pose(i,x,y,rz,s=1.):
    me,w,(cx,cy,cz),H_=MA[i];z=min(hf(x+a,y+b) for a in(-3,0,3) for b in(-3,0,3))+.7;put(me,(x,y,z),(0,0,rz),s);OCC.append((x,y,w*.56*s));CHEM.append((x+(cx*math.cos(rz)-cy*math.sin(rz))*s,y+(cx*math.sin(rz)+cy*math.cos(rz))*s,z+cz*s+.9,w));return z
for x,y,i,rz in((-13.5,20,0,.22),(24.5,25,5,-.30),(-26,37,8,.5),(42,40,3,-.12)):pose(i,x,y,rz)
for y in range(16,64,8):OCC.append((xs(y)-1,y,6.5));
NF=len(OCC)
libre=lambda x,y,r:all((x-a)**2+(y-b)**2>(r+c_)**2 for a,b,c_ in OCC)
EGL=(xs(128)+21,136);OCC.append((*EGL,13.));PLA=(xs(112)-3,112)
for off in(12.5,29.,45.,64.,84.,106.,130.):
    for sd in(-1,1):
        y=34.+random.uniform(0,9)
        while y<(232 if off>60 else 186):
            i=random.randrange(14);x=xs(y)+sd*(off+random.uniform(-2,2.5)+max(0,y-140)*.10);s=random.uniform(.9,1.08);w=MA[i][1]*s
            e=((x-LX)/LA_)**2+((y-LY)/LB)**2
            if libre(x,y,w*.55) and e>1.45 and random.random()<(.93 if off<50 else .62) and math.hypot(x,y)>30:pose(i,x,y,random.choice((0,0,0,math.pi/2*sd,math.pi/2))+sd*random.uniform(-.1,.45),s)
            y+=w*random.uniform(1.0,1.35)
print('chalets poses',len(OCC))
# chalets isoles autour du lac et sur les pentes
for x,y in((-88,236),(-104,262),(-80,300),(158,240),(170,268),(150,205),(182,222),(-128,232),(-140,275),(205,262),(-118,206),(196,300)):
    if libre(x,y,7):pose(random.randrange(14),x,y,random.uniform(-.5,.5))
# eglise a bulbe
def eglise():
    boite((0,8,-5),(12,24,5),PI);boite((0,8,0),(11,22,8.5),CR);toit(11,-3,19,8.5,7.5,CR,.7,4.4,.6)
    for y in(1,6,11,16):
        for s in(-1,1):
            boite((s*5.55,y,2.2),(.12,1.3,3.6),F3);boite((s*5.6,y,5.8),(.2,1.5,.2),PI);boite((s*5.75,y+2.5,0),(.8,.9,6.5),PI)
    boite((0,-5.2,-5),(6.6,6.6,29),CR)
    for z in(0,9.5,17.6,23.8):boite((0,-5.2,z),(7.1,7.1,.4),PI);boite((0,-5.2,z+.4),(7.0,7.0,.10),NEI2)
    for a in range(4):
        q=Vector((math.sin(a*math.pi/2),-math.cos(a*math.pi/2),0));c_=Vector((0,-5.2,0))+q*3.34
        o=boite(c_+Vector((0,0,18.8)),(1.7,.12,3.4),F1,a*math.pi/2);o=boite(c_+Vector((0,0,4.4)),(1.1,.12,2.6),F3,a*math.pi/2)
        cd=tourne([(.01,0),(1.35,0)],CAD,c_+q*.05+Vector((0,0,14.4)),32);cd.rotation_euler=(math.pi/2,0,a*math.pi/2);cd=tourne([(1.35,-.06),(1.35,.12),(1.6,.12),(1.6,-.06)],BF,c_+q*.05+Vector((0,0,14.4)),32);cd.rotation_euler=(math.pi/2,0,a*math.pi/2)
        t=Vector((-q.y,q.x,0))
        for an,l in((.5,.75),(2.3,1.1)):barre(c_+q*.14+Vector((0,0,14.4)),c_+q*.14+Vector((0,0,14.4+math.cos(an)*l))+t*math.sin(an)*l,.05,FER,4)
    boite((0,-8.7,0),(2.2,.2,3.6),BF);tourne([(1.0,0),(.98,.1)],F3,(0,-8.6,7.2),20).rotation_euler=(math.pi/2,0,0)
    bu=[(4.3,24.2),(3.9,25.0),(3.1,25.6),(3.0,26.2),(3.9,27.4),(4.15,28.7),(3.7,30.2),(2.5,31.6),(1.3,32.8),(.8,33.8),(.75,35.2),(1.2,35.6),(1.25,36.2),(.6,37.1),(.18,38.0),(.10,41.0)];tourne(bu,VO[0],(0,-5.2,0),24);tourne([(r_*1.03+.05,z+.05) for r_,z in bu if 30<z<37.5],NEI2,(0,-5.2,0),24)
    tourne([(.01,40.6),(.34,41),(.01,41.4)],LAI,(0,-5.2,0),12);barre((0,-5.2,41),(0,-5.2,43),.05,FER,5);barre((-.9,-5.2,42.4),(.9,-5.2,42.4),.05,FER,5);boite((.75,-5.2,42.2),(.7,.05,.45),FER)
LAI=base('lai',(.6,.4,.15),.3);CAD=base('cad',(1,.9,.7),.5,(1,.74,.42),1.7);put(groupe(eglise),(EGL[0],EGL[1],hf(*EGL)+.4),(0,0,.16))
# place : grand sapin illumine et fontaine gelee
px_,py_=PLA;zp=hf(px_,py_);put(SA[0],(px_,py_,zp-.2),(0,0,1),1.45);random.seed(3)
for k in range(150):
    t=random.random()**.8;a=k*2.4;r_=11*1.45*.235*(1-t)**.85*1.0+.35;bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(px_+math.cos(a)*r_,py_+math.sin(a)*r_,zp+16*(.09+.80*t)),segments=6,ring_count=4);bpy.context.object.data.materials.append(AMP if k%4 else base('rg',(1,.3,.2),.5,(1,.13,.06),5) if k==0 else AMP)
tourne([(.0,0),(.55,.1),(.12,.6),(.02,1.1)],LAM,(px_,py_,zp+16.2),5,1.1,False)
# rue : lampes, barrieres, guirlandes de lanternes tendues
for k,y in enumerate(np.arange(26,206,14.5)):sd=1 if k%2 else -1;x=xs(y)+sd*3.7;lamp((x,y,hf(x,y)),1.1)
def guirlande(a,b_,n=11,fl=1.4):
    P=[Vector(a).lerp(Vector(b_),t)-Vector((0,0,fl*4*t*(1-t))) for t in np.linspace(0,1,n*2+1)];tube(P,[.022]*len(P),FER,4)
    for p in P[1::2]:bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=p-Vector((0,0,.2)),segments=8,ring_count=6);bpy.context.object.data.materials.append(AMP)
for y in(50,66,84,100):x=xs(y);z=hf(x,y);guirlande((x-6.5,y,z+7.2),(x+6.5,y+1.5,z+7.0));LP.append(Vector((x,y,z+5.4)))
for y0,y1,sd in((24,60,1),(70,104,-1),(140,186,1),(150,200,-1)): # clotures
    y=y0;q=None
    while y<y1:
        x=xs(y)+sd*4.9;p=Vector((x,y,hf(x,y)));boite(p-Vector((0,0,.4)),(.14,.14,1.45),BF);boite(p+Vector((0,0,1.05)),(.22,.22,.12),NEI2)
        if q:
            for h_ in(.45,.85):barre(q+Vector((0,0,h_)),p+Vector((0,0,h_)),.05,BF,4)
        q=p;y+=1.9
# lac : glace, patinoire et lampions
GLA=bruite('glace',(.030,.060,.095),(.16,.23,.31),.045,.10,.05,.05,(1,2.4,1),.45,.80);put(mk([(LX-190,LY-120,0),(LX+190,LY-120,0),(LX+190,LY+120,0),(LX-190,LY+120,0)],[(0,1,2,3)],GLA))
RX,RY=-31,283
for k in range(26):
    a=2*math.pi*k/26;p=Vector((RX+27*math.cos(a),RY+13*math.sin(a),0));lamp(p,.95,2.6,k%2==0)
random.seed(8)
for k in range(150):
    a=random.uniform(0,6.283);r_=random.uniform(1.02,1.14);x,y=RX+27*r_*math.cos(a),RY+13*r_*math.sin(a);tourne([(1,0),(.8,.28),(.4,.5),(.01,.55)],NEI2,(x,y,-.05),9,random.uniform(.5,1.1))
def cabane():
    boite((0,0,0),(5,4,2.6),BO);toit(5,-2,2,2.6,1.7,BO,.8,3,.5);boite((0,-2.05,1.),(3.2,.12,1.3),F1);boite((0,-2.5,.85),(3.6,.8,.12),BF)
put(groupe(cabane),(RX+33,RY+10,0),(0,0,-.35),1.15);LP.append(Vector((RX+32,RY+5,2.5)))
# ---------- viaduc du petit train
VY,VZ=332,17.
def viaduc(x0,x1,na,ep=6,ray=.82):
    V=[];F=[];pas=(x1-x0)/na;nx=na*22+1;zl=[]
    for i in range(nx):
        x=x0+(x1-x0)*i/(nx-1);u=((x-x0)/pas)%1;R_=pas*.5*ray;q=abs(u-.5)*pas;zl.append(VZ-1.6-R_*1.05+math.sqrt(max(0,1-(q/R_)**2))*R_*1.05 if q<R_ else -6)
    for i in range(nx):
        x=x0+(x1-x0)*i/(nx-1)
        for yy in(VY-ep/2,VY+ep/2):V+=[(x,yy,zl[i]),(x,yy,VZ)]
    for i in range(nx-1):a=i*4;b=a+4;F+=[(a,b,b+1,a+1),(b+2,a+2,a+3,b+3),(a+1,b+1,b+3,a+3),(a+2,b+2,b,a)]
    put(mk(V,F,PI));boite(((x0+x1)/2,VY-ep/2-.15,VZ-.7),(x1-x0,.5,.6),PI);boite(((x0+x1)/2,VY-ep/2-.1,VZ),(x1-x0,.35,.9),PI);boite(((x0+x1)/2,VY-ep/2-.12,VZ+.9),(x1-x0,.5,.28),NEI2)
    for k in range(na+1):x=x0+k*pas;boite((x,VY-ep/2-.3,-6),(pas*(1-ray)*.8,1.2,VZ+4),PI);boite((x,VY-ep/2-.35,VZ-2.3),(pas*(1-ray)*1.1,1.5,.3),NEI2)
    for k in range(1,na,2):x=x0+k*pas;lamp((x,VY-ep/2-.1,VZ+.9),1.1,2.6,True)
viaduc(-150,205,21)
RB=roc_mat('rocher',(.05,.052,.065),(.19,.185,.20),.18,(.80,.84,.92),.45,.25,.9,1.)
# ---------- aiguille et observatoire
NX,NY=-118,455
P=[];Q=[]
for i in range(360):t=i/359;P.append(Vector((NX+9*math.sin(t*4),NY+4*math.sin(t*6),-32+174*t)));Q.append(74*(1-t)**1.5+17+4*math.sin(t*15))
roche(P,Q,RB,4.7,1.25,.06,340,.95);NT=P[-1]
def obs():
    random.seed(12)
    def corps(x,y,z,w,d,h,m,tt=True,hh=None):
        boite((x,y,z-20),(w+.8,d+.8,20),PI);boite((x,y,z),(w,d,h),m)
        for s in(-1,1):
            nf=int(w/2.4)
            for e in range(int(h/3.2)):
                for k in range(nf):
                    if random.random()<.85:fen(x-w/2+(k+.5)*w/nf,y+s*(d/2+.05),z+e*3.2+.9,1.1,1.7,None,random.choice((F1,F1,F3,F0)),s)
        if tt:
            av=set(sc.collection.objects);toit(w,-d/2,d/2,0,hh or w*.55,m,.7,x,.55)
            for o in set(sc.collection.objects)-av:o.location=o.location+Vector((x,y,z+h))
    corps(-1,2,0,16,13,13,CR);corps(-13,0,-3,9,10,9.5,PI);corps(13.5,-1,-4,10,10,9,CR);corps(-6,-8,-5,8,7,7,PI)
    tourne([(6.3,-20),(6.3,21),(7.2,21.6),(7.2,22.6),(6.6,22.6)],PI,(7,6,0),12,1,False)
    for z in(3,8,13,17.5):
        for k in range(12):a=k*math.pi/6;boite((7+6.2*math.cos(a),6+6.2*math.sin(a),z),(.25,1.2,2.),F1 if random.random()<.7 else F0,a)
    tourne([(7.3,22.6),(7.3,24)]+[(7.3*math.cos(a),24+7.3*math.sin(a)) for a in np.linspace(.05,1.52,14)],FER2,(7,6,0),40);tourne([(7.4*math.cos(a),24.1+7.4*math.sin(a)) for a in np.linspace(.85,1.55,9)],NEI2,(7,6,0),40)
    # fente et lunette
    for a in np.linspace(.15,1.1,16):boite((7+7.36*math.cos(a)*math.cos(-1.25),6+7.36*math.cos(a)*math.sin(-1.25),24+7.36*math.sin(a)-.3),(.5,2.0,.6),F1,-1.25)
    u=Vector((math.cos(-1.25)*.72,math.sin(-1.25)*.72,.69));barre(Vector((7,6,25))+u*4,Vector((7,6,25))+u*12.5,1.0,FER2,16);barre(Vector((7,6,25))+u*12.4,Vector((7,6,25))+u*13.2,1.2,LAI,16)
    for x,y,h_,r_ in((-13.5,-5.5,16,2.1),(18.5,-6,14,1.9),(-8.5,9,24,2.3)):tourne([(r_,-14),(r_,h_),(r_*1.25,h_+.3),(r_*1.25,h_+.9)],PI,(x,y,0),10,1,False);tourne([(r_*1.45,h_+.7),(r_*.6,h_+3.6),(.06,h_+7.5),(.03,h_+9)],NEI2,(x,y,0),12);boite((x,y-r_-.02,h_-3),(.9,.2,1.8),F1);boite((x,y-r_-.02,h_-8),(.8,.2,1.5),F1)
FER2=bruite('dome',(.05,.10,.12),(.12,.22,.24),.8,.35,.2,.03);LAI=base('lai',(.6,.4,.15),.3)
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
def ausol(x,y,z=900):
    ok,l,nn,*_=sc.ray_cast(dg,Vector((x,y,z)),Vector((0,0,-1)));return (l,nn) if ok else (None,None)
l,_=ausol(NT.x,NT.y);OB=l.copy();put(groupe(obs),(l.x,l.y,l.z+1.),(0,0,.12),1.15);print('obs',px(l))
# fenetres creusees et escalier de lanternes sur l'aiguille
random.seed(6)
for k in range(260):
    z=32+k*.42;a=-math.pi/2+2.0*math.sin(k*.055);d_=Vector((math.cos(a),math.sin(a),0));ok,lo,nn,*_=sc.ray_cast(dg,Vector((NX,NY,z))+d_*140,-d_)
    if ok and k%5==0:
        nf=Vector((nn.x,nn.y,0)).normalized();boite(lo+nf*.3,(3.4,2.2,.3),BF,math.atan2(nf.y,nf.x)+math.pi/2);p=lo+nf*1.3;tourne([(.16,1.2),(.42,1.35),(.5,2.1),(.16,2.3)],LAM,p,8,1.1,False)
    if ok and random.random()<.20:
        nf=Vector((nn.x,nn.y,0)).normalized();boite(lo+nf*.2+Vector((0,0,random.uniform(-9,9))),(1.6,.5,2.4),F1,math.atan2(nf.y,nf.x)+math.pi/2)
# ---------- telepherique : gare basse a droite, gare haute sous l'observatoire
GA=Vector((108,300,34));GB=OB+Vector((17,-14,-3))
def gare(p,rz):
    def f():boite((0,0,-60),(12,10,60),PI);boite((0,0,0),(12,10,6),CR);toit(12,-5,5,6,4.5,BO,1.4,8,.6);[fen(x,-5.05,1.2,1.8,2.4,None,F1) for x in(-3.6,0,3.6)];[fenc(s*6.05,y,1.2,1.8,2.4,None,F1,s) for s in(-1,1) for y in(-2,2)]
    put(groupe(f),p,(0,0,rz),1.)
gz=hf(GA.x,GA.y);GA.z=max(GA.z,gz+2);gare(GA-Vector((0,0,1.5)),-.5);gare(GB-Vector((-2,-2,5)),.4)
CAB=[]
for e in(-2.6,2.6):
    a=GA+Vector((-3,e,5.2));b_=GB+Vector((3,e,2.0));barre(a,b_,.14,FER,5);CAB.append((px(a),px(b_)))
# pylone
m_=(GA*.72+GB*.28)
# ---------- foret
random.seed(17);n=0
for _ in range(15000):
    y=30+520*random.random()**.75;x=random.uniform(-.72,.72)*(y+25);d_=abs(x-xs(min(y,200)))
    if y<215 and d_<(40+y*.3) and random.random()<.93:continue
    if y<215 and d_<7 or ((x-LX)/LA_)**2+((y-LY)/LB)**2<1.35 or abs(y-VY)<9:continue
    if not libre(x,y,2.6) or math.hypot(x-GA.x,y-GA.y)<13:continue
    if noise.noise(Vector((x/42,y/42,4)))<-.12 and y>120:continue
    if y>430 and hf(x,y,False)>190:continue
    if math.hypot(x,y)<24:continue
    z=hf(x,y);put(random.choice(SA),(x,y,z-.35),(0,0,random.uniform(0,6.3)),random.uniform(.55,1.25));n+=1
for _ in range(700): # sapins au pied et sur les corniches de l'aiguille
    x,y=NX+random.uniform(-75,75),NY+random.uniform(-70,10);l,nn=ausol(x,y)
    if l and nn.z>.62 and (l-OB).length>32:put(random.choice(SA),l-Vector((0,0,.4)),(0,0,random.uniform(0,6)),random.uniform(.4,.95));n+=1
print('sapins',n)
# lumieres
LP.sort(key=lambda q:q.length)
for q in LP[:85]:point(q+Vector((0,-.25,.1)),170+q.y*2.0,(1,.50,.17),.25)
for (x,y,z,w) in CHEM[:60]:pass
for x,y,r_ in OCC[:4]+OCC[NF:NF+66]: # halo chaud des fenetres sur la neige
    d_=Vector((-x,-y,0)).normalized();p=Vector((x,y,0))+d_*(r_+2.6);p.z=hf(p.x,p.y)+3.2;point(p,95+y*.5,(1,.47,.16),1.2)
json.dump({'chem':[px(q[:3])+[q[3]] for q in CHEM],'cab':CAB,'train':[px((-230,VY,VZ+2)),px((290,VY,VZ+2))],'obs':px(OB)},open('s13/pts.json','w'))
print('lampes',len(LP),'cab',CAB)
soleil((-.80,.20,-.52),1.35,(.55,.68,1),.02)
if W0!=['geo']:rendre('s13',W0)
