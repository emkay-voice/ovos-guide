# 04-notes.sh – two rooms, with a note on each door. It writes the skill to ~/cake and starts it.
. ~/scripts/lib.sh
fresh
#files examples/cake
#files examples/notes as cake
title "4 · What the @ is for"
emkay skills load ~/cake
pause 4
ask "is there any cake left" cake
ask "eat a cake" cake
