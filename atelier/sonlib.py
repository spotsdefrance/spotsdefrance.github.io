import numpy as np
from scipy.io import wavfile
sr=48000;n=19688*1024;D=n/sr;f=np.fft.rfftfreq(n,1/sr)
class Son:
    def __init__(s,g):s.R=np.random.default_rng(g);s.o=np.zeros((n,2),'f4');s.l=np.zeros((n,2),'f4')
    def b(s,g):x=np.fft.irfft(((s.R.normal(size=f.size)+1j*s.R.normal(size=f.size))*g).astype('c8'),n).astype('f4');return x/x.std()
    def lent(s,T,lo,hi):return lo+(hi-lo)*np.clip(s.b(np.exp(-(f*T)**2)*(f>0))*.4+.5,0,1)
    def pose(s,x,t0,g,p,loin=True):
        d=s.l if loin else s.o;i=(int(t0*sr)+np.arange(len(x)))%n;d[i,0]+=(x*g*np.cos(p)).astype('f4');d[i,1]+=(x*g*np.sin(p)).astype('f4')
    def vent(s,g=.02,sif=.006,T=7):
        v=s.lent(T,.05,1)
        for c in(0,1):s.o[:,c]+=s.b((f/(f+60))/(1+(f/260)**2))*(.4+.6*v)*g+s.b(np.exp(-((f-390)/120)**2))*v**2*s.lent(3,.3,1)*sif+s.b(np.exp(-((f-700)/140)**2))*v**3*s.lent(2,.2,1)*sif*.5
    def bande(s,lo,hi,g,T=5,mi=.6):
        for c in(0,1):s.o[:,c]+=s.b((f/(f+lo))**2/(1+(f/hi)**2)**1.5)*s.lent(T,mi,1)*g
    def fin(s,nom,rev=1.5,cut=1500,sec=.2,hum=.9,niv=.05):
        m=int(6*sr);t=np.arange(m)/sr;q=np.fft.rfftfreq(m,1/sr)
        for c in(0,1):
            h=np.fft.irfft(np.fft.rfft(s.R.normal(size=m)*np.exp(-t/rev))/(1+(q/cut)**2),m);h/=np.sqrt((h**2).sum());hh=np.zeros(n,'f4');hh[:m]=h;s.o[:,c]+=sec*s.l[:,c]+hum*np.fft.irfft(np.fft.rfft(s.l[:,c])*np.fft.rfft(hh),n).astype('f4')
        o=s.o*(niv/s.o.std());o=np.tanh(o*1.1)/1.1;print(nom,'crete',abs(o).max().round(3));wavfile.write(nom,sr,(o*32767).astype('i2'))
def T(d):m=int(d*sr);return np.arange(m)/sr,np.arange(m)/m
def chant(d,fr,harm=((1,1),(2,.3),(3,.12)),env=1.3):
    t,u=T(d);ph=2*np.pi*np.cumsum(fr(u)*np.ones(len(u)))/sr;return sum(a*np.sin(k*ph+k) for k,a in harm)*np.sin(np.pi*u)**env
