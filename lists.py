# Given an array of strings, find the string that 
# comes first alphabetically without using any library functions.

a = ["banana", "apple", "mango", "orange"]

small = a[0]

for word in a:
    if word < small:
        small = word

print("First string:", small)
