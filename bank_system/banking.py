import hashlib
import csv
import os 

accounts = {}  # our "database"
current_user = None  # <-- THIS is the wristband. Starts empty = no one logged in
            
def load_accounts():
    try:
        with open("bankDB.csv", "r", encoding="utf-8") as file:
            print("file found")
            reader = csv.DictReader(file)
            for row in reader:
                accounts[row["username"]] = {
                    "password": row["password"],
                    "balance": float(row["balance"]),
                    "transactions": row["transactions"].split("|") if row["transactions"] else []
                }
        return accounts # <-- moved outside loop
    except FileNotFoundError:
        print("DB not found \n creating new db")
        with open("bankDB.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["username", "password", "balance", "transactions"])
        return accounts
    
load_accounts()

def save_accounts():
    with open("bankDB.csv", "w", newline="", encoding="utf-8") as file: 
        writer = csv.writer(file)
        writer.writerow(["username", "password", "balance", "transactions"])
        for username, data in accounts.items():
            trans_str = "|".join(data["transactions"])
            writer.writerow([username, data["password"], data["balance"], trans_str])
            
# checking password strength

def is_strong_password(password):
    """Return True if password is strong"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    if not any(c.isupper() for c in password):
        return False, "Add at least 1 uppercase letter"
    if not any(c.islower() for c in password):
        return False, "Add at least 1 lowercase letter"
    if not any(c.isdigit() for c in password):
        return False, "Add at least 1 number"
    if not any(c in "!@#$%^&*" for c in password):
        return False, "Add at least 1 special char:!@#$%^&*"
    return True, "Strong password ✅"

# encripting password

def hash_password(password):
    """Hash password so we don't store plain text"""
    return hashlib.sha256(password.encode()).hexdigest()

# Creating account

def create_account(username, password):
    if username in accounts:
        return False, "Username already exists"

    strong, msg = is_strong_password(password)
    if not strong:
        return False, msg

    accounts[username] = {
        "password": hash_password(password),
        "balance": 0.0,
        "transactions": ["Account created"]
    }

    save_accounts() # <-- THIS saves to CSV
    return True, "Account Created Successfully"

# Login in function 
    
def login(username, password):
    if username not in accounts:
        return False, None,  "User name not found. \n Please create an account"
    if accounts[username]["password"] != hash_password(password):
        return False, None, "wrong password"
    return True, username, "Login successful"
 
# deposit function 1

def deposit(username, amount):
    if amount <= 0:
        return False, "Amount must be greater than 0"
    accounts[username]["balance"] += amount
    accounts[username]["transactions"].append(f"Deposited ₦{amount}")
    save_accounts()
    return True, f"Deposited ${amount}. New balance: ${accounts[username]['balance']}"

def withdraw(username, amount):
    if accounts[username]["balance"] < amount:
        return False, "Insufficient balance"
    
    accounts[username]["balance"] -= amount
    accounts[username]["transactions"].append(f"Withdrew ${amount}")
    save_accounts()
    return True, f"Withdrew ${amount}. New balance: ${accounts[username]['balance']}"

def view_balance(username):
    return True, f"Your balance: ${accounts[username]['balance']}"

def view_transactions(username):
    if len(accounts[username]["transactions"]) <= 0:
        return False, "No transactions history"
    else:
        history = ""
        for x in accounts[username]["transactions"]:
            history += x + "\n"
        return True, history

def transfer(sender, receiver, amount):
    # 1. Check both accounts exist
    if sender not in accounts:
        return False, "Sender account not found"
    if receiver not in accounts:
        return False, "Receiver username not found. Please create an account"

    # 2. Check balance
    if accounts[sender]["balance"] < amount:
        return False, "Insufficient balance"

    # 3. Move money
    accounts[sender]["balance"] -= amount
    accounts[receiver]["balance"] += amount

    # 4. Log transaction for both
    accounts[sender]["transactions"].append(f"Sent ₦{amount} to {receiver}")
    accounts[receiver]["transactions"].append(f"Received ₦{amount} from {sender}")

    # 5. Save to CSV
    save_accounts()

    return True, f"Successfully transferred ₦{amount} to {receiver}"
        
# trial = 1  
while True:
    if current_user == None:
        # Show this menu when NO ONE is logged in
        print("\n=== BEACON Bank ===")
        print("1. Create Account")
        print("2. Login") 
        print("3. Exit")
        
        choice = input("Choose: ")
        
        if choice == "1":
            user = input("Username: ")
            pwd = input("Password: ")
            success, msg = create_account(user, pwd)
            print(msg)
            if success:
                current_user = user  # <-- HERE! We store the username in the variable

        
        if choice == "2":  # Login
            user = input("Username: ")
            pwd = input("Password: ")
            success, user, msg = login(user, pwd)
            print(msg)
            if success:
                current_user = user  # <-- HERE! We store the username in the variable
                
        if choice == "3":
            break

    else:
        # Show this menu when someone IS logged in
        print(f"\n=== Welcome {current_user} ===")  # <-- We use it here
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. View Balance")
        print("5. transactions History")
        print("6. Logout")
        
        choice = input("Choose: ")
            
        match choice:
            case "1":
                amt = float(input("Amount: "))
                success, msg = deposit(current_user, amt)  # <-- Pass it here
                print(msg)
            case "2":
                amt = float(input("Amount: "))
                success, msg = withdraw(current_user, amt)  # <-- Pass it here
                print(msg)
            case "3":
                amt = float(input("Amount: "))
                receiver = (input("Receiver user name:"))
                success, msg = transfer(current_user, receiver, amt)  # <-- Pass it here
                print(msg)
            case "4":
                success, msg = view_balance(current_user)
                print(msg)
            case "5":
                success, msg = view_transactions(current_user)
                print(msg)
            
        if choice == "6":  # Logout
            current_user = None  # <-- Throw away wristband
            print("Logged out ✅")
            
    # trial += 1