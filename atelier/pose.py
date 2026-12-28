import sys
SPP,NF=sys.argv[1],int(sys.argv[2]);LI=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(NF)
sys.argv=['x','1',SPP,'d'];exec(open('lib.src').read())
R.resolution_x=720;R.resolution_y=520;cam.angle=math.radians(25);co.location=(6,-33,3);co.rotation_euler=(Vector((.2,0,1.0))-co.location).to_track_quat('-Z','Y').to_euler()
PE=bruite('peau',(.035,.022,.022),(.13,.075,.055),2.2,.55,.8,.12);ME=bruite('memb',(.16,.05,.03),(.30,.11,.06),1.4,.7,.4,.04);ME.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.5,.13,.05,1);ME.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.10
def ss(t):return t*t*(3-2*t)
def build(ph):
    V=[];F=[];Vm=[];Fm=[]
    def tube(P,Rr,n=18):
        b0=len(V);m=len(P)
        for i,p in enumerate(P):
            d=(P[min(m-1,i+1)]-P[max(0,i-1)]).normalized();s=Vector((0,1,0));u=s.cross(d).normalized();s=d.cross(u)
            for k in range(n):a=2*math.pi*k/n;V.append(tuple(p+(s*math.cos(a)*Rr[i][0]+u*math.sin(a)*Rr[i][1])))
        for i in range(m-1):F.extend((b0+i*n+k,b0+i*n+(k+1)%n,b0+(i+1)*n+(k+1)%n,b0+(i+1)*n+k) for k in range(n))
    br=.03*math.sin(ph*2);rg=.38*math.sin(ph)
    def cl(t): # colonne : museau -> queue, posture assise
        K=[(3.9,3.9),(3.2,4.0),(2.55,3.3),(2.35,2.2),(1.7,1.15),(.6,.65),(-.8,.05),(-2.0,-.45),(-3.2,-.75),(-4.3,-.85),(-5.0,-.80),(-5.2,-.7)];Y=[0,0,0,0,0,0,0,.2,.9,2.0,3.4,4.6]
        L_=lis([(a,y,b_) for (a,b_),y in zip(K,Y)],8);x=t*(len(L_)-1);k=min(len(L_)-2,int(x));return L_[k].lerp(L_[k+1],x-k)
    P=[];Q=[]
    for i in range(91):
        t=i/90;p=cl(t);w=max(0,1-t/.34);p=p+Vector((0,-rg*w*w*2.2,br*(1 if t>.25 else 1.8)));r=.21+.16*math.exp(-((t-.03)/.03)**2)+.86*math.exp(-((t-.47)/.12)**2)*(1+br)+.10*math.exp(-((t-.28)/.1)**2);r*=1 if t<.55 else max(.05,1-(t-.55)/.50);P.append(p);Q.append((r*.95,r*1.05))
    tube(P,Q)
    h=P[0];tube([h+Vector((a,0,b_)) for a,b_ in((-.35,.02),(0,.03),(.35,-.03),(.75,-.14),(1.15,-.22),(1.3,-.24))],[(.30,.28),(.36,.33),(.31,.27),(.22,.17),(.15,.11),(.03,.03)])
    tube([h+Vector((a,0,b_)) for a,b_ in((0,-.18),(.4,-.32),(.9,-.46),(1.1,-.48))],[(.22,.1),(.20,.08),(.12,.05),(.02,.02)])
    for s in(1,-1):
        tube([h+Vector((-.1-1.0*u,s*(.2+.25*u),.25+.42*u+.15*u*u)) for u in(0,.3,.6,1)],[(.09,.09),(.07,.07),(.05,.05),(.008,.008)],8)
        q=P[50];tube([q+Vector((.0,s*.55,-.1)),q+Vector((.75,s*.95,-.35)),q+Vector((-.1,s*1.0,-1.0)),q+Vector((.75,s*1.0,-1.15))],[(.50,.55),(.40,.42),(.20,.20),(.14,.10)],10);q=P[36];tube([q+Vector((0,s*.5,-.3)),q+Vector((-.25,s*.72,-1.1)),q+Vector((.25,s*.75,-1.75)),q+Vector((.65,s*.75,-1.80))],[(.30,.32),(.22,.22),(.14,.14),(.09,.07)],10)
        sh=P[38]+Vector((-.1,s*.55,.45));el=sh+Vector((-.9,s*1.0,1.55+br*3));wr=el+Vector((1.6,s*.55,.75+br*4));tube([sh,sh.lerp(el,.5),el,el.lerp(wr,.5),wr],[(.27,.27),(.19,.19),(.16,.16),(.12,.12),(.10,.10)],9);tips=[]
        for k,(ln,dx,dz,dy) in enumerate(((6.0,-.90,-.38,.10),(5.7,-.86,-.50,.16),(5.0,-.78,-.62,.20),(4.0,-.62,-.78,.20))):
            dv=Vector((dx,s*dy,dz)).normalized();tp=wr+dv*ln;md=wr+dv*ln*.5+Vector((0,s*.12,.22));tube([wr,md,tp],[(.075,.075),(.055,.055),(.012,.012)],6);tips.append((md,tp))
        tips.append((el.lerp(P[58],.5)+Vector((0,s*.3,.1)),P[58]+Vector((0,s*.5,.2))));org=[wr]*4+[el]
        def pal(a,m,b_,u):return a*(1-u)**2+m*2*u*(1-u)+b_*u*u
        for i in range(4):
            o0,(m0,t0),o1,(m1,t1)=org[i],tips[i],org[i+1],tips[i+1];nu,nv=12,8;b0=len(Vm)
            for a in range(nu+1):
                u=a/nu
                for b_ in range(nv+1):
                    v=b_/nv;p=pal(o0,m0,t0,u).lerp(pal(o1,m1,t1,u),v);c_=4*v*(1-v)*u;p=p+Vector((.25*c_,-s*.28*c_,.10*c_));Vm.append(tuple(p))
            Fm.extend((b0+a*(nv+1)+b_,b0+a*(nv+1)+b_+1,b0+(a+1)*(nv+1)+b_+1,b0+(a+1)*(nv+1)+b_) for a in range(nu) for b_ in range(nv))
    for i in range(4,84,3): # epines
        t=i/90;p=P[i];r=Q[i][1];hh=.30*(1 if t<.5 else 1-(t-.5)*1.5);b0=len(V);V.extend([tuple(p+Vector((.16,0,r*.9))),tuple(p+Vector((-.16,.06,r*.9))),tuple(p+Vector((-.16,-.06,r*.9))),tuple(p+Vector((-.24,0,r+hh)))]);F.extend([(b0,b0+1,b0+3),(b0+1,b0+2,b0+3),(b0+2,b0,b0+3)])
    p=P[90];b0=len(Vm);Vm.extend([tuple(p+Vector((.4,0,0))),tuple(p+Vector((-.5,.55,0))),tuple(p+Vector((-1.4,0,-.05))),tuple(p+Vector((-.5,-.55,0)))]);Fm.append((b0,b0+1,b0+2,b0+3))
    return V,F,Vm,Fm
for d,e,col in(((-.80,.45,-.30),5.5,(1,.56,.28)),((.3,.6,.7),.9,(.5,.55,.8))):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=col;q=bpy.data.objects.new('s',l);q.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(q)
bg.inputs[0].default_value=(.42,.36,.45,1);bg.inputs[1].default_value=.55
os_=[];t=time.time()
for i in LI:
    for o in os_:bpy.data.objects.remove(o)
    V,F,Vm,Fm=build(2*math.pi*i/NF);os_=[]
    for v,f,m in((V,F,PE),(Vm,Fm,ME)):
        me=bpy.data.meshes.new('d');me.from_pydata(v,[],f);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(f));o=bpy.data.objects.new('d',me);sc.collection.objects.link(o);os_.append(o)
    R.filepath=f'/home/claude/m5/s1/b/p{i:03d}.exr';bpy.ops.render.render(write_still=True)
print('dragon',round(time.time()-t,1))
