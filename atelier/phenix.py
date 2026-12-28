import sys
SPP,NF=sys.argv[1],int(sys.argv[2]);LI=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(NF)
sys.argv=['x','1',SPP,'d'];exec(open('lib.src').read())
import os;os.makedirs('s3/b',exist_ok=True);R.resolution_x=760;R.resolution_y=520;cam.angle=math.radians(26);co.location=(7,-30,-9);co.rotation_euler=(Vector((-2.0,0,0))-co.location).to_track_quat('-Z','Y').to_euler();bg.inputs[1].default_value=.25;c.max_bounces=2
def feu(nm,a,b_,e):
    m=base(nm,(.2,.04,.01),.8);nt=m.node_tree;at=N(m,'ShaderNodeAttribute');at.attribute_name='t';r=N(m,'ShaderNodeValToRGB');q=r.color_ramp.elements;q[0].color=(*a,1);q[1].color=(*b_,1);x=q.new(.45);x.color=(1,.24,.03,1);nt.links.new(at.outputs['Fac'],r.inputs[0]);bs=nt.nodes['Principled BSDF'];nt.links.new(r.outputs[0],bs.inputs['Emission Color']);k=N(m,'ShaderNodeMapRange');k.inputs['To Min'].default_value=e;k.inputs['To Max'].default_value=e*.35;nt.links.new(at.outputs['Fac'],k.inputs[0]);nt.links.new(k.outputs[0],bs.inputs['Emission Strength']);return m
M=feu('f',(1,.62,.20),(.75,.05,.01),3.4)
V=[];F=[];T_=[]
def plume(p,d,n,l,w,t0,t1,cour=0):
    s=d.cross(n).normalized();b=len(V);K=9
    for i in range(K+1):
        t=i/K;q=p+d*l*t+n*cour*t*t*l;ww=w*math.sin(math.pi*min(1,t*.86+.14))**.7*(1 if t<.97 else .2)
        for e in(-1,0,1):V.append(tuple(q+s*e*ww+n*(.10*w*(1-abs(e)))));T_.append(t0+(t1-t0)*t)
    F.extend((b+i*3+j,b+i*3+j+1,b+i*3+4+j,b+i*3+3+j) for i in range(K) for j in(0,1))
def tb(P,Rr,t0,t1,n=12):
    b=len(V)
    for i,p in enumerate(P):
        d=(P[min(len(P)-1,i+1)]-P[max(0,i-1)]).normalized();u=d.cross(Vector((0,1,.01))).normalized();w=d.cross(u)
        for k in range(n):a=2*math.pi*k/n;V.append(tuple(p+(u*math.cos(a)+w*math.sin(a))*Rr[i]));T_.append(t0+(t1-t0)*i/(len(P)-1))
    F.extend((b+i*n+k,b+i*n+(k+1)%n,b+(i+1)*n+(k+1)%n,b+(i+1)*n+k) for i in range(len(P)-1) for k in range(n))
ob=None;t0=time.time()
for i in LI:
    V.clear();F.clear();T_.clear();ph=2*math.pi*i/NF;bob=-.25*math.sin(ph-.4);B=Vector((0,0,bob))
    C=lis([B+Vector(q) for q in((3.0,0,.95),(2.6,0,1.0),(2.1,0,.7),(1.2,0,.15),(0,0,0),(-1.2,0,.05),(-1.9,0,.1))],7);tb(C,interp([.04,.27,.20,.42,.62,.38,.10],len(C)),.0,.35);tb([B+Vector((2.85,0,1.0)),B+Vector((3.15,0,.93)),B+Vector((3.45,0,.78))],[.16,.10,.01],.0,.1)
    for k in range(5):plume(B+Vector((2.5,0,1.15)),Vector((-.7-.1*k,.15*(k-2),.9-.2*k)).normalized(),Vector((.6,0,.6)).normalized(),1.0,.07,.1,.9,-.2)
    for k in range(9): # longue traine
        y=(k-4)*.13;L_=6.5-abs(k-4)*.7;P=[B+Vector((-1.7-L_*t,y*(1+2.6*t)+.25*math.sin(ph-4.5*t+k)*t,.1-.5*t+.55*t*math.sin(ph-5*t+.5*k))) for t in np.linspace(0,1,18)]
        b=len(V)
        for j,p in enumerate(P):
            t=j/17;w=.17*(1-t)**.5*(1+.5*math.sin(j*1.1))+.02+(.16 if j in(15,16) else 0);V.extend([tuple(p+Vector((0,-w,.3*w))),tuple(p+Vector((0,w,-.3*w)))]);T_.extend([.15+.85*t]*2)
        F.extend((b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(17))
    for s in(1,-1):
        a1=.65*math.sin(ph);a2=a1+.6*math.sin(ph-.95)-.10;fo=.5-.5*math.sin(ph-.2);sh=B+Vector((.75,s*.42,.28));el=sh+Vector((.35,s*1.9*math.cos(a1),1.9*math.sin(a1)));wr=el+Vector((.25-.5*fo,s*2.1*math.cos(a2),2.1*math.sin(a2)));tb([sh,el,wr],[.22,.16,.08],.05,.3,8)
        for lay,(ln,sc_) in enumerate(((1.0,1.0),(.58,.9))):
            for k in range(22):
                u=k/21;p=(sh.lerp(el,u/.45) if u<.45 else el.lerp(wr,(u-.45)/.40) if u<.85 else wr);ang=1.62-1.36*max(0,(u-.35)/.65)**1.25;an=a1 if u<.45 else a2
                d=Vector((-math.sin(ang),s*math.cos(ang)*math.cos(an),math.cos(ang)*math.sin(an))).normalized();nn=Vector((0,-s*math.sin(an),math.cos(an)));l=(2.1+1.75*u**1.4)*ln*(1-.12*fo);plume(p+nn*.05*lay,d,nn,l,.17*sc_,.12+.1*lay,1.0,-.10-.12*math.sin(ph-1.6)*u)
    if ob:bpy.data.objects.remove(ob)
    me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);me.materials.append(M);at=me.attributes.new('t','FLOAT','POINT');at.data.foreach_set('value',T_);ob=bpy.data.objects.new('p',me);sc.collection.objects.link(ob);R.filepath=f'/home/claude/m5/s3/b/w{i:03d}.exr';bpy.ops.render.render(write_still=True)
print('phenix',round(time.time()-t0,1))
