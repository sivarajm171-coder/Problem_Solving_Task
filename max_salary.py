emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]

maximum = salary[0]
position = 0

for i in range(len(salary)):
    if salary[i] > maximum:
        maximum = salary[i]
        position = i

print(emp_names[position])