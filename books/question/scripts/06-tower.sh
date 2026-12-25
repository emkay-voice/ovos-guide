# 06-tower.sh – 6 · Everybody, what do you know?
# Change the skill with nano, and run  emkay skills load ~/<skill>  again.
. ~/scripts/lib.sh
cd ~
#files examples/tower
#files examples/boaster
title "6 · Everybody, what do you know?"
emkay skills load ~/tower
pause 5
emkay skills load ~/boaster
pause 5
ask "how tall is the eiffel tower"
