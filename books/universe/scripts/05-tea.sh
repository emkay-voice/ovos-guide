# 05-tea.sh – chapters 5 to 9: writes the tea skill to ~/tea and starts it.
# Look at it with  cat ~/tea/ovos_skill_tea/__init__.py , change it with nano,
# and run  emkay skills load ~/tea  again.
. ~/scripts/lib.sh
cd ~
#files examples/tea
title "5 · A skill of your own"
step "Start it"
emkay skills load ~/tea
pause 4
step "Chapter 5: one sentence in, one sentence out"
ask "is the tea ready" tea
step "Chapter 6: a word from the sentence"
ask "make some green tea" tea
step "Chapter 7: it remembers"
ask "is the tea ready" tea
ask "how many cups of tea have i had" tea
step "Chapter 9: when nobody understood"
ask "the teapot is purple and sings" tea
result
echo
echo "Chapter 8 you do yourself: say  make some tea  and answer the question."
