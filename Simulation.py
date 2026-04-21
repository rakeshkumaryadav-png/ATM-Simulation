balance = 0
transactions = []
PIN = "1234"

#  PIN VERIFY 
def login():
    for i in range(3):
        user_pin = input("Enter your PIN: ")
        if user_pin == PIN:
            print("Login successful")
            return True
        else:
            print("Wrong PIN")
    print("Too many attempts. Card blocked!")
    return False

#  DEPOSIT 
def deposit():
    global balance
    amount = int(input("Enter amount to deposit: "))
    
    if amount <= 0:
        print("Invalid amount")
    else:
        balance += amount
        transactions.append(f"Deposited ₹{amount}")
        print("Amount deposited successfully")

#  WITHDRAW 
def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    
    if amount > balance:
        print("Insufficient balance")
    elif amount <= 0:
        print("Invalid amount")
    else:
        balance -= amount
        transactions.append(f"Withdrawn ₹{amount}")
        print("Please collect your cash")

#  CHECK BALANCE
def check_balance():
    print(f"Current Balance: ₹{balance}")

#  STATEMENT 
def statement():
    if len(transactions) == 0:
        print("No transactions yet")
    else:
        print("\nTransaction History:")
        for t in transactions:
            print(t)

# -------- MAIN MENU --------
def atm():
    if not login():
        return
    
    while True:
        print("\n====== 🏦 ATM MENU ======")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Statement")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            check_balance()

        elif choice == 4:
            statement()

        elif choice == 5:
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")

atm()