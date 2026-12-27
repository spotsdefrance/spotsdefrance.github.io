for n in 37 38 39 40 41 42 43 44 45; do
 while ! grep -aq "PRET $n" v.log; do sleep 5; done
 python3 film.py $n v >> r.log 2>&1; python3 film.py $n p .16 >> r.log 2>&1
done; echo FINI >> r.log
