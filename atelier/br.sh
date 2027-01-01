# br.sh sN [image] [echelle] [spp] : brouillon complet -> t_sN.jpg
cd /home/claude/m5; d=$1; i=${d#s}; if [ "${5:-r}" = r ]; then python3 $d.py ${3:-.4} ${4:-16} ${Q:-nuit,prof} 2>&1 | grep -vE "^Fra|Saved|^$|Time:|render" | tail -15; fi
python3 p$i.py && ./${M:-monde2} $d 7200 ${2:-900} | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -i - -frames:v 1 -q:v 3 t_$d.jpg
