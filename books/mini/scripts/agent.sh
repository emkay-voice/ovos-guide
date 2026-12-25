# agent.sh - puts the secret agent in ~/agent and wakes it up
cd ~
#files examples/agent
emkay skills load ~/agent
echo "The agent is awake. Knock with:  bus emit agent.knock"
