# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 Algorithm
1. Open the file `story.txt` in **read mode**.
2. Initialize a counter `count` to zero.
3. Iterate through each line of the file:
   - Check if the first character of the line is **not** `'T'`.
   - If the line does not start with `'T'`, increment the `count` by 1.
4. After processing all lines, print the `count` value, which represents the number of lines that do not start with `'T'`.

## 🧾 Program
```python
import os

file_path = os.path.join(os.path.dirname(__file__), "story.txt")
count = 0

with open(file_path, "r") as file:
    for line in file:
        if line and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
```

Sample `story.txt`:
```text
The sun rises in the east.
A bird is flying in the sky.
There is a small house on the hill.
Python is easy to learn.
Every day brings a new opportunity.
```

## Output
![Count Lines Not Starting with T Output](outputs/count_lines_not_t_output.png)

## Result
Thus, the Python program to count the number of lines in `story.txt` not starting with `'T'` was successfully executed and verified.
