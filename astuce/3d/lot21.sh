# ordre : macrob et table_0…2 (pas de .25) puis ceci. PY = python où bpy est installé
export K=.8 SPP=28
R(){ T=(); for n in "$@"; do [ -s im/$n.jpg ] || T+=($n); done; [ ${#T[@]} -gt 0 ] && ${PY:-python3} s3d.py "${T[@]}" 2>&1 | grep -i "error\|Traceback"; }
R macrob table_0 table_0.25 table_0.5 table_0.75 table_1 table_1.25 table_1.5 table_1.75 table_2; R $(seq 0 17 | awk '{printf "vide_%.1f ",15-12*$1/17}'); R plein_3 plein_5 plein_7 plein_9.5 plein_12 plein_14 plein_16
R $(seq -f 'ronge_%g' 0 6); R cle_0.5 cle_1.5 cle_2.5
R $(seq -f 'ouv_%g' 0 26); R $(seq -f 'ouv_%g' 27 53); echo FINI
