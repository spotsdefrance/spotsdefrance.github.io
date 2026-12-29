import soundfile as sf,sys,json,subprocess,difflib,re,unicodedata
from faster_whisper import WhisperModel
n=sys.argv[1]; P=[p[0] for p in json.load(open("eps.json"))[n]["phrases"]]; subprocess.run(["ffmpeg","-v","error","-y","-i",f"{n}.mp4","-ac","1","-ar","16000",f"/tmp/v{n}.wav"],check=True)
s=" ".join(a.text.strip() for a in WhisperModel("small",device="cpu",compute_type="int8").transcribe(sf.read(f"/tmp/v{n}.wav",dtype="float32")[0],language="fr")[0]); N=lambda s:re.sub(r"[^a-z0-9]+","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())
print(round(difflib.SequenceMatcher(None,N(" ".join(P)),N(s),False).ratio(),3),s)
