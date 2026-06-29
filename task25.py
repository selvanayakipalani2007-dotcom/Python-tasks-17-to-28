inventory = {}

while True:
    print("\n1.Add Item 2.View Items 3.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        item = input("Item Name: ")
        qty = int(input("Quantity: "))
        inventory[item] = qty

    elif ch == 2:
        print(inventory)

    elif ch == 3:
        break