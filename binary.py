
arr = [10, 20, 30, 40, 50, 60, 70]

key = int(input("Enter number to search: "))

low = 0
high = 6
count = 0

while low <= high:

    mid = (low + high) // 2

    count = count + 1

    if arr[mid] == key:
        print("Element found at position", mid + 1)
        break

    elif key < arr[mid]:
        high = mid - 1

    else:
        low = mid + 1

if low > high:
    print("Element not found")

print("Comparisons =", count)
