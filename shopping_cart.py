
n = int(input("Enter number of items: "))

total = 0

for i in range(n):

    data = input().split()

    item = data[0]
    quantity = int(data[1])

    if item == "M":
        price = 500
        name = "Mugs"

    elif item == "J":
        price = 3000
        name = "Jeans"

    elif item == "T":
        price = 1500
        name = "Tshirt"

    elif item == "P":
        price = 10
        name = "Pen"

    amount = price * quantity

    total = total + amount

    print(quantity, name, "is", amount)

print("Total =", total, "INR")
