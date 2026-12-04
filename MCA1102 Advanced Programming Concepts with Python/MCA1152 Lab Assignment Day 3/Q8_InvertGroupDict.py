# 8. Given a dictionary, which contains group names with the list of users (Users can belong to 
# multiple groups), create a dictionary with the users as keys and a list of their groups as 
# values. 
# Sample 
# Input: {"local": ["admin", "Ananya"],"public": ["admin", "Zahir"], "administrator”: ["admin"] } 
# Output: {'admin': ['local', 'public', 'administrator'], 'Ananya': ['local'], 'Zahir':['public']} 

groups = {
    "local": ["admin", "Ananya"], 
    "public": ["admin", "Zahir"], 
    "administrator": ["admin"]
}

# create a dictionary with the users as keys and a list of their groups as values. 
users = {}

for group in groups:
    for user in groups[group]:
        if user in users: #to append in the same list
            users[user].append(group)
        else: # not present
            users[user] = [group]

print(users)