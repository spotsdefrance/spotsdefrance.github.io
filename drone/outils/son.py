# musique d'ambiance originale, entièrement calculée
import numpy as np,soundfile as sf
R=48000;N=20*R;t=np.arange(N)/R
def pad(fs,det=.35):
    y=np.zeros((N,2));rg=np.random.default_rng(3)
    for f in fs:
        for h,a in((1,1),(2,.42),(3,.2),(4,.09)):
            for c in(0,1):
                for d in(-det,det):y[:,c]+=a*np.sin(2*np.pi*(f*h+d*h**.5*(1+.3*c))*t+rg.uniform(0,6))/len(fs)
    return y
def notes(L,dec=1.6,bell=1):
    y=np.zeros((N,2))
    for i,(s,f,g) in enumerate(L):
        u=t-s;m=u>=0;e=np.where(m,np.exp(-np.clip(u,0,None)/dec)*np.clip(u/.006,0,1),0)
        x=e*(np.sin(2*np.pi*f*u)+bell*.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-np.clip(u,0,None)*3)+.3*np.sin(4*np.pi*f*u))*g
        p=.5+.3*(-1)**i;y+=np.c_[x*p,x*(1-p)]
    for d,g in((.31,.4),(.47,.3),(.73,.22),(1.1,.14)):
        k=int(d*R);z=np.zeros_like(y);z[k:]=y[:-k,::-1];y=y+z*g
    return y
def coeur(p):
    y=np.zeros(N)
    for s in np.arange(0,20,p):
        for o,g in((0,1),(.24,.6)):
            u=t-s-o;y+=np.where(u>=0,g*np.sin(2*np.pi*(46*u+1.6*(1-np.exp(-np.clip(u,0,None)/.03))))*np.exp(-np.clip(u,0,None)/.11),0)
    return y[:,None]
def fin(y,n):
    y=y/np.abs(y).max()*.8;sf.write(f'/home/claude/shorts/son-{n}.wav',y,R,subtype='PCM_16')
lfo=(.75+.25*np.sin(2*np.pi*t/7))[:,None]
A=[293.66,349.23,440,415.3];B=[293.66,440,587.33,523.25,440,349.23]
fin(pad([73.42,110,146.83,174.61])*.55*lfo+notes([(i*1.1+.2,A[i%4]*(2 if i%8>5 else 1),.22) for i in range(17)],1.5)+coeur(1.1)*.55,'sombre')
fin(pad([73.42,146.83,220,261.63])*.45*lfo+notes([(i*.55,B[i%6],.20 if i%2 else .27) for i in range(35)],1.1)+coeur(2.2)*.4,'mystere')
