import sys
SPP,NF=sys.argv[1],int(sys.argv[2]);LI=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(NF)
sys.argv=['x','1',SPP,'d'];exec(open('lib.src').read())
import os;os.makedirs('s2/b',exist_ok=True);R.resolution_x=380;R.resolution_y=560;cam.type='ORTHO';cam.ortho_scale=7.4;co.location=(0,-20,.55);co.rotation_euler=(math.radians(87),0,0);bg.inputs[1].default_value=.10;bg.inputs[0].default_value=(.1,.4,.6,1);c.transparent_max_bounces=24
def mat(col,force,alp,fres):
    m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree;t.nodes.clear();n=t.nodes.new;e=n('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);tr=n('ShaderNodeBsdfTransparent');mx=n('ShaderNodeMixShader');o=n('ShaderNodeOutputMaterial');lw=n('ShaderNodeLayerWeight');lw.inputs[0].default_value=fres;k=n('ShaderNodeMapRange');k.inputs['To Min'].default_value=alp;k.inputs['To Max'].default_value=.95;t.links.new(lw.outputs['Facing'],k.inputs[0]);p=n('ShaderNodeMath');p.operation='MULTIPLY';p.inputs[1].default_value=force;t.links.new(k.outputs[0],p.inputs[0]);t.links.new(p.outputs[0],e.inputs[1]);t.links.new(k.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return m
CL=mat((.12,.55,1),.75,.10,.45);IN=mat((1,.22,.62),1.5,.35,.3);TE=mat((.30,.75,1),1.0,.42,.2)
random.seed(3);TT=[(random.uniform(0,6.283),random.uniform(4.2,7.0),random.uniform(0,6)) for _ in range(34)];BR=[(i*1.571+.4,random.uniform(3.0,3.8),random.uniform(0,6)) for i in range(4)]
t0=time.time()
for i in LI:
    for o in [o for o in sc.objects if o.type=='MESH']:bpy.data.objects.remove(o)
    ph=2*math.pi*i/NF;s=.5+.5*math.sin(ph);w=1.55-.36*s;h=.80+.34*s;yb=.35*math.sin(ph-.9)+2.2
    V=[];F=[];n=72;m=26
    for j in range(m+1):
        t=j/m;a=t*math.pi*.60;r=w*math.sin(a)*1.05*(1+.10*(1-s)*t**4);z=yb+h*math.cos(a)-.15*t
        for k in range(n):q=2*math.pi*k/n;rr=r*(1+.045*t**5*math.cos(q*16));V.append((rr*math.cos(q),rr*math.sin(q),z-.06*t**6*abs(math.cos(q*8))))
    F=[(j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k) for j in range(m) for k in range(n)];put(mk(V,F,CL,True))
    for q in range(4):
        a=q*1.571+.8;bpy.ops.mesh.primitive_torus_add(major_radius=.27*w,minor_radius=.075,location=(math.cos(a)*.42*w,math.sin(a)*.42*w,yb+h*.42),rotation=(.25*math.sin(a),-.25*math.cos(a),0));bpy.context.object.data.materials.append(IN)
    zb=yb+h*math.cos(math.pi*.60)-.1
    for a,l,p in TT:
        rr=w*.97;P=[Vector((math.cos(a)*rr*(1-.22*t)+.16*t*math.sin(ph-t*5+p),math.sin(a)*rr*(1-.22*t),zb-l*t*(1-.10*s)+.05*math.sin(ph))) for t in np.linspace(0,1,26)];tube(P,[.022*(1-.6*t) for t in np.linspace(0,1,26)],TE,5)
    for a,l,p in BR:
        V=[];F=[]
        for j in range(40):
            t=j/39;cx=Vector((math.cos(a)*.22+.22*t*math.sin(ph-t*4+p),math.sin(a)*.22,yb+h*.25-l*t));wd=.24*(1-t)**.6*(1+.4*math.sin(j*1.3+p));V+=[cx+Vector((-wd,.1*math.sin(j*1.1),0)),cx+Vector((0,-.12,.03)),cx+Vector((wd,.1*math.cos(j*1.2),0))]
        for j in range(39):F+=[(3*j,3*j+1,3*j+4,3*j+3),(3*j+1,3*j+2,3*j+5,3*j+4)]
        put(mk(V,F,IN,True))
    R.filepath=f'/home/claude/m5/s2/b/w{i:03d}.exr';bpy.ops.render.render(write_still=True)
print('meduse',round(time.time()-t0,1))
