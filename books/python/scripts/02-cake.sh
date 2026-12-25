# 02-cake.sh – writes the cake skill to ~/cake and starts it. Run it again if you want a fresh one.
# Change it with  nano ~/cake/ovos_skill_cake/__init__.py  and start it again with  emkay skills load ~/cake
. ~/scripts/lib.sh
fresh
#files examples/cake
title "2 · The smallest thing that talks"
emkay skills load ~/cake
pause 4
ask "is there any cake left" cake
