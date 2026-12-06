# 16. Write a function that takes a dictionary and returns a new dictionary with keys and values 
# swapped. If there are duplicate values in the original dictionary, the corresponding keys of 
# the original dictionary should be grouped in a list in the newly created dictionary. 

# Dictionary keys must be unique.
# Dictionary values do not have to be unique
def swap_dictionary(d):
    # If there are duplicate values in the original dictionary, the corresponding keys of the original dictionary should be grouped in a list in the newly created dictionary. 
    inverted_dict = {}
    for key, value in d.items():
        if value in inverted_dict:
            # If the value already exists as a key in the inverted dictionary, append the key to the list
            inverted_dict[value].append(key)
        else:
            # If the value does not exist as a key, this line that performs the swap.
            inverted_dict[value] = [key]
    return inverted_dict

# Example usage:
# Intro = {
# name : {sumanta, sudip}
# }
# name.append(anita) 
# name : {sumanta, sudip, anita}
# Intro[marks] = {52.6, 68.8, 75.9}

intro = {'Sumanta': 52.6, 'Sudip': 68.8, 'Anita': 75.9, 'Suman': 52.6}

print(swap_dictionary(intro))

# if 52.6 in new_dict, false
# this line that performs the swap.
# new_dict[52.6] = ['Sumanta']
# {
#     52.6: ['Sumanta']
# }
# if 68.8 in new_dict, false
# new_dict[68.8] = ['Sudip']
# {
#     52.6: ['Sumanta']
#     68.8: ['Sudip']
# }
# if 52.6 in new_dict, true
# new_dict[52.6].append('Suman')
# {
#     52.6: ['Sumanta', 'Suman'],
#     68.8: ['Sudip'],
#     75.9: ['Anita']
# }

# 2025 4.c HITK sem-1 (c)   Write a Python function ‘invertDict’ that takes a dictionary and returns a new 
# dictionary with keys and values swapped. If there are duplicate values in the 
# original dictionary, the function should group them in a list.           [(CO2)(Apply/IOCQ)] 
# 4 + 4 + 4 = 12