# rendre.sh sN Nom slug "message" : livre, reporte, commit, push des deux branches
cd /home/claude/m5; i=${1#s}; sh livre.sh $1 "$2" $3 ${5:-60} > l$i.log 2>&1; cat l$i.log
cd /home/claude/envoi; git add -A; git commit -qm wip; git pull -q --rebase origin slowcorner || exit 1; git reset -q --soft origin/slowcorner; python3 ../m5/pret.py ../m5/l$i.log
mkdir -p atelier/$1; cp ../m5/$1/*.txt ../m5/$1/*.json atelier/$1/ 2>/dev/null; cp ../m5/$1.py ../m5/p$i.py ../m5/n$i.py ../m5/rendre.sh atelier/; git add -A
git commit -qm "Slow Corner : $4

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_018mKE4uVjwUZbMTmKcUsFuV"; git push -q origin slowcorner; git ls-remote origin slowcorner | cut -c1-12; git rev-parse HEAD | cut -c1-12
python3 -c "
import json,glob,os
for x in json.load(open('file.json')):
    if x['statut'] in('programmée','publiée'):[os.remove(f) for f in glob.glob('/home/claude/depot/'+x['slug']+'_*')+glob.glob('/home/claude/depot/'+x['slug']+'.jpg')]"
sh /home/claude/m5/pousse.sh; ls /home/claude/depot
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 "../m5/$1/Slow Corner $2 3 heures.mp4"
