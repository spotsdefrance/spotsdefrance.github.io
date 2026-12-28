from prep import *
sky=deg([(0,(.050,.035,.14)),(260,(.15,.075,.20)),(470,(.50,.20,.20)),(620,(.88,.42,.20)),(1080,(.6,.3,.2))])+tache(1560,560,560,170,(.55,.25,.06))+etoiles(700,5,.30)*(1-ss(60,360,y))[...,None]
def planete(cx,cy,R,c1,c2,g,sol=(.78,.30,.55),bandes=9,inc=-.32,op=.93):
    global sky
    X=(x-cx)/R;Y=(y-cy)/R;q=X*X+Y*Y;Z=np.sqrt(np.clip(1-q,0,1));ca,sa=np.cos(inc),np.sin(inc);v=-X*sa+Y*ca;b=np.sin(v*bandes+1.1*np.sin(v*bandes*2.3+g)+.35*bruit(60,g,4,3.)*(1-q.clip(0,1)))*.5+.5;b=np.clip(b+.10*bruit(26,g+1,4,4.),0,1)[...,None];s=np.array(sol)/np.linalg.norm(sol);l=np.clip(X*s[0]-Y*s[1]*1+Z*s[2]*.55+.06,0,1)**.8;c=(np.array(c1,'f4')*(1-b)+np.array(c2,'f4')*b)*(l[...,None]*1.25+.03)+(np.clip(1-Z,0,1)**3*l)[...,None]*np.array([.5,.25,.2],'f4')
    m=np.clip((1-np.sqrt(q))*R+.5,0,1)[...,None]*op;c=c+sky*.55*(1-l[...,None]);return c.astype('f4'),m.astype('f4')
cx,cy,R=560,235,205;c,m=planete(cx,cy,R,(.62,.30,.18),(.95,.70,.46),3);ca,sa=np.cos(-.32),np.sin(-.32);X=((x-cx)*ca+(y-cy)*sa)/R;Y=(-(x-cx)*sa+(y-cy)*ca)/R
rr=np.sqrt(X*X+(Y/.20)**2);an=ss(1.30,1.36,rr)*(1-ss(2.24,2.32,rr))*(.55+.30*np.sin(rr*41)+.22*np.sin(rr*97+1))*(1-.85*np.exp(-((rr-1.86)/.035)**2));an=np.clip(an,0,1)[...,None]*.62;om=1-.8*((X<-.15)&(np.abs(Y*1.02-X*.0)<.42))[...,None]*ss(1.28,1.4,rr)[...,None]*0;cA=np.array([.95,.66,.47],'f4')*.85*om
der=(Y<0)[...,None];sky=np.where(der,sky*(1-an)+cA*an,sky);sky=sky*(1-m)+c*m;sky=np.where(~der,sky*(1-an)+cA*an,sky)
c,m=planete(1290,150,46,(.42,.34,.42),(.70,.58,.62),8,bandes=3);sky=sky*(1-m)+c*m
hz=ss(330,640,y)[...,None]*.55;sky=(sky*(1-hz)+deg([(0,(.5,.2,.2)),(620,(.9,.43,.22)),(1080,(.6,.3,.2))])*hz).astype('f4')
hc=np.array([.62,.29,.21],'f4')+tache(1560,560,640,300,(.32,.15,.03))
prep('s7',sky,hc,.62,1.05,.03,1.0,seuil=.95,halo=(.25,10),sat=1.03)
