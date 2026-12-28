import numpy as np,cv2,math,os,hashlib,subprocess
from concurrent.futures import ThreadPoolExecutor
R=6378137;PI=math.pi;os.makedirs('cache',exist_ok=True)
def get(u):
    p='cache/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p):
        for k in range(4):
            r=subprocess.run(['curl','-sf','-m','60','-o',p+'.t',u])
            if r.returncode==0: os.rename(p+'.t',p); break
        else: return None
    return open(p,'rb').read()
def merc(la,lo): return R*lo*PI/180,R*math.log(math.tan(PI/4+la*PI/360))
U={'n':lambda z,x,y:f'https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg','s':lambda z,x,y:f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg','i':lambda z,x,y:f'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTHOIMAGERY.ORTHOPHOTOS&STYLE=normal&TILEMATRIXSET=PM&FORMAT=image/jpeg&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}'}
def img(la,lo,mpp,w,h,s,z=None):
    """mosaïque centrée, mpp = mètres au sol par pixel"""
    k=1/math.cos(la*PI/180);rm=mpp*k;mx,my=merc(la,lo);z=z or min({'n':8,'s':14,'i':19}[s],math.ceil(math.log2(2*PI*R/256/rm)-.1));T=2*PI*R/2**z;x0,y0=mx-w/2*rm,my+h/2*rm
    X0,X1=int((x0+PI*R)//T),int((x0+w*rm+PI*R)//T);Y0,Y1=int((PI*R-y0)//T),int((PI*R-y0+h*rm)//T);M=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256,3),np.uint8)
    def f(a):
        X,Y=a;b=get(U[s](z,X,Y));i=cv2.imdecode(np.frombuffer(b,np.uint8),1) if b else None
        if i is not None:M[(Y-Y0)*256:(Y-Y0+1)*256,(X-X0)*256:(X-X0+1)*256]=cv2.resize(i,(256,256))
    with ThreadPoolExecutor(8) as e:list(e.map(f,[(X,Y) for X in range(X0,X1+1) for Y in range(Y0,Y1+1)]))
    p=T/256/rm;return cv2.warpAffine(M,np.float32([[p,0,(X0*T-PI*R-x0)/rm],[0,p,(y0-(PI*R-Y0*T))/rm]]),(w,h),flags=cv2.INTER_AREA if p<1 else cv2.INTER_CUBIC)
def alt(la,lo,mpp,w,h,q='MNS'):
    k=1/math.cos(la*PI/180);rm=mpp*k;mx,my=merc(la,lo);L=f'IGNF_LIDAR-HD_{q}_ELEVATION.ELEVATIONGRIDCOVERAGE.WGS84G' if q in('MNS','MNT') else q
    b=get(f'https://data.geopf.fr/wms-r/wms?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS={L}&STYLES=normal&CRS=EPSG:3857&BBOX={mx-w/2*rm},{my-h/2*rm},{mx+w/2*rm},{my+h/2*rm}&WIDTH={w}&HEIGHT={h}&FORMAT=image/x-bil;bits=32')
    if not b or len(b)!=w*h*4:print('alt',q,b[:300] if b else None);return None
    return np.frombuffer(b,np.float32).reshape(h,w)
