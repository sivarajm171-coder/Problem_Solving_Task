arr = [4, 1, 4, 8, 2, 4, 10, 1]

a = 3
b = 7
total = 0

for i in arr:
    if i > a and i < b:
        total = total + i

print(total)