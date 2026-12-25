# 02-bus.sh – 2 · Stop comes first
# Change the skill with nano, and run  emkay skills load ~/<skill>  again.
. ~/scripts/lib.sh
cd ~
#files examples/bus
title "2 · Stop comes first"
emkay skills load ~/bus
pause 5
ask "when does the bus leave" bus
ask "when does the bus stop"
