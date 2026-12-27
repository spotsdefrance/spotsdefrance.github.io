cd /home/claude/tts; . qw/bin/activate
for n in 37 38 39 40 41 42 43 44 45; do REF=voix_pote GUS=/home/claude/s2 python -u voix3.py /home/claude/s2/scen.json $n; echo "PRET $n"; done
