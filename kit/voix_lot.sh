# une vidéo par processus : la mémoire grossit d'une voix à l'autre, et au-delà de 6,2 Go tout devient 3 à 5 fois plus lent
. ${QW:-../qw}/bin/activate
export MALLOC_ARENA_MAX=2 ONEDNN_PRIMITIVE_CACHE_CAPACITY=8 MALLOC_TRIM_THRESHOLD_=65536 MALLOC_MMAP_THRESHOLD_=65536 HF_HUB_DISABLE_PROGRESS_BARS=1
for n in "$@"; do REF=voix_pote GUS=. python -u voix3.py a.json $n; done; echo VOIX FINIES
