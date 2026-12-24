# treasure.sh - somebody hid a biscuit. It makes a small house of folders in ~/house
cd ~
mkdir -p house/kitchen house/garden/shed house/attic
echo "Somebody has hidden the last biscuit. Start in the kitchen." > house/start.txt
echo "No biscuit here. Only crumbs, and they lead out to the garden." > house/kitchen/note.txt
echo "The dog is asleep on the grass. He looks guilty." > house/garden/dog.txt
echo "A spider lives here. She says: it is in the attic, in one of the boxes." > house/garden/shed/spider.txt
for n in 1 2 3 4 5 6 7 8 9 10 11 12; do echo "Old socks." > house/attic/box$n.txt; done
echo "Old socks. And one biscuit. You found it!" > house/attic/box9.txt
echo "The house is ready. Type:  cd ~/house"
