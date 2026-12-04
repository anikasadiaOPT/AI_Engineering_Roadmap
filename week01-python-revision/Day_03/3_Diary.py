# write 3 lines to test.txt, then read them back and print each with a line number.
import os
import os

print("Current working directory:", os.getcwd())
print("Files in this folder:", os.listdir())


with open("week01-python-revision/Day_03/test.txt","r") as f:
    lines = f.readlines()
for i, line in enumerate(lines, start = 1):
    print(f"{i}: {line.strip()}")
