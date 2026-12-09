# Question 9(b) - 2024 mca hitk sem-1
# Question Statement

# Develop a Python script that reads a file and removes all blank lines from it. The modified content should be written back to the same file.
filename = "sample.txt"

with open(filename, "r") as file:
    lines = file.readlines()

non_blank_lines = []
for i in lines:
    if i.strip(): #removes all blank lines from it
        non_blank_lines.append(i)

with open(filename, "w") as file:
    file.writelines(non_blank_lines)