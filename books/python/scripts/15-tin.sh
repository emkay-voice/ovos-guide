# 15-tin.sh – writes the whole cake skill, with a tin that remembers, to ~/cake and starts it.
# Change it with  nano ~/cake/ovos_skill_cake/__init__.py  and start it again with  emkay skills load ~/cake
. ~/scripts/lib.sh
fresh
#files examples/tin as cake
title "15 · Over the bridge"
emkay skills load ~/cake
pause 4
ask "is there any cake left" cake
ask "give me some cake" cake
ask "i have baked a lemon cake" cake
ask "what is in the cake tin" cake
result
