# toutes les images de l'astuce 30, reprise possible ; un processus par plan
export K=${K:-.8} SPP=${SPP:-20}
R(){ ${PY:-python3} s30.py "$@" 2>&1 | grep -iE "error|Traceback|line "; echo "$(date +%T) $1"; }
S(){ python3 -c "import sys; n=int(sys.argv[2]); print(*[f'{sys.argv[1]}_{round(k/n,3):g}' for k in range(n+1)])" "$@"; }
I(){ seq 0 $2 | sed "s/^/$1_/"; }
SPP=$((SPP*3/2)) R ouv_vide ouv_fin35 ouv_fin bon_vide bon_fin pose_vide env_vide vis_vide mac_0 mac_1
R $(I ouv 29); R $(I env 29); R $(S pose 60 | tr ' ' '\n' | awk -F_ '$2<=.551||$2>=.66'); R $(S aig 20); R $(S plat 14); R $(I vis 11); R $(I bon 29)
echo FINI
