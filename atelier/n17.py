from sonlib import *
s=Son(1717);R=s.R;s.vent(.0100,.0016,10)
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))**1.5/(1+(q/hi)**2)**p,m);return x/x.std()
# rumeur de la terrasse et du quai, sans mots
for c in(0,1):s.o[:,c]+=s.b((f/(f+170))**2/(1+(f/560)**2)**1.6)*s.lent(4,.5,1)*.0036
t=0.
while t<D:
    t+=R.exponential(.75);d=R.uniform(.16,.45);t_,u=T(d);b=R.choice((R.uniform(95,145),R.uniform(165,230)));ph=2*np.pi*np.cumsum(b*(1+.10*np.sin(np.pi*u*R.uniform(.6,1.6))))/sr;F1=R.uniform(330,620);x=sum(np.sin(k*ph+k)*np.exp(-((k*b-F1)/230)**2) for k in range(1,9));s.pose(x*np.sin(np.pi*u)**1.4,t%D,R.uniform(.0005,.0015),R.uniform(.3,1.1))
for k in range(46): # verres et tasses
    t0=R.uniform(0,D);b=R.uniform(1900,3300);p=R.uniform(.25,1.)
    for j in range(R.integers(1,3)):t_,u=T(.4);s.pose((np.sin(2*np.pi*b*t_)+.45*np.sin(2*np.pi*b*2.32*t_))*np.exp(-t_*15)*np.minimum(1,t_/.002),t0+j*R.uniform(.12,.3),R.uniform(.0005,.0013),p)
# coques et cordages qui travaillent, au rythme des vaisseaux
for k in range(44):
    d=R.uniform(.9,2.2);t_,u=T(d);b=R.uniform(70,150);x=np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.3*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.55+.45*np.sin(2*np.pi*R.uniform(11,19)*t_));X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);x=np.fft.irfft(X/(1+(q/700)**2),len(x));s.pose(x,(k+R.uniform(0,.9))*D/44,R.uniform(.0012,.0032),R.uniform(.25,1.0))
for k in range(20): # toile des ballons
    d=R.uniform(.9,1.9);t_,u=T(d);s.pose(filtre(len(u),90,480)*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*6*t_)),(k+R.uniform(0,.9))*D/20,R.uniform(.002,.0042),R.uniform(.25,1.),False)
# moteurs feutres de deux vaisseaux qui passent
for t0,d,b in((40,75,58),(250,90,49)):
    t_,u=T(d);x=sum(np.sin(2*np.pi*b*k*(1+.01*np.sin(.5*t_))*t_+k)/k**1.5 for k in(1,2,3))*(.72+.28*np.sin(2*np.pi*4.6*t_))*np.sin(np.pi*u)**2
    s.pose(x,t0,.0050,.55)
def cloche(b,t,g,p,d=7.):
    t_,u=T(d);s.pose(sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*k) for q,a,k in((.5,.45,.45),(1,1,.7),(1.2,.35,1.),(1.5,.25,1.3),(2,.4,1.8),(2.74,.10,2.8)))*np.minimum(1,t_/.012)*np.minimum(1,(d-t_)/1),t,g,p)
for t0 in(18,158,312): # cloche du port, deux coups doubles
    for j,b in enumerate((294,294,247,294)):cloche(b,t0+(0,.9,3.2,4.1)[j],.0034,.70)
def anche(b,d,g,t0,p): # concertina lointain
    t_,u=T(d);vb=1+.0025*np.sin(2*np.pi*5.1*t_)*np.minimum(1,t_/.5);e=np.minimum(1,t_/.09)*np.minimum(1,(d-t_)/.14);x=0
    for det in(.9982,1.0018):ph=2*np.pi*np.cumsum(b*det*vb)/sr;x=x+sum(np.sin(k*ph+k*det)*a for k,a in((1,1),(2,.55),(3,.38),(4,.16),(5,.10)))
    s.pose(x*e,t0,g,p)
G=[196.0,220.0,246.94,293.66,329.63,369.99,392.0,440.0,493.88,587.33];AC=((98.,146.83),(110.,164.81),(123.47,185.),(98.,146.83))
for k in range(9): # airs lents improvises, espaces
    q=(k+R.uniform(.08,.25))*D/9;i=int(R.integers(3,7));tp=R.uniform(.50,.62)
    for mes in range(R.integers(4,7)):
        a=AC[mes%4]
        for b in a:anche(b,tp*3*.98,.00085,q,.92)
        r_=R.choice(3);du=((1,1,1),(2,1),(1.5,.5,1))[r_];qq=q
        for dd in du:anche(G[i],dd*tp*.96,.00150*R.uniform(.85,1.1),qq,.92);qq+=dd*tp;i=int(np.clip(i+R.choice((-2,-1,-1,1,1,2)),0,9))
        q+=3*tp
    anche(G[3],tp*4,.0013,q,.92);anche(98.,tp*4,.0009,q,.92)
s.fin('s17/son.wav',2.2,2300,.3,.85,.0475)
