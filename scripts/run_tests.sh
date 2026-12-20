#!/bin/bash
# 24 tests : 3 APIs x 4 charges x (get, write)
cd "$(dirname "$0")/.."
rm -rf results; mkdir results
docker compose up -d --build || exit 1
for api in spring:8080 express:3000 laravel:8000; do
  name=${api%:*}; port=${api#*:}
  docker compose stop spring express laravel
  docker compose start $name
  until curl -sf localhost:$port/api/products >/dev/null; do sleep 2; done
  for load in 10:5:60 50:10:120 100:15:180 200:20:240; do
    IFS=: read u ramp dur <<<"$load"
    for type in get write; do
      plan=testplan; [ $type = write ] && plan=write
      ./scripts/reset_db.sh
      id=${name}_${type}_${u}
      ( while true; do docker stats --no-stream --format "{{.CPUPerc}};{{.MemUsage}}" ${name}_app >> results/$id.stats; sleep 2; done ) &
      S=$!
      jmeter -n -t jmeter/$plan.jmx -Jport=$port -Jthreads=$u -Jramp=$ramp -Jduration=$dur -l results/$id.jtl -j results/$id.log
      kill $S
    done
  done
  docker logs ${name}_app > results/logs_$name.txt 2>&1
done
python3 scripts/analyze.py
