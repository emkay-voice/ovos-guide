# 11-share.sh – the share block, as an ordinary skill. It writes the skill to ~/cake and starts it.
. ~/scripts/lib.sh
fresh
#files examples/cake
#files examples/share as cake
title "11 · A block of your own"
emkay skills load ~/cake
pause 4
ask "share the cakes" cake
