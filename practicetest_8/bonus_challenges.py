'''
with open("input.txt", "r") as f:
    content = f.read()
    print(content)
with open("output.txt", "w") as f:
    f.write(content.upper())

import os
for file in os.listdir():
    if file.endswith(".tmp"):
        os.remove(file)'''

import os
folder = "./"
total_size = 0

for file in os.listdir(folder):
    path = os.path.join(folder, file)
    if os.path.isfile(path):
        total_size += os.path.getsize(path)
print("Total size: ", total_size, "bytes")