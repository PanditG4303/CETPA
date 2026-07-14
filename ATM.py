username = "admin"
password = "1234"
balance = 1000

u = input("Enter Username: ")
p = input("Enter Password: ")

if u == username and p == password:

    while True:
        print("\nBalance  Deposit  Withdraw  Exit")
        ch = input("Enter Option: ")

        if ch == "Balance":
            print("Balance =", balance)

        elif ch == "Deposit":
            a = int(input("Enter Amount: "))
            balance = balance + a
            print("Balance =", balance)

        elif ch == "Withdraw":
            a = int(input("Enter Amount: "))
            if a <= balance:
                balance = balance - a
                print("Balance =", balance)
            else:
                print("Insufficient Balance")

        elif ch == "Exit":
            break

        else:
            print("Invalid Option")

else:
    print("Invalid Username or Password")
