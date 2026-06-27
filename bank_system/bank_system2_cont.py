from bank_system2 import User
# from worksheet import password, username

print("Welcome to Mirid Bank.")

user = User(username = "coded", password = "coded@123", account_number = "1234567890", 
            account_name = "Joan Doe")

username = input("Enter your username: ")
password = input("Enter your password: ")

if user.login(username, password):
    print("Login successful")
    
    while user.is_active:
        try:
            pin = int(input("Enter 4 digit pin: "))
            user.create_Pin(pin)
            break
        except Exception as e:
            print(f'Error: {e}\nTry Again')
        
        
    while True:
        option = input(
            """
            Choose operation to perform:
            a. Withdraw
            b. Deposit
            c. Transfer
            d. Check balance
            e. Change pin
            f. Transaction history
            g. Buy airtime / data
            h. Account details
            i. Close account
            q. exit?
            """
        ).lower()
        if option == "a":
            try: 
                amount = float(input("Enter amount to withdraw:"))
                pin = int(input("Enter transaction pin: "))
                withdrawal = user.withdraw(amount, pin)
                if withdrawal:
                    print(f"Withdrwal of ${amount} succesful.")
                else:
                    print(f"Withdrawal of ${amount} unsuccesful!! \nInsufficient funds.")
            except Exception as e:
                print(e)
                
        elif option == "b":
            try:
                amount = float(input("Enter amount to deposit:"))
                pin = int(input("Enter transaction pin: "))
                deposit = user.deposit(amount, pin)
                if deposit:
                    print(f"Deposit of ${amount} succesful.")
                    # print()
                else:
                    print(f"Deposit of ${amount} unsuccesful!!\nAmount must be between 1 and 500,000")
            except Exception as e:
                print(e)
                
        elif option == "c":

            try:
                amount = float(input("Enter amount: "))
                pin = int(input("Enter transaction pin: "))
                transfer = user.transfer(amount, pin)
                if transfer:
                    print(f"Transfer of {amount} successful")
                else:
                    print("trnsfer unsuccessful")
            except Exception as e:
                print(e)
                
        elif option == "d":
            
            try:
                pin = int(input("Enter transaction pin: "))
                balance = user.check_Balance(pin)
                print(balance)
            except Exception as e:
                print(e)

        elif option == "e":
            try:
                old_pin = int(input("Enter old password: "))
                new_pin = int(input("Enter new password: "))
                user.change_Pin(new_pin=new_pin, old_pin=old_pin)
                print("Pin successfuly changed")
            except Exception as e:
                print(e)
                
        elif option == "f":
            try:
                pin = int(input("Enter your 4 digit pin: "))
                history = user.transaction_history(pin)
                
                for items in history:
                    for keys, value in items.items():
                        print(f"{keys} =====> {value}")
                    print("=======>")
            except Exception as e:
                print(e)
        elif option == "h":
            try:
                pin = int(input("Enter pin: "))
                details = user.user_Details(pin)
                print(details)
            except Exception as e:
                print(e)
        elif option == "i":
            try:
                pin = int(input("Enter pin: "))
                user.close_Account(pin)
                print("account closed")
            except Exception as e:
                print(e)
        elif option == "q":
            o = input("Do you want to exit the app")
else:
    print("Username or password is incorrect.")