# retouche.py nom : recalcule seulement les images dont le sous-titre tient sur deux lignes, et les remplace dans film.mp4
import subprocess
from film import *
n=sys.argv[1];P=json.load(open('lieux.json'))[n];I=json.load(open(f'd/{n}/info.json'));z=P.get('z',I['z'])+P.get('dz',0);sub,TT=json.load(open(f'd/{n}/sub.json'));T0=P['cam'].get('T0',4.0);tc=sub[-1][0]-.1;W,H=1080,1920;N=int(TT*30)
f=ar(84,800);S2=[(a,b,x) for a,b,x in sub if f.getlength(x)>880];NM=nom(P);E={**os.environ,**{k:str(x) for k,x in P.get('env',{}).items()}};NEW={}
nu=P.get('nuit',0);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vg=(1-.55*(((xx/W-.5)**2)*1.3+((yy/H-.5)**2)*1.5))[...,None]
for a,b,x in S2:
    i0,i1=max(0,int(np.ceil(a*30-1e-6))),int(np.ceil(min(b,tc)*30-1e-6));nx=[s for s in sub if s[0]>a];q=cadre(x);print(x,i0,i1,flush=True)
    p=subprocess.Popen(['./t',f'd/{n}',f'd/{n}/cam.bin',str(W),str(H),str(P.get('spp',4)),str(i0),str(i1),'1',str(I['la']),str(I['lo']),str(z)]+[str(v) for v in P.get('mur',(.42,.40,.36))],stdout=subprocess.PIPE,env=E)
    for i in range(i0,i1):
        F=np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape(H,W,3).copy();t=i/30
        if nu and t>T0-.5:
            k=min(max((t-T0+.5)/(TT-T0-1.2),0),1);k=k*k*(3-2*k)*nu
            if k>.004:lut=[np.clip(255*((np.arange(256)/255.)**(1+.22*k))*(1-k*v),0,255).astype(np.uint8) for v in(.66,.56,.34)];G=cv2.merge([cv2.LUT(F[...,c],lut[c]) for c in range(3)]);F=(G*(1-k+k*vg)).astype(np.uint8)
        if t>T0-.3 and t<tc:pose(F,NM,min(1,(t-T0+.3)/.3))
        pose(F,q);NEW[i]=cv2.imencode('.png',F[...,::-1])[1]
r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'd/{n}/film.mp4','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
o=f'd/{n}/film2.mp4';e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',f'd/{n}/son.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','16','-c:a','aac','-b:a','192k',o],stdin=subprocess.PIPE)
i=0
while 1:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    e.stdin.write(cv2.imdecode(NEW[i],1)[...,::-1].tobytes() if i in NEW else b);i+=1
e.stdin.close();print('images',i,N,'code',e.wait())
