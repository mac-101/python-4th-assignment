market = {
    "GOLD": 200,
    "OIL": 50,
    "APPLE": 150,
    "TESLA": 300,
    "BITCOIN": 50000
}

profile = {
    "balance" : 100000,
    "asset" : {
        "GOLD": 6},
    "transactions" : []
}

def view_market():
    print("====Available Market ====")
    print("\n=Items=, =Price=\n")
    for x, y in market.items():
        print(x, y)
        
def buy_asset():
    print("====Available Market ====")
    print("\n==select an item==")
    print("\n=Items=, =Price=")
    for key, value in market.items():
        print(key, value)
        
        
    choice = input("Select an item: ").upper()
    amt = int(input("Quantity: "))
    
    if choice not in market:
        print("Asset does not exist")
        return
        
    if amt <= 0 :
        print("Quantity must be more than 0")
        return
        
    cost = market[choice] * amt
    
    if cost > profile["balance"]:
        print("\ninsufficient balnce. Can't complete this purchase")
        return
    else:
        print(f"\nBuying {amt} {choice} for {cost}")
        approval = input("\nbuy / cancel: ")
        if approval == "buy":
            profile["balance"] -= cost
            if choice in profile["asset"]:
                profile["asset"][choice] += amt
            else:
                profile["asset"][choice] = amt
            profile["transactions"].append(f"Purchased {amt} {choice} for {cost}")
            print("\nTransaction Successful")
            print(f"Purchased {amt} {choice} for {cost}")
            print(f"{profile['asset']}")
        else:
            return 
        
        
def sell_asset():
    print("\n====My Asset ====")
    print("==select an item to sell==")
    print("\n=Items=, =Quantity=\n")
    for key, value in profile["asset"].items():
        print(key, value)
        
        
    choice = input("Select an item: ").upper()
    amt = int(input("Quantity: "))
    
    if choice not in profile["asset"]:
        print("Asset does not exist")
        return
        
    if amt <= 0 :
        print("Quantity must be more than 0")
        return
            
    if amt > profile["asset"][choice]:
        print("\n Dont have enough asset for this sell")
        return
    
    value = market[choice] * amt
    approval = input("\nsell / cancel: ")
    if approval == "sell":
        profile["asset"][choice] -= amt
        if profile["asset"][choice] == 0:
            del profile["asset"][choice]
        profile["balance"] += value
        profile["transactions"].append(f"Sold {amt} {choice} for {value}")
        print("\nTransaction Successful")
        print(f"Sold {amt} {choice} for {value}")
        print(f"{profile['asset']}")
    else:
        return     

def assets():
    for key, value in profile["asset"].items():
        print(key, value)
    
def transactions():
    print("\n===Trading History====")
    if len(profile["transactions"]) <= 0:
        print("=No trading history=")
        return
    else:
        for x in profile["transactions"]:
            print(x)
    
    
    
    
# sell_asset()

while True:
    print("\n===== Beacon trade simulator =====")
    print("Balance:", profile["balance"])
    print("1. View Market")
    print("2. Buy Asset")
    print("3. Sell Asset")
    print("4. View Portfolio")
    print("5. Transactions History")
    print("6. Exit")
    
    choice = input("Choose: ")
    
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Please pick a valid number")
            
    match choice:
        case "1":
            view_market()  # <-- Pass it here
        case "2":
            buy_asset()  # <-- Pass it here
        case "3":
            sell_asset()  # <-- Pass it here
        case "4":
            assets()
        case "5":
            transactions()
            
        
    if choice == "6":  # Logout
        current_user = None  # <-- Throw away wristband
        print("Logged out ✅")
        break