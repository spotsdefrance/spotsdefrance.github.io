from sonlib import *
s=Son(69);R=s.R;s.vent(.013,.0012,9);s.bande(700,3600,.0042,6,.35) # brise et feuillages
for c in(0,1): # ruisseau au loin
    s.o[:,c]+=s.b((f/(f+300))**2/(1+(f/1100)**2)**1.5)*s.lent(2.5,.7,1)*.0038
t=0.
while t<D: # petites bulles du ruisseau
    t+=R.exponential(.16);t_,u=T(R.uniform(.03,.08));b=R.uniform(420,1100);s.pose(np.sin(2*np.pi*b*(1+.5*u)*t_)*np.sin(np.pi*u)*np.exp(-u*3),t%D,R.uniform(.0006,.0022),R.uniform(.5,1.1))
esp=[] # oiseaux : chaque espece a ses motifs
for i in range(7):
    b=R.uniform(2300,4300);esp.append([(b*R.uniform(.8,1.25),R.uniform(-.22,.22),R.uniform(.06,.20),R.uniform(.05,.16),R.integers(0,2)) for _ in range(R.integers(3,7))])
for i,m in enumerate(esp):
    t=R.uniform(0,14);p=R.uniform(.25,1.32);g=R.uniform(.0012,.0034)
    while t<D:
        q=t
        for b,gl,d,pa,tr in m:
            s.pose(chant(d,lambda u:b*(1+gl*(u-.5)+(.05*np.sin(2*np.pi*24*u*d*1.0) if tr else 0)),((1,1),(2,.08)),1.1),q,g*R.uniform(.7,1.1),p);q+=d+pa
        t=q+(R.uniform(1.2,3) if R.random()<.45 else R.uniform(9,30))
for k in range(5): # alouette tres loin
    t=R.uniform(0,D);p=R.uniform(.4,1.2);e=R.uniform(9,16);q=0
    while q<e:
        d=R.uniform(.04,.10);b=R.uniform(3000,5000);gl=R.uniform(-.2,.25);s.pose(chant(d,lambda u:b*(1+gl*u),((1,1),),1),t+q,.0008*np.sin(np.pi*q/e),p);q+=d+R.uniform(.01,.05)
t=0. # ailes des moulins : souffle grave regulier, et bois qui craque doucement
while t<D-3:
    d=4.2;t_,u=T(d);m=len(u);q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+60))/(1+(q/230)**2)**1.2,m);s.pose(x/x.std()*np.sin(np.pi*u)**2.5,t,.0075,.62);t+=4.2857142
for k in range(26):
    d=R.uniform(.5,1.3);t_,u=T(d);b=R.uniform(90,170);s.pose(np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.2*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*19*t_)),R.uniform(0,D),.0008,R.uniform(.5,1.1))
for k in range(8): # abeille qui passe
    d=R.uniform(4,7);t_,u=T(d);b=R.uniform(190,230);x=np.sin(2*np.pi*np.cumsum(b*(1+.04*np.sin(2*np.pi*.7*t_)))/sr);x=x+.5*np.sin(2*np.pi*np.cumsum(2*b*(1+.04*np.sin(2*np.pi*.7*t_)))/sr);s.pose(x*np.sin(np.pi*u)**3,R.uniform(0,D),.0011,R.uniform(.3,1.27),False)
s.fin('s9/son.wav',1.4,3200,.45,.6,.046)
