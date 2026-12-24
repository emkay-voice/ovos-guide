# 03-understanding.sh – chapter 3: who took it, and why
. ~/scripts/lib.sh
title "3 · Who wants this one?"
step "One of the skill's own examples, and one it has never seen"
ask "what time is it" date-time
ask "could you tell me what time it is please" date-time
step "Why didn't the clock take this one?"
xray why "how many jokes do you know" ovos-skill-date-time.openvoiceos
result
