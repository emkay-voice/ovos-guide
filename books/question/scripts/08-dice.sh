# 08-dice.sh – 8 · Two skills, one sentence
# Change the skill with nano, and run  emkay skills load ~/<skill>  again.
. ~/scripts/lib.sh
cd ~
#files examples/dice
title "8 · Two skills, one sentence"
emkay skills load ~/dice
pause 5
ask "roll a die"
