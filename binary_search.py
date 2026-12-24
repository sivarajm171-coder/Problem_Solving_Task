# Implement Binary search and print the number of comparisons done to find the element.
# Assume you start the comparison from the middle element. (10 Marks)

a = [10, 20, 30, 40, 50]

key = int(input("Enter element to search: "))

low = 0
high = len(a) - 1
count = 0

while low <= high:
    mid = (low + high) // 2
    count = count + 1

    if a[mid] == key:
        print("Element found")
        break

    elif key < a[mid]:
        high = mid - 1

    else:
        low = mid + 1

else:
    print("Element not found")

print("Number of comparisons:", count)