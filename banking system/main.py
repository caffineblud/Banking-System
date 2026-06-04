from bank import Bank


bank = Bank()

while True:

    print("\n====== BANKING SYSTEM ======")
    print("1. Create Account")
    print("2. Login")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        bank.create_account()

    elif choice == "2":

        bank.login()

    elif choice == "0":

        print("Thank you for using our bank")
        break

    else:
        print("Invalid choice")