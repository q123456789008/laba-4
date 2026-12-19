import os

files = []
for name in os.listdir():
    if os.path.isfile(name):
        files.append(name)

print(files)
