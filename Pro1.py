
print("================================")
print("       BANKING SERVICES ")
print("================================")

name = input("Enter your full name: ")
pin = input("Create your 4-digit PIN: ")

balance = 50000

print("Account created successfully!")

attempts = 3

while attempts > 0:
    entered_pin = input("Enter your PIN to login: ")

    if entered_pin == pin:
        print("Welcome", name)

        while True:
            print("""========= BANK MENU ==========")
               1. Check Balance
               2. Deposit Money
               3. Withdraw Money
               4. Change PIN
               5. Exit""")

            opt = input("Choose an option: ")

            if opt == "1":
                print("Your balance is", balance,"Tsh")

            elif opt == "2":
                amount = float(input("Enter deposit amount: "))

                if amount > 0:
                    balance += amount
                    print("Money deposited successfully!")
                    print("New balance: Tsh",balance)
                else:
                    print("Invalid amount!")

            elif opt == "3":
                amount = float(input("Enter withdrawal amount: "))

                if amount > 0 and amount <= balance:
                    balance -= amount
                    print("Withdrawal successful!")
                    print("Remaining balance: Tsh", balance)
                else:
                    print("Insufficient balance!")

            elif opt == "4":
                prev_pin = input("Enter your previous PIN: ")

                if prev_pin == pin:
                    pin = input("Enter your new PIN: ")
                    print("PIN changed successfully!")
                else:
                    print("Incorrect previous PIN!")

            elif opt == "5":
                print("Thank you for banking with us!")
                break

            else:
                print("Invalid choice!")

        break

    else:
        attempts -= 1
        print("Incorrect PIN!")
        print("Attempts remaining:", attempts)

if attempts == 0:
    print("Your account has been locked!")