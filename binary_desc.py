arr = [70, 60, 50, 40, 30, 20, 10]

key = int(input("Enter number to search: "))

low = 0
high = len(arr) - 1
count = 0

while low <= high:
    mid = (low + high) // 2
    count = count + 1

    if arr[mid] == key:
        print("Element found")
        break
    elif key > arr[mid]:
        high = mid - 1
    else:
        low = mid + 1

if low > high:
    print("Element not found")

print("Number of comparisons =", count)