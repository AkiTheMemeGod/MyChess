import os

pieces = []
for i in os.listdir("images"):
    pieces.append(i[:2])

print(pieces)