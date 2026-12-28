import numpy as np,json,sys
def cam(out,la,lo,z,T0=4.0,TT=11.0,az0=-20,az1=150,d0=1.75e6,d1=430,d2=190,el=33,h=10,cx=2.6,cy=46.7,lookup=0,tz=.80,dx=0,dy=0):
    """z : altitude du sol ; el : angle au-dessus de l'horizon à la fin"""
    F=30;T=np.arange(int(TT*F)+1)/F;C=[]
    k=np.cos(np.radians(la));ox=(cx-lo)*111320*np.cos(np.radians((la+cy)/2));oy=(cy-la)*110900
    sm=lambda a,b,x:(lambda t:t*t*t*(t*(6*t-15)+10))(np.clip((x-a)/(b-a),0,1))
    for t in T:
        u=min(t/T0,1);s=u-(np.sin(2*np.pi*u)/(2*np.pi))*.55;ld=np.log(d0)+(np.log(d1)-np.log(d0))*s
        if t>T0-.8: ld+= -np.log(d1/d2)*sm(T0-.8,TT,t)
        d=np.exp(ld);w=(d/d0)**1.15 if d>d1*1.2 else (d/d0)**1.15
        tx,ty=ox*w+dx,oy*w+dy;tzv=z+h*(1-min(1,d/5e4))-(tx*tx+ty*ty)/(2*6371000)
        na=30*sm(1.2,0,t)*1.0 if 0 else 26*(1-sm(.2,1.9,t)); fin=(90-el)*sm(T0-1.5,T0+.9,t); nad=np.radians(na+fin+1.5)
        az=np.radians(-14*(1-sm(0,2.2,t))+az0*sm(T0-2.4,T0,t)+(az1-az0)*np.clip((t-T0+.6)/(TT-T0+.6),0,1)**1.12)
        # la caméra est "derrière" la cible, regarde vers l'azimut az
        f=np.array([np.sin(nad)*np.sin(az),np.sin(nad)*np.cos(az),-np.cos(nad)]);p=np.array([tx,ty,tzv])-f*d
        up=np.array([np.cos(nad)*np.sin(az),np.cos(nad)*np.cos(az),np.sin(nad)]);r=np.cross(f,up);C.append([*p,*f,*r,*up,tz])
    a=np.array(C)
    for c in range(3,12):a[:,c]=np.convolve(np.pad(a[:,c],3,mode='edge'),np.ones(7)/7,'valid')
    open(out,'wb').write(np.int32(len(a)).tobytes()+a.astype(np.float64).tobytes());return len(a)
