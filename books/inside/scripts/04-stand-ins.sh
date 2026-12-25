# 04-stand-ins.sh – 4 · The small stand-ins: ask them who they are
echo "How many processors, and how much memory?"
python -c "import psutil; print(psutil.cpu_count(), psutil.virtual_memory())"
echo
echo "Who tells how much two words are alike?"
python -c "import rapidfuzz; print(rapidfuzz.__version__)"
echo
echo "Whose threads are they?"
python -c "import threading; print(threading.Thread.start.__module__)"
