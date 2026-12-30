# toutes les images de l'astuce 28, reprise possible (s28.py saute celles déjà faites) ; un processus par plan pour garder la mémoire basse
export K=.8 SPP=${SPP:-28}
R(){ ${PY:-python3} s28.py "$@" 2>&1 | grep -iE "error|Traceback|line "; echo "$(date +%T) $1"; }
S(){ python3 -c "import sys; a,b,n=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); print(*[f'{sys.argv[1]}_{round(a+(b-a)*k/n,3):g}' for k in range(n+1)])" "$@"; }
R ouv_vide0 ouv_vide1 tour_vide0 tour_vide1 acc_vide plan_vide plan_fin cray_vide0 cray_vide1 haut_fond haut_trait haut_metre pa_0 pb_0
R $(S fente 0 8 8)
R $(S pa 0 1 6)
R $(S pb 0 1 6)
R $(S acc 0 1 28)
R $(S plan 3 24.6 48)
R $(S tour 72 108 24)
R $(S cray -91 -69 20)
R $(S ouv -238 -103 72)
echo FINI
