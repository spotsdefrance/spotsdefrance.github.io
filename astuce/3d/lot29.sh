# toutes les images de l'astuce 29, reprise possible ; un processus par plan
export K=.8
R(){ ${PY:-python3} s29.py "$@" 2>&1 | grep -iE "error|Traceback|line "; echo "$(date +%T) $1"; }
S(){ python3 -c "import sys; n=int(sys.argv[2]); print(*[f'{sys.argv[1]}_{round(k/n,3):g}' for k in range(n+1)])" "$@"; }
I(){ seq 0 $2 | sed "s/^/$1_/"; }
SPP=32 R ouv_vide serre_vide loin_vide retire_vide fini_vide pointe_vide
export SPP=${SPP:-20}
R $(I ouv 44); R $(S serre 26); R $(I loin 29); R $(S retire 18); R $(I fini 29); R $(I pointe 15); R $(S fend 14)
echo FINI
