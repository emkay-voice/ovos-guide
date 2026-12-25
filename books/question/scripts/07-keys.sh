# 07-keys.sh – 7 · When nobody understood
# Change the skill with nano, and run  emkay skills load ~/<skill>  again.
. ~/scripts/lib.sh
cd ~
#files examples/keys
#files examples/knowall
title "7 · When nobody understood"
emkay skills load ~/keys
pause 5
ask "where did i put my keys" keys
step "And now the know-all moves in"
emkay skills load ~/knowall
pause 5
ask "what time is it" date-time
ask "where did i put my keys" knowall
ask "who was ada lovelace" knowall
