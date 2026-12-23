# renders ids listed in todo.txt one by one (2 processes each); keeps polling until a line "END"
i=1
while true; do id=$(sed -n "${i}p" todo.txt); if [ "$id" = END ]; then echo done; exit; fi
 if [ -z "$id" ]; then sleep 5; continue; fi; echo "start $id $(date +%T)"; python3 film.py $id all || echo "FAIL $id"; i=$((i+1)); done
