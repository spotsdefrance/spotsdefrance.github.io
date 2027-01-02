# toutes les images de l'astuce 31, reprise possible ; un processus par plan
export K=${K:-.8} SPP=${SPP:-20}
R(){ ${PY:-python3} s31.py "$@" 2>&1 | grep -iE "error|Traceback|line "; echo "$(date +%T) $1"; }
I(){ seq 0 $2 | sed "s/^/$1_/"; }
SPP=$((SPP*3/2)) R ouv_vide tient_vide vid_vide mord_vide cd_vide col_vide enf_vide cas_vide cas_fin bou_vide
R $(I ouv 25); R $(seq -7 7 | sed 's/^/tient_/'); R $(I cd 19); R $(I vid 23); R $(I col 23); R $(I enf 19); R $(I cas 19); R $(I mord 47); R $(I bou 23)
echo FINI
