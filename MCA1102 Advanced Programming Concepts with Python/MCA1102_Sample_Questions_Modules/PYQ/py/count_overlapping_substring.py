# (c)   The str.count() method counts the number of non-overlapping occurrences of a 
# specified substring in a string. E.g., if myStr = ‘Banana’, myStr.count(‘an’) returns 
# 2, but myStr.count(‘ana’) returns 1. Write a Python script that includes the 
# overlapping cases also.  

def count_overlapping_substring(string, substring):
    count = 0
    start = 0

    while True:
        position = string.find(substring, start)

# .find() returns -1 when sub is no longer found from start onward. if pos == -1: break
        if start == -1:
            break

        count = count + 1

        start = position + 1  # Move to the next character to allow overlapping

    return count

print(count_overlapping_substring("Banana", "ana"))