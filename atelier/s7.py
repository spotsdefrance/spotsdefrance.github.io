import sys
S,SPP,W0=sys.argv[1],sys.argv[2],sys.argv[3].split(',');sys.argv=['x',S,SPP,'v'];exec(open('lib.src').read());exec(open('lib2.src').read())
cam.shift_y=.08;cam.angle=math.radians(72);co.location=(0,0,13);bg.inputs[0].default_value=(.42,.30,.52,1);bg.inputs[1].default_value=.55
RO=roc_mat('gres',(.15,.045,.028),(.46,.20,.10),.11,(.50,.26,.14),.55,.25,1,1.,None,None,2.2);SA=bruite('sable',(.34,.15,.085),(.52,.27,.155),.25,.9,.35,.10)
CR=base('cr',(.10,.55,.60),.10,(.02,.60,.72),.30)
def hs(x,y):
    d=9*noise.noise(Vector((x/75+y/190,y/52,1)));q=(x*.35+y+16*noise.noise(Vector((x/40,y/60,4))))/27;t=q-math.floor(q);r=(t/.72 if t<.72 else (1-t)/.28)
    return -3+d+5.2*r*r*(3-2*r)*min(1,.35+y/90)+max(0,abs(x)-40-y*.2)*.10+.05*math.sin((x*.5+y*1.5+2*noise.noise(Vector((x/5,y/5,0))))*2.6)*max(0,1-y/70)
sol(hs,SA,5,1600,520,640)
def mesa(x,y,z,r,sd,n=280,M=300,lean=0): # butte a etages
    P=[];Q=[]
    for i in range(M):t=i/(M-1);P.append(Vector((x+lean*t,y,-12+(z+12)*t)));Q.append(r*(1.35-.55*min(1,t*3) if t<.33 else .80-.12*(t-.33)+.09*math.sin(t*19+sd))*(1 if t<.965 else max(.03,(1-t)/.035)))
    roche(P,Q,RO,sd,1.3,.16,n,.62)
mesa(-56,82,74,20,1.2,360,420,4);mesa(66,96,92,24,2.6,360,420,-6);mesa(-30,58,16,8,3.7);mesa(38,60,12,7,4.4)
arche((-30,150,-14),(48,158,-14),64,12,5.5,RO,320,440,.42,2.7,.14,.75);arche((92,260,-10),(168,276,-10),74,14,7.7,RO,240,320,.45,2.6,.14,.75)
for x,y,z,r in((-120,190,110,36),(-10,290,58,20),(-85,330,96,30),(150,400,150,46),(-210,420,170,56),(40,470,96,34),(-60,620,130,50),(120,680,150,56),(260,620,210,72),(-330,700,220,80)):mesa(x,y,z,r,x*.09+4,200,220)
pic(12,205,-8,46,8,9.3,(3,0),.8,RO,st=.14,amp=.7);pic(-52,215,-8,60,10,10.1,(-2,0),.7,RO,st=.14,amp=.7)
CC=[cristal(CR,30+i,11) for i in range(6)];f_=rayon();random.seed(5);nb=0
for cx,cy,k in((-17,33,9),(23,40,10),(-34,78,9),(30,96,9),(4,140,8),(-60,150,8)):
    for _ in range(k):
        x=cx+random.gauss(0,3.2);y=cy+random.gauss(0,3.5);l,nn=f_(x,y,9)
        if l:put(random.choice(CC),l-Vector((0,0,.3)),(random.uniform(-.35,.35),random.uniform(-.35,.35),random.uniform(0,6)),random.uniform(.45,1.35)*(1+cy/150));nb+=1
    l,_n=f_(cx,cy,9)
    if l:point(l+Vector((0,-1,3)),700*(1+cy/25),(.10,.85,.95),1)
soleil((.86,.42,-.30),5.2,(1,.52,.30),.012);soleil((-.5,.6,-.6),.7,(.45,.40,1),.2)
print('cristaux',nb);rendre('s7',W0)
