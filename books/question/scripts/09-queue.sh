# 09-queue.sh – 9 · Building your own queue
# The same twelve sentences, with one stage taken out:  bash ~/scripts/09-queue.sh m2v
# With nothing after the name, nothing is taken out. The queue is back to normal the next time Emkay starts.
. ~/scripts/lib.sh
out="$1"
title "9 · Building your own queue"
if [ -n "$out" ]; then
  python -c "from ovos_bus_client.session import SessionManager as S; s = S.default_session; s.pipeline = [p for p in s.pipeline if '$out' not in p]; print(len(s.pipeline), 'stages left')"
fi
ask "what time is it"
ask "have you got the time"
ask "do you know if it is late"
ask "will i need an umbrella"
ask "turn the volume up a little bit"
ask "stop the timer"
ask "could you please stop that noise"
ask "why is the sky blue"
ask "what's the temperature of the sun"
ask "calculate the square root of nine"
ask "what did you have for breakfast"
ask "who was ada lovelace"
