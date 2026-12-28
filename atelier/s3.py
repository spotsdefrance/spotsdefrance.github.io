import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read())
cam.shift_y=-.05;cam.angle=math.radians(72);co.location=(0,0,34);bg.inputs[0].default_value=(.10,.09,.16,1);bg.inputs[1].default_value=.35
RO=roc_mat('ro',(.012,.011,.012),(.075,.062,.058),.10,(.10,.085,.08),.55,.25,1,1.4,None,None,.4)
nt=RO.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.6
# fissures de lave : seulement en bas des parois
g=N(RO,'ShaderNodeNewGeometry');vo=N(RO,'ShaderNodeTexVoronoi',Scale=.075);vo.feature='DISTANCE_TO_EDGE';no=N(RO,'ShaderNodeTexNoise',Scale=.10,Detail=5);L.new(g.outputs['Position'],no.inputs['Vector']);mi=N(RO,'ShaderNodeMix');mi.data_type='VECTOR';mi.inputs[0].default_value=.12;sc_=N(RO,'ShaderNodeVectorMath');sc_.operation='SCALE';sc_.inputs['Scale'].default_value=60;L.new(no.outputs['Color'],sc_.inputs[0]);ad=N(RO,'ShaderNodeVectorMath');L.new(g.outputs['Position'],ad.inputs[0]);L.new(sc_.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],vo.inputs['Vector'])
k=N(RO,'ShaderNodeMapRange');k.inputs['From Min'].default_value=.030;k.inputs['From Max'].default_value=.0;L.new(vo.outputs['Distance'],k.inputs[0]);p=N(RO,'ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],p.inputs[0]);h=N(RO,'ShaderNodeMapRange');h.inputs['From Min'].default_value=9;h.inputs['From Max'].default_value=-9;L.new(p.outputs[2],h.inputs[0]);mu=N(RO,'ShaderNodeMath');mu.operation='MULTIPLY';L.new(k.outputs[0],mu.inputs[0]);L.new(h.outputs[0],mu.inputs[1]);ga=N(RO,'ShaderNodeValue');ga.outputs[0].default_value=0;m3=N(RO,'ShaderNodeMath');m3.operation='MULTIPLY';L.new(mu.outputs[0],m3.inputs[0]);L.new(ga.outputs[0],m3.inputs[1]);b.inputs['Emission Color'].default_value=(1,.17,.02,1);L.new(m3.outputs[0],b.inputs['Emission Strength'])
# lac de lave a croutes
LA=base('lave',(.02,.015,.013),.75);nt=LA.node_tree;L=nt.links;b=nt.nodes['Principled BSDF'];g=N(LA,'ShaderNodeNewGeometry');no=N(LA,'ShaderNodeTexNoise',Scale=.05,Detail=6);L.new(g.outputs['Position'],no.inputs['Vector']);sc_=N(LA,'ShaderNodeVectorMath');sc_.operation='SCALE';sc_.inputs['Scale'].default_value=26;L.new(no.outputs['Color'],sc_.inputs[0]);ad=N(LA,'ShaderNodeVectorMath');L.new(g.outputs['Position'],ad.inputs[0]);L.new(sc_.outputs[0],ad.inputs[1])
fs=[]
for s_,e0 in((.11,.16),(.030,.10)):
    vo=N(LA,'ShaderNodeTexVoronoi',Scale=s_);vo.feature='DISTANCE_TO_EDGE';L.new(ad.outputs[0],vo.inputs['Vector']);k=N(LA,'ShaderNodeMapRange');k.inputs['From Min'].default_value=e0;k.inputs['From Max'].default_value=0;L.new(vo.outputs['Distance'],k.inputs[0]);q=N(LA,'ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=2.4;L.new(k.outputs[0],q.inputs[0]);fs.append(q.outputs[0])
mx=N(LA,'ShaderNodeMath');mx.operation='MAXIMUM';L.new(fs[0],mx.inputs[0]);L.new(fs[1],mx.inputs[1]);n2=N(LA,'ShaderNodeTexNoise',Scale=.018,Detail=3);L.new(g.outputs['Position'],n2.inputs['Vector']);k=N(LA,'ShaderNodeMapRange');k.inputs['From Min'].default_value=.50;k.inputs['From Max'].default_value=.68;L.new(n2.outputs[0],k.inputs[0]);m2=N(LA,'ShaderNodeMath');m2.operation='MAXIMUM';q=N(LA,'ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=.75;L.new(k.outputs[0],q.inputs[0]);L.new(mx.outputs[0],m2.inputs[0]);L.new(q.outputs[0],m2.inputs[1])
gl=N(LA,'ShaderNodeValue');gl.outputs[0].default_value=0;m3=N(LA,'ShaderNodeMath');m3.operation='MULTIPLY';L.new(m2.outputs[0],m3.inputs[0]);L.new(gl.outputs[0],m3.inputs[1]);cr=N(LA,'ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(1,.07,.004,1);e[1].color=(1,.42,.07,1);L.new(m2.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],b.inputs['Emission Color']);L.new(m3.outputs[0],b.inputs['Emission Strength'])
put(mk([(-900,5,-8),(900,5,-8),(900,1500,-8),(-900,1500,-8)],[(0,1,2,3)],LA))
def pic(x,y,z1,r0,seed,lean=(0,0),pw=1.0,n=220,M=260,z0=-16):
    P=[];Q=[]
    for i in range(M):t=i/(M-1);P.append(Vector((x+lean[0]*t**1.6+r0*.3*noise.noise(Vector((t*2.2,seed,0))),y+lean[1]*t**1.6,z0+(z1-z0)*t)));Q.append(r0*((1-t)**pw*.94+.012)*(1+.22*noise.noise(Vector((t*6,seed,3)))))
    roche(P,Q,RO,seed,1.0,.05,n,1.0)
def arche(a,b_,h,r0,seed,rm=.5,n=220,M=260):
    a,b_=Vector(a),Vector(b_);P=[];Q=[]
    for i in range(M):t=i/(M-1);p=a.lerp(b_,t);p.z+=h*(1-abs(2*t-1)**3.6);p+=Vector((noise.noise(Vector((t*3,seed,1))),noise.noise(Vector((t*3,seed,5))),noise.noise(Vector((t*3,seed,9)))))*r0*.7;P.append(p);Q.append(r0*(rm+(1-rm)*abs(2*t-1)**1.6))
    cu=[0.]
    for i in range(1,M):cu.append(cu[-1]+(P[i]-P[i-1]).length)
    u_=np.linspace(0,cu[-1],M);P=[Vector([float(np.interp(v,cu,[p[k] for p in P])) for k in range(3)]) for v in u_];Q=[float(v) for v in np.interp(u_,cu,Q)];roche(P,Q,RO,seed,1.0,.05,n,1.0)
random.seed(6)
pic(-58,62,96,27,1.1,(8,0),n=340,M=400);pic(62,74,120,30,2.3,(-6,0),n=340,M=400);pic(-34,40,20,11,3.1,(-3,0),1.1);pic(39,46,15,12,4.4,(2,0),1.2);pic(16,34,2,7,5.0,(0,0),1.3);pic(-13,30,-1,6,5.6,(0,0),1.3)
arche((-46,120,-18),(66,132,-18),52,12,6.6,.45,320,420)
for x,y,z,r,l in((-105,150,130,36,14),(118,170,150,40,-16),(-60,230,80,24,-6),(70,240,96,27,8),(-150,300,190,60,20),(170,310,210,64,-20),(-10,205,34,13,3),(26,170,20,9,0)):pic(x,y,z,r,x*.07+9,(l,0))
# grand volcan au fond
nx,ny=420,300;V=[];F=[]
for j in range(ny):
    for i in range(nx):
        x=-620+1240*i/(nx-1);y=430+760*j/(ny-1);d=math.hypot(x-20,y-800);a=math.atan2(y-800,x-20);z=330*math.exp(-d/205)*1.22-8;z=min(z,226+10*noise.noise(Vector((a*3,1,1))));z=z-(70*(1-d/52) if d<52 else 0);z+=min(1,d/90)*(16*(1-2*abs(noise.noise(Vector((a*7,d*.004,3)))))+7*noise.fractal(Vector((x/40,y/40,4)),1,2,5))*min(1,z/60+.3);V.append((x,y,z))
for j in range(ny-1):F+=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for i in range(nx-1)]
put(mk(V,F,RO,True))
# lumieres de la lave
for x,y,z,e in((0,70,2,60000),(-28,105,0,70000),(34,110,0,80000),(0,170,4,120000),(-70,200,4,120000),(90,210,4,120000),(0,330,10,420000)):point((x,y,z),e,(1,.24,.045),6)
point((20,770,236),2.6e6,(1,.30,.06),12);soleil((.3,-.5,-.6),.55,(.42,.48,.95),.1)
print('PTS',json.dumps([px(p) for p in((60,128,18),(60,128,-8),(-46,112,30),(-46,112,-8),(8,690,175),(25,560,20),(20,800,226),(-118,150,70),(-118,150,-8))]))
if 'lueur' in W0:
    pass
for w_ in W0:
    if w_=='lueur':
        ga.outputs[0].default_value=2.2;gl.outputs[0].default_value=3.0;an=[(o,o.data.energy) for o in sc.objects if o.type=='LIGHT']
        for o,_ in an:o.data.energy=0
        bg.inputs[1].default_value=0;c.max_bounces=1;c.samples=max(16,int(SPP)//2);rendre('s3',['lueur']);ga.outputs[0].default_value=0;gl.outputs[0].default_value=0
        for o,e in an:o.data.energy=e
        bg.inputs[1].default_value=.35;c.max_bounces=5;c.samples=int(SPP)
    else:rendre('s3',[w_])
