# usage: bash seq.sh LOG "out stageY diffY" ...
cd /d/bot_dragon_ball_dokan/tools || exit 1
log="$1"; shift
for spec in "$@"; do
  # intentional word-splitting of "out stageY diffY"
  set -- $spec
  r=$(timeout 950 py -3.13 claude19/run1.py "$1" 240 "$2" 4 240 "$3" 4)
  echo "$(date +%H:%M:%S) $1 $r" >> "claude19/$log"
  case "$r" in BACK_ON_MENU*cleared*) ;; *) echo STOP >> "claude19/$log"; exit 1;; esac
  sleep 2
done
echo DONE >> "claude19/$log"
