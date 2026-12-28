from sonlib import *
s=Son(41);s.vent(.022,.008);R=s.R
def rugi(d,b):
    t,u=T(d);fr=b*(1+.55*np.sin(np.pi*u)**2-.25*u)*(1+.03*np.cumsum(R.normal(size=len(u)))/np.sqrt(len(u)));ph=2*np.pi*np.cumsum(fr)/sr;return sum(np.sin(k*ph+k)/k**.8 for k in range(1,9))*(1+.5*np.sin(2*np.pi*27*t))*np.sin(np.pi*u)**1.5
for t in(31,88,140,197,251,306,372):s.pose(rugi(R.uniform(2.4,3.8),R.uniform(70,95)),t,.0075,R.uniform(.3,1.2))
for t in(52,118,226,291,349,401): # petits dans le nid
    for k in range(R.integers(2,5)):s.pose(chant(.28,lambda u:620+420*np.sin(np.pi*u)-150*u,((1,1),(2,.5),(3,.3))),t+k*.45,.0035,.6)
for t0 in(44,102,160,205,275,330,392): # battements d'ailes
    for k in range(7):
        t,u=T(.7);x=np.fft.irfft(np.fft.rfft(R.normal(size=len(u)))/(1+(np.fft.rfftfreq(len(u),1/sr)/170)**2),len(u));s.pose(x/x.std()*np.sin(np.pi*u)**3,t0+k*1.45,.010*np.sin(np.pi*(k+.5)/7),.4+.1*k)
s.fin('s1/son.wav')
