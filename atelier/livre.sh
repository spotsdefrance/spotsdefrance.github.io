# livre.sh dossier "nom" slug seconde : assemble 3 h, extrait, miniature, puis morceaux dans /home/claude/depot
cd /home/claude/m5; O="$1/Slow Corner $2 3 heures.mp4"; python3 boucle.py $1/v.mp4 $1/son.m4a "$O" 10800 19688
ffprobe -v error -show_entries format=duration -of csv=p=0 "$O"
ffmpeg -v error -y -ss $4 -i "$O" -t 40 -vf scale=1280:-2 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 160k -movflags +faststart "$1/Slow Corner $2 extrait.mp4"
ffmpeg -v error -y -ss $(($4+12)) -i $1/v.mp4 -frames:v 1 -vf scale=1280:720 -q:v 2 "$1/Slow Corner $2 miniature.jpg"
mkdir -p ../depot; cd ../depot; rm -f $3_0*; split -b 30M -d "../m5/$O" $3_; cp "../m5/$1/Slow Corner $2 miniature.jpg" $3.jpg
echo "PRET slug=$3 parts=$(ls $3_* | wc -l) sha=$(sha256sum "../m5/$O" | cut -c1-16)"
