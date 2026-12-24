rm -f out/*.tmp.mp4
while true; do n=0; for id in $(cat todo3.txt); do [ "$id" = END ] && { echo ALLDONE; exit; }; ls out/*-$id-3d.mp4 >/dev/null 2>&1 && continue; [ -e out/fail_$id ] && continue; n=1; echo "start $id $(date +%T)"; python3 film.py $id all || { echo "FAIL $id"; touch out/fail_$id; }; break; done; [ $n = 0 ] && sleep 5; done
