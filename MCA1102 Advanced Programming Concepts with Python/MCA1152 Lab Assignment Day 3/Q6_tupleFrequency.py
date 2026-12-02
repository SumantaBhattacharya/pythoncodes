# 6. Find the most frequent element in a tuple. If multiple elements have the same highest 
# frequency, a list of these elements should be generated. 

t1 = ("SUMANTA BHATTACHARYA", 2682005, 12626010055 , "Master of Computer Applications", 2682005)

frequency = {}

for i in t1:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print(frequency)

# we have found all the frequencies
max_freq = max(frequency.values())

print(max_freq)

# If multiple elements have the same highest 
# frequency, a list of these elements should be generated. 
result = []

# now find out the maximun frequency
for i in frequency:
    if frequency[i] == max_freq:
        result.append(i)

print(result)