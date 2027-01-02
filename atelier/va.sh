# va.sh sN ech spp passes : brouillon en arriere-plan, journal sN.log
cd /home/claude/m5; (python3 $1.py $2 $3 $4 2>&1 | grep -vE "Deprec|cycles|^Fra|Saved|Time:|^$"; [ -z "$5" ] && python3 p${1#s}.py && ./monde2 $1 7200 ${IM:-900} | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -i - -frames:v 1 -q:v 3 t_$1.jpg; echo FINI) > $1.log 2>&1
