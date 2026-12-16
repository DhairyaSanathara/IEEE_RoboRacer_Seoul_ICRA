#!/bin/bash
# watchdog: run.sh exe part part ...   builds each part in its own process; restarts SolidWorks if one stalls
cd "$(dirname "$0")"; n=0; PD=${RR_PARTS:-../parts}
# only ever stops the SolidWorks that this script started (its process id is in sw.pid)
startsw(){ powershell -NoProfile -Command "(Start-Process 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\SLDWORKS.exe' -PassThru).Id" | tr -d '\r\n ' > sw.pid; sleep 8; powershell -NoProfile -ExecutionPolicy Bypass -File ready.ps1; }
killsw(){ [ -s sw.pid ] && taskkill //F //PID $(cat sw.pid) >/dev/null 2>&1; rm -f sw.pid; sleep 4; }
if [ "$1" = "--boot" ]; then killsw; startsw; exit; fi
{ [ -s sw.pid ] && tasklist //FI "PID eq $(cat sw.pid)" | grep -q SLDWORKS; } || startsw; exe=$1; shift
for p in "$@"; do [ -f $PD/$p.SLDPRT ] && continue
 for try in 1 2; do
  if [ $try = 2 ]; then export RR_NOFULL=1; else unset RR_NOFULL; fi
  timeout ${LIM:-240} ./$exe $p; r=$?
  [ $r = 124 ] || break; echo "$(date +%T) STALL $p try $try: SolidWorks restarted" | tee -a ../build_log.txt; taskkill //F //IM $exe >/dev/null 2>&1; killsw; startsw
 done; n=$((n+1)); if [ $((n%18)) = 0 ]; then killsw; startsw; fi
done; echo BATCH DONE
