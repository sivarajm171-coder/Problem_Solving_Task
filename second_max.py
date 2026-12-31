arr = [10, 25, 8, 40, 15]

maximum = arr[0]
second = arr[1]

if second > maximum:
    maximum, second = second, maximum

for i in range(2, len(arr)):
    if arr[i] > maximum:
        second = maximum
        maximum = arr[i]
    elif arr[i] > second:
        second = arr[i]

print("Second maximum =", second)