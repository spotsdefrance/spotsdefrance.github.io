# toutes les images de l'astuce 27, reprise possible (saute celles déjà faites)
export K=.8 SPP=${SPP:-28}
R(){ T=(); for n in "$@"; do [ -s im/$n.jpg ] || T+=($n); done; [ ${#T[@]} -gt 0 ] && ${PY:-python3} s27.py "${T[@]}" 2>&1 | grep -i "error\|Traceback"; }
# une pose par image de film pour tout ce qui bouge vite : le calcul d'images intermédiaires déforme les grands mouvements
R trou sale metre_5 gliss_12 cote_0 ouv_0; R $(seq 0 19 | sed 's/^/cote_/') $(seq 0 19 | sed 's/^/ouv_/'); R $(for k in $(seq 8 18); do echo cote_$k.5 ouv_$k.5; done)
R $(python3 -c "print(*[f'metre_{k/5:g}' for k in range(26)])"); R $(python3 -c "print(*[f'mur_{k/4:g}' for k in range(17)])"); R $(python3 -c "print(*[f'gliss_{k/4:g}' for k in range(49)])"); echo FINI
