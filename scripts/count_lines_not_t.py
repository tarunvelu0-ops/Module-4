import os

file_path = os.path.join(os.path.dirname(__file__), "story.txt")
count = 0

with open(file_path, "r") as file:
    for line in file:
        if line and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
