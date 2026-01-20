accounts = []
logged = []

def register():
    print("---- CREATE ACCOUNT ----")
    username = input("Username: ")
    while any(account["username"] == username for account in accounts):
        print('This username is already in use.')
        username = input("\nUsername: ")
    password = input("Password: ")
    accounts.append({"username":username, "password":password, "balance": 0})
    print("Account created successfully.")

def login():
    if logged:
        print("You are already logged in.")
        return 
    print("---- LOGIN ----")
    username = input("Username: ")
    if not any(user["username"] == username for user in accounts):
        print('This username is not registered.')
        return
    else:
        password = input("Password: ")
        password_correct = None
        for account in accounts:
            if account["username"] == username:
                password_correct = account["password"]
                break
        if password_correct == password:
            logged.append(account)
            print("Logged in successfully!!!")
        else:
            print("Incorrect password")
                
def check_login():
    if not logged:
        print("Please log in first.")
        return False
    return True
    
def check_balance():
    if not check_login(): return
    if logged:
        print(f"Your account balance is: ${logged[0]['balance']}")

def deposit():
    if not check_login(): return
    while True:
        amount = input("How much do you want to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount >= 0:
                break
        print("This is not a valid amount.\n")
    logged[0]["balance"] += amount

def withdraw():
    if not check_login(): return
    while True:
        amount = input("What amount do you wish to withdraw? $")
        if amount.isdigit():
            amount = int(amount)
            if amount >= 0:
                break
        print("This is not a valid amount.\n")
    if amount > logged[0]["balance"]:
        print("Insufficient funds.")
        return
    logged[0]["balance"] -= amount

while True:
    if logged: print('\n',logged[0]["username"].center(20, "-"))
    else:
        print("\n---------------------")
    option = input("1 - Create account" \
    "\n2 - Login" \
    "\n3 - Check balance" \
    "\n4 - Deposit" \
    "\n5 - Withdraw" \
    "\n6 - Logout" \
    "\n7 - Exit" \
    "\n    chose one: ")
    print("---------------------")
    if option == "1":
        register()
    elif option == "2":
        login()
    elif option == "3":
        check_balance()
    elif option == "4":
        deposit()
    elif option == "5":
        withdraw()
    elif option == "6":
        logged = []
        print("Logout successful.")
    elif option == "7" or option == "":
        break
    else:
        print("Invalid option")