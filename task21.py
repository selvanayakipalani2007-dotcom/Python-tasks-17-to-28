students = {}

while True:
    print("\n1.Add 2.View 3.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        roll = input("Roll No: ")
        name = input("Name: ")
        students[roll] = name

    elif choice == 2:
        print(students)

    elif choice == 3:
        break