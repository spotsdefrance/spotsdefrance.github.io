from prep import *
sky=deg([(0,(.006,.014,.040)),(300,(.010,.035,.070)),(620,(.022,.085,.11)),(1080,(.03,.10,.13))])+etoiles(1500,3,.55)*(1-.7*ss(300,640,y))[...,None]
for i,(y0,a1,f1,p1,h,al) in enumerate(((330,75,.0042,.4,330,1.0),(215,55,.0061,2.2,260,.62),(430,40,.0088,4.,220,.6))): # rideaux d'aurore
    X=np.arange(W,dtype='f4');ba=y0+a1*np.sin(X*f1+p1)+a1*.45*np.sin(X*f1*2.7+p1*2)+a1*.16*np.sin(X*f1*7.1+i);R=np.random.default_rng(40+i);st=cv2.GaussianBlur(R.normal(size=(1,W)).astype('f4'),(0,0),7)[0]+1.6*cv2.GaussianBlur(R.normal(size=(1,W)).astype('f4'),(0,0),26)[0]*2;st=np.clip(.62+.30*st/st.std(),.08,1.6);lg=cv2.GaussianBlur(R.normal(size=(1,W)).astype('f4'),(0,0),130)[0];lg=np.clip(.6+.45*lg/lg.std(),.05,1.4)
    u=(ba[None]-y)/h;e=np.where(u>0,np.exp(-u*2.3),np.exp(u*17))*st*lg*al;t=np.clip(u*1.2,0,1)[...,None];sky+=e[...,None]*((1-t)*np.array([.05,.95,.42])+t*np.array([.42,.12,.85])).astype('f4')
hc=deg([(0,(.018,.07,.12)),(560,(.045,.17,.22)),(1080,(.04,.13,.18))])
prep('s6',sky,hc,.40,1.,.05,1.1,seuil=.7,halo=(.35,11),sat=1.08)
