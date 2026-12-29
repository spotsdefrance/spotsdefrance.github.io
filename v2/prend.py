"""prend.py n [vitesse] : récupère la voix de tts/g et cale les temps"""
import sys,json,subprocess
n=sys.argv[1]; v=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
e=json.load(open("/root/w/tts/g/eps.json"))[n]; r=lambda x:round(x/v,3)
e["phrases"]=[[p,r(a),r(b)] for p,a,b in e["phrases"]]; e["mots"]=[[[w,r(a),r(b)] for w,a,b in L] for L in e["mots"]]; e["fin"]=r(e["fin"])
E=json.load(open("eps.json")); E[n]=e; json.dump(E,open("eps.json","w"),ensure_ascii=False,indent=0)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"/root/w/tts/g/voix/{n}.wav","-af",f"atempo={v}",f"voix/{n}.wav"],check=True); print(n,e["fin"])
