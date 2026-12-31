marks = [25, 65, 80, 35, 90, 40]

result = []

for i in range(len(marks)):
    if marks[i] >= 40:
        result.append(marks[i])

print(result)