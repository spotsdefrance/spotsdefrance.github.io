# serie.sh s6 s7 s8 : rendus pleine taille puis sons, l'un apres l'autre ; chaque passe dans son propre processus (memoire)
cd /home/claude/m5
for d in "$@"; do i=${d#s}; for q in nuit prof masque; do [ $q = masque ] && ! grep -q "'masque'" $d.py && continue; python3 $d.py 1 ${SPP:-36} $q 2>&1 | grep -E "^RENDU|Error|Killed"; done; python3 p$i.py; python3 n$i.py && ffmpeg -v error -y -stream_loop 2 -i $d/son.wav -c:a aac -b:a 160k $d/son.m4a; ffmpeg -hide_banner -i $d/son.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1; echo "PRET $d"; done
