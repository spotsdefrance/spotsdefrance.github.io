from sonlib import *
s=Son(71);R=s.R
for c in(0,1): # pluie : rideau lointain + toits proches
    s.o[:,c]+=s.b((f/(f+450))**1.5/(1+(f/2600)**2)**1.0)*s.lent(16,.72,1)*.0175
    s.o[:,c]+=s.b((f/(f+2200))**2/(1+(f/6500)**2)**1.2)*s.lent(11,.5,1)*.0050
    s.o[:,c]+=s.b((f/(f+45))/(1+(f/190)**2))*s.lent(9,.5,1)*.0085
def gouttes(dt,b0,b1,g0,g1,dec,loin):
    t=0.
    while t<D:
        t+=R.exponential(dt);d=R.uniform(.03,.07);t_,u=T(d);b=R.uniform(b0,b1);s.pose(np.sin(2*np.pi*b*(1+.35*u)*t_)*np.exp(-t_*dec)*np.minimum(1,t_/.001),t%D,R.uniform(g0,g1),R.uniform(.2,1.37),loin)
gouttes(.035,900,3200,.0008,.0040,110,False) # tuiles
gouttes(.16,420,1100,.0020,.0070,60,True) # eau du canal
for i in range(4): # gouttieres regulieres
    p=R.uniform(.3,1.27);per=D/round(D/R.uniform(.7,1.7));b=R.uniform(600,1300);g=R.uniform(.004,.007)
    for t in np.arange(0,D-.1,per):
        t_,u=T(.09);s.pose(np.sin(2*np.pi*b*R.uniform(.94,1.06)*(1+.5*u)*t_)*np.exp(-t_*45),t+R.uniform(0,.12),g*R.uniform(.5,1),p)
for k in range(9): # tonnerre tres lointain
    d=R.uniform(7,13);t_,u=T(d);m=len(u);q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+25))/(1+(q/85)**2)**1.5,m);e=np.interp(t_,np.linspace(0,d,14),np.r_[0,R.uniform(.3,1,12),0])*np.minimum(1,u*7)*(1-u)**1.2;s.pose(x/x.std()*e,(k+.5+R.uniform(-.35,.35))*D/9,R.uniform(.016,.030),R.uniform(.4,1.17))
for t0 in(52,232): # cloche de la grande tour, assourdie
    for j in range(3):
        t_,u=T(7);b=164.8;s.pose(sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*g) for q,a,g in((.5,.6,.35),(1,1,.55),(1.19,.5,.8),(1.5,.3,1.),(2,.45,1.2),(2.75,.15,2.)))*np.minimum(1,t_/.02)*np.minimum(1,(7-t_)/1),t0+j*3.6,.0042,.85)
for k in range(12): # barques qui grincent sur leurs amarres
    d=R.uniform(.7,1.4);t_,u=T(d);b=R.uniform(110,180);s.pose(np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.25*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*20*t_)),R.uniform(0,D),.0011,R.uniform(.4,1.2))
s.fin('s11/son.wav',2.2,2000,.35,.7,.0388)
