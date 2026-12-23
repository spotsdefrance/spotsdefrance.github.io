"""teaser.py n [n...] : fabrique la fin « prochain épisode » de l'épisode n (aperçu de n+1) et l'assemble dans final/"""
import sys,json,subprocess,glob,os,re,unicodedata
from moteur import *
from kokoro_onnx import Kokoro
TZ=json.load(open("teaser.json")); EP=json.load(open("eps.json"))  # teaser.json : {"n": [phrase, n° de phrase à montrer]} pour l'épisode n
def nom(n):
    t=EP[str(n)]["titre"].replace("’"," ").replace("'"," "); t=unicodedata.normalize("NFD",t).encode("ascii","ignore").decode(); return f"Gus {n:02d} - {re.sub(r'[^A-Za-z0-9 ]',' ',t)}.mp4"
def faire(n,k):
    m=n+1; tx,q=TZ[str(m)]; last=str(m) not in EP; src=n if last else m
    N=ep(src); N.hint=False; i=int(q); t0=N.fin+1.6 if q==99 else N.T(i,q-i)+.1
    parts=re.split(r"(?<=[.!?])\s+",("" if last else "La prochaine fois : ")+tx+" La suite est sur mon compte."); ph=[]; bufs=[np.zeros(int(.45*24000),'f4')]; t=.45
    for s in parts:
        a,sr=k.create(s,voice="ff_siwis",speed=.95,lang="fr-fr"); z=np.where(np.abs(a)>.01)[0]; a=a[max(0,z[0]-400):z[-1]+1200]; d=len(a)/sr; ph.append([s,t,t+d]); bufs+=[a,np.zeros(int(.2*sr),'f4')]; t+=d+.2
    dur=t+.75; v=np.concatenate(bufs); v=v/np.abs(v).max()*.89
    class V: pass
    v2=V(); v2.ph=ph; M=mots(v2); X=np.zeros(int(dur*SR)); vv=np.interp(np.arange(int(len(v)*SR/24000))*24000/SR,np.arange(len(v)),v)[:len(X)]; X[:len(vv)]+=vv*.95
    for j,s in enumerate((0,4,7,12,7,4)*4):
        a=int((.05+j*.19)*SR)
        if a<len(X)-SR//2: w=pluck(196*2**(s/12),1.2)[:len(X)-a]; X[a:a+len(w)]+=w*.13
    w=fxs('ding'); X[2000:2000+len(w)]+=w*.7; X*=np.minimum(1,(dur-np.arange(len(X))/SR)/.4); wav=f"teas/{n:02d}.wav"; sf.write(wav,np.tanh(X).astype('f4')*.97,SR)
    out=f"teas/{n:02d}.mp4"; big=K.ImageSurface(K.FORMAT_RGB24,W,H); sm=K.ImageSurface(K.FORMAT_RGB24,W,H); bg=N.tint
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",wav]+ENC+[out],stdin=subprocess.PIPE)
    for f in range(int(dur*FPS)):
        t=f/FPS; frame(N,[],min(N.dur-.05,t0+t),sm,f); c=K.Context(big); c.set_source_rgb(*mix(bg,OR,.16)); c.paint(); c.set_line_cap(1); c.set_line_join(1)
        e=ez(t/.35); z=.66*(.9+.1*e+.012*t); cx,cy=CX,960; ww,hh=W*z,1290*z; c.save(); c.translate(cx,cy+60*(1-e)); r=46; x0,y0=-ww/2,-hh/2
        c.new_sub_path(); c.arc(x0+ww-r,y0+r,r,-pi/2,0); c.arc(x0+ww-r,y0+hh-r,r,0,pi/2); c.arc(x0+r,y0+hh-r,r,pi/2,pi); c.arc(x0+r,y0+r,r,pi,1.5*pi); c.close_path(); pa=c.copy_path(); c.save(); c.clip(); c.scale(z,z); c.set_source_surface(sm,-CX,-1000); c.paint(); c.restore(); c.new_path(); c.append_path(pa); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); c.restore()
        class DD: pass
        d=DD(); d.c=c; d.t=t; d.bg=mix(bg,OR,.16); sous(d,M,None)
        c.select_font_face(FT,0,1); c.set_font_size(56); s="Bientôt" if last else "Prochain épisode"; l=c.text_extents(s)[4]; c.move_to(CX-l/2,228); c.set_source_rgb(*mix(OR,(0,0,0),.12)); c.show_text(s)
        c.set_font_size(54); s="Bientôt sur mon compte" if last else "La suite sur mon compte"; l=c.text_extents(s)[4]; c.move_to(CX-l/2,1500); c.set_source_rgb(*INK); c.show_text(s)
        p.stdin.write(big.get_data())
    p.stdin.close(); assert p.wait()==0
    open(f"teas/{n:02d}.txt","w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in(glob.glob(f"out/Gus {n:02d} *.mp4")[0],out)))
    fin="final/"+nom(n); subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"teas/{n:02d}.txt","-c","copy","-movflags","+faststart",fin],check=True); print(fin,round(dur,1),flush=True)
if __name__=="__main__":
    k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin"); [faire(int(x),k) for x in sys.argv[1:]]
