while pgrep -f "bash queue.sh" >/dev/null; do sleep 3; done; sleep 2; pkill -f "film.py .* run"; pkill -f "film.py .* all"; sleep 1
for id in $(grep -v END todo.txt); do ls out/*-$id-3d.mp4 >/dev/null 2>&1 && continue; echo "start2 $id $(date +%T)"; python3 film.py $id all || echo "FAIL $id"; done; echo ALLDONE
