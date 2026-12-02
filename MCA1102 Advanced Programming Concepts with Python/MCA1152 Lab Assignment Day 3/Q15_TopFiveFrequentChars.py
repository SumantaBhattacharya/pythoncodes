# 15. Write a function that takes a string as a parameter and returns a list of the five most frequent 
# characters in the string. 

s1 = "If you judge a fish by its ability to climb a tree, it will live its whole life believing that it is stupid" 

def get_frequency(item):
    return item[1]

def get_mostFrequentCharacters(s):
    # Dictionaries in Python are MUTABLE.
    frequency = {}
    for i in s:
        if i != " ": # dont count spaces
            if i in frequency:
                frequency[i] = frequency[i] + 1
            else:
                frequency[i] = 1

    # we got the frequencies of all characters 

    # To get the "most frequent" items sort them from highest to lowest (descending). 
    # sorted = sorted(frequency.items(), key=lambda item: (-item[1], item[0]))
    sorted_chars = sorted(frequency.items(), key= get_frequency, reverse=True)
    # sorted_chars is a list of tuples(multiple tuples inside a list) produces key-value pairs

    # sorted them in reverse order

    # list to store those five most frequent characters in the string. 
    l1 = []

    # to get the five most frequent characters in the string. 

    # [
    #   0  1
    # (' ',6),
    # ('i',7),
    # ...
    # ]

    # now just put the 5 in list
    # sorted_chars[:5] creates a slice containing the first 5 elements.
    for item in sorted_chars[:5]:
        l1.append(item[0])

    return l1

print(get_mostFrequentCharacters(s1))