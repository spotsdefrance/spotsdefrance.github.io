from sonlib import *
s=Son(67);R=s.R;s.vent(.020,.0048,8);s.bande(1400,5200,.0016,4,.2)
for c in(0,1): # nappe grave et lente
    for b in(55.,82.4,110.,164.8):
        n_=round(b*D)/D;t_=np.arange(n)/sr;s.o[:,c]+=(np.sin(2*np.pi*n_*t_+c*1.3+b)*s.lent(14,.0,1)*.0052*(55/b)**.5).astype('f4')
for k in range(24): # chant lointain des cristaux
    t0=R.uniform(0,D);b=R.choice([220,277.2,329.6,440,554.4,659.3]);s.pose(chant(R.uniform(6,10),lambda u:b*(1+.0015*np.sin(2*np.pi*5*u)),((1,1),(2.01,.35),(3.02,.12),(4.9,.05)),1.6),t0,R.uniform(.0014,.0030),R.uniform(.3,1.27))
for k in range(9):
    d=R.uniform(6,10);t_,u=T(d);x=np.fft.irfft(np.fft.rfft(R.normal(size=len(u)))/(1+(np.fft.rfftfreq(len(u),1/sr)/70)**4),len(u));s.pose(x/x.std()*np.sin(np.pi*u)**2,R.uniform(0,D),.008,R.uniform(.5,1.1))
s.fin('s7/son.wav',2.8,1800,.15,1.0,.050)
