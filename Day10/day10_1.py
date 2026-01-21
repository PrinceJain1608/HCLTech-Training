# FILE HANDLING

# READING THE FILE
f = open("file.txt")
data = f.read()
print(data)
f.close()

# Writing in the File
st = "Hello HCL Candidates, The file is being modified!"
f = open("file.txt", "w")
f.write(st)
f.close()

print()


# Reading a single line
f = open("file.txt")
line1 = f.readline()
print(line1, type(line1))

line2 = f.readline()
print(line2, type(line2))

line3 = f.readline()
print(line3, type(line3))

f.close()

# Using file Function
f = open("file.txt")
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()
f.close()

# Append Method
st = "\nThis content is being appended..."
f = open("file.txt", "a")
f.write(st)
f.close()


# using "with" let's us to not explicitly close the file everytime
f = open("file.txt", "r")
with open("file.txt"):
    print(f.read())

with open("file.txt") as f:
    print(f.read())
f.close()


f1 = open("file1.txt", "r")
f2 = open("file2.txt", "r")

print("The content is same in both files!" if (f1.read() == f2.read()) else "No")

f1.close()
f2.close()

poem = open("poem.txt", "r").read()
print("Twinkle" in poem)


import random

def game():
    print("The Game Starts!")
    score = random.randint(1, 62)
    with open("hi_score.txt") as f:
        hiscore = f.read()
        if (hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    with open("hi_score.txt", "w") as f:
        f.write(str(max(hiscore, score)))
    f.close()
game()


def generate_table(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} X {i} = {n * i}\n"
    with open(f"table/table_{n}.txt", "w") as f:
        f.write(table)

for i in range(2, 21):
    generate_table(i)

with open("file1.txt", "r") as f:
    content = f.read()
contentNew = content.replace("Money", "####")
with open("file1.txt", "w") as f:
    f.write(contentNew)
f.close()


words = ["bad", "low"]
with open("file1.txt", "r") as f:
    content = f.read()
for word in words:
    content = content.replace(word,"#"*len(word))
with open("file1.txt", "w") as f:
    f.write(content)
f.close()


with open("log.txt", "r") as f:
    lines = f.readlines()
lineno = 1
for line in lines:
    if("python" in line):
        print(f"The word 'python' is present at the line no {lineno}")
        break
    lineno += 1
else:
    print("Python word is not present!")
f.close()


# Make a program to make a copy of a file
# (pending)

# output of operations done in one file stored in another file
# (pending)


f = open("log.txt")
print(f.read())

f = open("file.txt", "rt")
print(f.read())

with open("file.txt") as f:
    print(f.read())

f = open("file.txt")
print(f.readline())
f.close()


# Return the first 5 chars of the file
f = open("file.txt")
print(f.read(5))


import csv

with open("training_data.csv", mode = 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

print()

# Using pandas
import pandas as pd
df = pd.read_csv('training_data.csv')
print(df.head())


print("Hello" "World")
