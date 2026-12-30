num = int(input("Enter a number: "))

count = 0

if num <= 1:
    print("Not Prime")
else:
    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")