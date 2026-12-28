import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read());exec(open('lib2.src').read())
cam.shift_y=.10;cam.angle=math.radians(72);co.location=(0,0,9);bg.inputs[0].default_value=(.06,.16,.30,1);bg.inputs[1].default_value=.45
GL=roc_mat('glace',(.05,.20,.33),(.34,.62,.78),.09,(.78,.86,.95),.45,.25,.6,.8,None,None,.3);b=GL.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.22;b.inputs['Emission Color'].default_value=(.02,.32,.55,1);b.inputs['Emission Strength'].default_value=.018
LAC=bruite('lac',(.010,.045,.075),(.05,.14,.20),.10,.10,.12,.15);NE=bruite('neige',(.55,.66,.80),(.80,.87,.96),.4,.7,.5,.1)
CR=base('cr',(.25,.75,.95),.12,(.02,.42,1),.42)
def hs(x,y):return -1.2+max(0,abs(x+7*math.sin(y/45))-15-y*.05)*.22+2.6*max(0,noise.noise(Vector((x/16,y/16,2))))*(1 if abs(x)>12 else .0)
sol(hs,NE);put(mk([(-700,4,0),(700,4,0),(700,1400,0),(-700,1400,0)],[(0,1,2,3)],LAC))
pic(-49,62,-6,66,20,1.3,(8,0),1.0,GL,340,420);pic(52,70,-6,80,23,2.9,(-9,0),1.0,GL,340,420);pic(-27,44,-4,17,8,4.1,(2,0),1.1,GL);pic(33,48,-4,14,9,5.7,(-2,0),1.1,GL)
A,Q=arche((-40,128,-8),(50,136,-8),50,11,6.4,GL,320,440,.45,2.8)
A2,Q2=arche((-95,215,-8),(-8,235,-8),70,13,8.8,GL,240,320,.42,2.6)
for x,y,z,r,l in((95,170,120,34,-14),(-100,160,104,32,12),(60,270,130,30,-8),(-150,300,170,50,20),(170,330,190,56,-24),(12,330,84,26,4),(-55,420,150,44,0),(95,460,170,50,-10),(-230,480,220,70,20),(250,520,230,72,-20)):pic(x,y,-10,z,r,x*.07+9,(l,0),1.15,GL,200,240)
# stalactites sous les arches et cascade gelee
def stal(P,Q,n,l0,l1,ep,sd):
    random.seed(sd);V=[];F=[]
    for _ in range(n):
        i=int(random.uniform(.16,.84)*len(P));p=P[i]+Vector((random.uniform(-1,1)*Q[i]*.3,random.uniform(-.75,.6)*Q[i],-Q[i]*.55));l=random.uniform(l0,l1)*random.random()**1.5+l0*.4;r=ep*(.4+l/l1);b=len(V);K=7
        for j in range(K):
            t=j/(K-1);rr=r*(1-t)**.8+.02;V+=[tuple(p+Vector((math.cos(k*.785)*rr*(1+.25*math.sin(j*2.3+k)),math.sin(k*.785)*rr,-l*t))) for k in range(8)]
        F+=[(b+j*8+k,b+j*8+(k+1)%8,b+(j+1)*8+(k+1)%8,b+(j+1)*8+k) for j in range(K-1) for k in range(8)]
    put(mk(V,F,GL,True))
stal(A,Q,260,3,26,.75,3);stal(A2,Q2,200,4,34,1.0,4)
CC=[cristal(CR,i) for i in range(6)];f_=rayon();random.seed(21);nb=0
for _ in range(400):
    y=14*(9)**random.random();x=random.choice((-1,1))*random.uniform(9+y*.1,16+y*.5);l,nn=f_(x,y,12)
    if l and nn.z>.4 and l.z<9 and l.z>.1 and nb<46:put(random.choice(CC),l-Vector((0,0,.2)),(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,6)),random.uniform(.45,1.25)*(1+y/90));nb+=1
for x,y,z,e in((-22,60,5,5000),(26,64,5,5000),(0,150,10,20000),(-60,235,14,34000),(40,280,14,45000)):point((x,y,z),e,(.10,.72,1),3).specular_factor=0
# reflet de l'aurore : rideau vert visible seulement dans les reflets
AU=base('au',(0,0,0),1,(.06,.9,.45),.55);o=put(mk([(-900,900,60),(900,900,60),(900,900,700),(-900,900,700)],[(0,1,2,3)],AU));o.visible_camera=False;o.visible_shadow=False
soleil((-.55,.55,-.6),1.5,(.55,.75,1),.03);soleil((.2,.3,-1),.5,(.25,1,.6),.3)
print('cristaux',nb);rendre('s6',W0)
