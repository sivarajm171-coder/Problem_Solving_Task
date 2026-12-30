arr = [10, 20, 30, 40, 30, 40, 20, 40]

maximum = arr[0]

for i in range(len(arr)):
    if arr[i] > maximum:
        maximum = arr[i]

count = 0

for i in range(len(arr)):
    if arr[i] == maximum:
        count = count + 1

print("Maximum number:", maximum)
print("Occurrences:", count)