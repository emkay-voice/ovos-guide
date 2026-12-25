# 06-three-notes.sh – 6 · Where does it keep things? Run it, start Emkay again, and run it once more.
for place in ~ ~/.config /tmp; do
  if [ -f $place/note.txt ]; then echo "$place: still here"; else echo "$place: no note. Now there is one."; echo hello > $place/note.txt; fi
done
