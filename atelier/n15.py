from sonlib import *
s=Son(1515);R=s.R
def filtre(m,lo,hi,p=1.2):q=np.fft.rfftfreq(m,1/sr);x=np.fft.irfft(np.fft.rfft(R.normal(size=m))*(q/(q+lo))/(1+(q/hi)**2)**p,m);return x/x.std()
for c in(0,1): # l'air qui circule sous la coupole, tres grave, puis feuillages
    s.o[:,c]+=s.b((f/(f+40))/(1+(f/150)**2)**1.2)*s.lent(14,.75,1)*.0105
    s.o[:,c]+=s.b((f/(f+300))/(1+(f/900)**2)**1.2)*s.lent(9,.35,1)*.0032
    s.o[:,c]+=s.b((f/(f+1800))**2/(1+(f/4200)**2)**1.6)*s.lent(6,.15,1)*.0011
t=0.
while t<D: # bassin du jardin
    t+=R.exponential(.11);d=R.uniform(.04,.12);t_,u=T(d);b=R.uniform(380,1050);s.pose(np.sin(2*np.pi*b*(1+.55*u)*t_)*np.sin(np.pi*u)*np.exp(-u*2.4),t%D,R.uniform(.0010,.0036),R.uniform(.8,1.3),False)
ACC=((73.42,110,164.81,220),(65.41,98,146.83,246.94),(58.27,87.31,146.83,220),(65.41,98,164.81,196)) # nappe : quatre accords tres lents
for k in range(12):
    d=52.;t_,u=T(d);e=np.sin(np.pi*u)**2
    for j,b in enumerate(ACC[k%4]):
        for dv,p in((.9985,.35),(1.0017,1.22)):s.pose(sum(a*np.sin(2*np.pi*b*dv*h*t_+h*k+j) for h,a in((1,1),(2,.22),(3,.06)))*e*(.8+.2*np.sin(2*np.pi*(.06+.02*j)*t_+j)),k*D/12,.0032/(1+.35*j),p)
def oiseau(t0,p,g): # petits oiseaux du parc, phrases flutees
    q=t0
    for j in range(R.integers(3,8)):
        d=R.uniform(.09,.26);b=R.uniform(1700,2900);a=R.uniform(-.22,.28);s.pose(chant(d,lambda u:b*(1+a*u+.05*np.sin(2*np.pi*u*R.uniform(.5,2))),((1,1),(2,.06)),1.2),q,g*R.uniform(.5,1),p);q+=d+R.uniform(.05,.30)
for k in range(34):oiseau((k+R.uniform(0,.9))*D/34,R.uniform(.25,1.32),R.uniform(.0007,.0018))
for t0,p0,p1 in((38,.30,1.27),(148,1.27,.30),(262,.30,1.27),(362,1.27,.30)): # monorail : souffle et chant electrique, deux notes en station
    d=34.;t_,u=T(d);e=np.sin(np.pi*u)**2.2;pp=p0+(p1-p0)*u;b=92*(1+.35*np.sin(np.pi*u));x=filtre(len(u),70,420)*.8+.55*np.sin(2*np.pi*np.cumsum(b)/sr)+.2*np.sin(2*np.pi*np.cumsum(b*3.01)/sr);s.pose(x*e*np.cos(pp),t0,.0062,0.);s.pose(x*e*np.sin(pp),t0,.0062,np.pi/2)
    for dt,b in((0,587.3),(.55,440.)):t_,u=T(2.6);s.pose((np.sin(2*np.pi*b*t_)+.25*np.sin(2*np.pi*2*b*t_))*np.exp(-t_*2.1)*np.minimum(1,t_/.02)*np.minimum(1,(2.6-t_)/.4),t0+d+2+dt,.0026,p1)
for k in range(15): # carillon de verre d'un balcon
    t0=(k+R.uniform(0,.9))*D/15;p=R.uniform(.3,.7)
    for j in range(R.integers(2,6)):b=float(R.choice((880,987.8,1174.7,1318.5,1480)));t_,u=T(3.);s.pose((np.sin(2*np.pi*b*t_)+.3*np.sin(2*np.pi*b*2.76*t_)*np.exp(-t_*4))*np.exp(-t_*1.9)*np.minimum(1,t_/.004)*np.minimum(1,(3-t_)/.4),t0+j*R.uniform(.25,.8),R.uniform(.0007,.0017),p)
s.fin('s15/son.wav',2.6,1900,.32,.85,.0565)
