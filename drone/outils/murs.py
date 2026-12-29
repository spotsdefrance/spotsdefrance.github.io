# murs.py nom [demi-largeur m] : remparts et murs de la BD TOPO marqués 3 dans bat.bin (pierre nue, sans fenêtres)
import sys,json,numpy as np,cv2;from geo import *
n=sys.argv[1];L=float(sys.argv[2]) if len(sys.argv)>2 else 3;I=json.load(open(f'd/{n}/info.json'));la,lo=I['la'],I['lo'];h=450;a=h/110900;b=h/(111320*math.cos(la*PI/180));k=1/math.cos(la*PI/180);mx,my=merc(la,lo);M=np.zeros((1800,1800),np.uint8)
for t in('construction_lineaire','construction_surfacique'):
    F=json.loads(get(f"https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:{t}&SRSNAME=EPSG:4326&OUTPUTFORMAT=application/json&COUNT=1000&BBOX={la-a},{lo-b},{la+a},{lo+b},urn:ogc:def:crs:EPSG::4326"))['features'];C={}
    for f in F:
        x=f['properties'].get('nature');C[x]=C.get(x,0)+1;g=f['geometry']
        if t!='construction_lineaire':continue
        for l in(g['coordinates'] if g['type'][:5]=='Multi' else [g['coordinates']]):
            q=[]
            for c in l:x,y=merc(c[1],c[0]);q.append(((x-mx)/k/.5+900,900-(y-my)/k/.5))
            cv2.polylines(M,[np.int32(np.array(q)*8)],False,255,int(L*4),shift=3)
    print(t,C)
B=np.fromfile(f'd/{n}/bat.bin',np.uint8).reshape(1800,1800);B[B==3]=0;B[(M>0)&(B==0)]=3;B.tofile(f'd/{n}/bat.bin');cv2.imwrite(f'murs-{n}.png',cv2.resize(np.where(B==3,255,B//4).astype(np.uint8),(900,900)))
