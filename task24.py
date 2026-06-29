balance = 1000

while True:
    print("\n1.Deposit 2.Withdraw 3.Check Balance 4.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        amount = float(input("Deposit Amount: "))
        balance += amount

    elif ch == 2:
        amount = float(input("Withdraw Amount: "))
        if amount <= balance:
            balance -= amount
        else:
            print("Insufficient Balance")

    elif ch == 3:
        print("Balance =", balance)

    elif ch == 4:
        break