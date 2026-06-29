employees = {}

while True:
    print("\n1.Add Employee 2.View Employee 3.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        empid = input("Employee ID: ")
        name = input("Name: ")
        employees[empid] = name

    elif ch == 2:
        print(employees)

    elif ch == 3:
        break