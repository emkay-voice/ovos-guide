# 13-tin.sh – writes the whole cake skill, with a tin that remembers, to ~/tin and starts it.
# Change it with  nano ~/tin/ovos_skill_cake/__init__.py  and start it again with  emkay skills load ~/tin
. ~/scripts/lib.sh
cd ~
#files examples/tin
title "13 · Over the bridge"
emkay skills load ~/tin
pause 4
ask "is there any cake left" cake
ask "give me some cake" cake
ask "i have baked a lemon cake" cake
ask "what is in the cake tin" cake
result
