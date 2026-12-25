# lib.sh – the helpers every script uses. Loaded with:  . ~/scripts/lib.sh
ok=0
bad=0
title() { echo; echo "━━ $1 ━━"; }
step() { echo; echo "▶ $1"; }
pause() { sleep $1; }
# ask "sentence" skill – says it, shows who took it and what was answered
ask() {
  echo "  you:   $1"
  xray "$1" > ~/scripts/.last
  who="$(xray --json | jq -r .taker)"
  said="$(xray --json | jq -r '.steps[] | select(.kind == "speak") | .line')"
  echo "  Emkay: $said"
  echo "         ($who)"
  if [ -z "$2" ]; then return 0; fi
  case "$who" in
    *$2*) ok=$((ok + 1)) ;;
    *) echo "  ✗ expected $2"; bad=$((bad + 1)) ;;
  esac
}
result() { echo; if [ $bad -eq 0 ]; then echo "✓ all as the book says ($ok)"; else echo "✗ $bad not as the book says – send it with:  emkay debug --xray | issue \"Who Gets the Question\""; fi; }
