import sys,json,numpy as np,cv2; from geo import *
def bat(nom,m=.5,n=1800):
    d=f'd/{nom}';I=json.load(open(d+'/info.json'));la,lo=I['la'],I['lo'];h=m*n/2;dla=h/110900;dlo=h/(111320*math.cos(la*PI/180));M=np.zeros((n,n),np.uint8);k=1/math.cos(la*PI/180);mx,my=merc(la,lo);st=0;N=0
    while 1:
        b=get(f"https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:batiment&SRSNAME=EPSG:4326&OUTPUTFORMAT=application/json&COUNT=1000&STARTINDEX={st}&BBOX={la-dla},{lo-dlo},{la+dla},{lo+dlo},urn:ogc:def:crs:EPSG::4326")
        F=json.loads(b)['features'] if b else []
        for f in F:
            g=f['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
            for p in P:
                q=[]
                for c in p[0]:x,y=merc(c[1],c[0]);q.append(((x-mx)/k/m+n/2,n/2-(y-my)/k/m))
                cv2.fillPoly(M,[np.int32(np.array(q)*8)],255,shift=3)
        N+=len(F);st+=1000
        if len(F)<1000:break
    M=cv2.dilate(M,np.ones((7,7)));M.tofile(d+'/bat.bin');print(nom,'batiments',N,round((M>0).mean(),3))
if __name__=='__main__':bat(sys.argv[1])
