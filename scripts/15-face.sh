# 15-face.sh – chapter 15: three looks. Watch Emkay beside the terminal.
. ~/scripts/lib.sh
title "15 · The face"
for look in happy skeptical laughing; do
  step "$look"
  bus emit ovos.face.expression "{\"name\": \"$look\", \"seconds\": 3}"
  pause 4
done
