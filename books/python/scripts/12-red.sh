# 12-red.sh – the one that falls over. It writes the skill to ~/cake and starts it.
. ~/scripts/lib.sh
fresh
#files examples/cake
#files examples/red as cake
title "12 · The red text is trying to help"
emkay skills load ~/cake
pause 4
ask "is there any cake left" cake
