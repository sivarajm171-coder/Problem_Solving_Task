
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

while b != 0:
    r = a % b
    a = b
    b = r

while c != 0:
    r = a % c
    a = c
    c = r

print("GCD =", a)
