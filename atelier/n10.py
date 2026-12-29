from sonlib import *
s=Son(70);R=s.R
for c in(0,1): # air d'une salle immense, pluie tres douce sur la verriere
    s.o[:,c]+=s.b((f/(f+35))/(1+(f/170)**2))*s.lent(12,.6,1)*.0085+s.b((f/(f+900))**2/(1+(f/3800)**2)**1.4)*s.lent(9,.45,1)*.0050
# feu de cheminee discret : souffle et crepitements
for c in(0,1):s.o[:,c]+=s.b((f/(f+80))/(1+(f/330)**2)**1.3)*s.lent(1.1,.45,1)*.0050
t=0.
while t<D:
    t+=R.exponential(.42);d=R.uniform(.004,.022);t_,u=T(d);s.pose(R.normal(size=len(u))*np.exp(-u*6),t%D,R.choice([.004,.007,.013],p=[.6,.3,.1])*R.uniform(.5,1),R.uniform(.55,.95),False)
# horloge a balancier au loin
k=0
for t in np.arange(0,D-.2,D/round(D/1.25)):
    t_,u=T(.09);b=760 if k%2 else 610;s.pose((np.sin(2*np.pi*b*t_)+.5*np.sin(2*np.pi*b*2.7*t_))*np.exp(-t_*75),t,.0036,.95);k+=1
# pages tournees
for k in range(34):
    d=R.uniform(.35,.8);t_,u=T(d);m=len(u);q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+900))**2/(1+(q/4200)**2)**1.3,m);e=np.sin(np.pi*u**.7)**1.5*(.5+.5*np.clip(np.interp(t_,np.linspace(0,d,24),R.uniform(0,1.6,24)),0,1.6));s.pose(x/x.std()*e,R.uniform(0,D),R.uniform(.004,.008),R.uniform(.3,1.27))
# un livre pose, une chaise qui craque
for k in range(9):
    t_,u=T(.35);s.pose(np.sin(2*np.pi*R.uniform(75,115)*t_)*np.exp(-t_*26)+.25*R.normal(size=len(u))*np.exp(-t_*90),R.uniform(0,D),R.uniform(.010,.020),R.uniform(.4,1.2))
for k in range(8):
    d=R.uniform(.5,1.1);t_,u=T(d);b=R.uniform(140,220);s.pose(np.sign(np.sin(2*np.pi*np.cumsum(b*(1+.2*np.sin(np.pi*u)))/sr))*np.sin(np.pi*u)**2*(.6+.4*np.sin(2*np.pi*21*t_)),R.uniform(0,D),.0010,R.uniform(.4,1.2))
# sphere armillaire : longues notes de laiton, tres douces
for k in range(30):
    b=R.choice([146.8,196.,220.,293.7,329.6,392.,440.]);d=R.uniform(6,11);t_,u=T(d);x=sum(a*np.sin(2*np.pi*b*q*t_)*np.exp(-t_*g) for q,a,g in((1,1,.45),(2.0,.4,.7),(3.01,.16,1.1),(5.4,.05,2.)))*np.minimum(1,t_/.25);s.pose(x*np.minimum(1,(d-t_)/1.),R.uniform(0,D),R.uniform(.0020,.0042),R.uniform(.5,1.0))
s.fin('s10/son.wav',3.4,2400,.45,.8,.05)
