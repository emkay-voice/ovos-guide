# 01-journey.sh – chapter 1: a sentence all the way round
. ~/scripts/lib.sh
title "1 · The journey of a sentence"
step "Be the listener: put the sentence on the bus yourself"
bus emit ovos.utterance.handle '{"utterances": ["how many jokes do you know"], "lang": "en-US"}'
pause 6
step "Skip everything: just say something"
bus emit ovos.utterance.speak '{"utterance": "I am not a skill", "lang": "en-US"}'
pause 4
step "And properly, with the x-ray on"
ask "how many jokes do you know" knockknock
step "Nobody understands this one"
ask "blorp zorp quux" fallback-unknown
result
