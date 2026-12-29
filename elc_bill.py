usages = [350, 150, 100]
total = 0

for units in usages:

    if units <= 100:
        bill = units * 8

    elif units <= 300:
        bill = (100 * 8) + ((units - 100) * 12)

    else:
        bill = (100 * 8) + (200 * 12) + ((units - 300) * 15)

    print("Bill =", bill)
    total = total + bill

print("Total Bill =", total)