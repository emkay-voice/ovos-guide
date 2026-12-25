# 03-suitcase.sh – 3 · In the middle of something
# Change the skill with nano, and run  emkay skills load ~/<skill>  again.
. ~/scripts/lib.sh
cd ~
#files examples/suitcase
title "3 · In the middle of something"
emkay skills load ~/suitcase
pause 5
ask "help me pack" suitcase
ask "my swimming trunks" suitcase
ask "what time is it" suitcase
ask "that is all" suitcase
