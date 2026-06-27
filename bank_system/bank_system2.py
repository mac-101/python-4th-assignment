"""
1. Login Authentication
2. Check Balance
3. Deposit
4. Transfer
5. Buy Airtime / Data
6. Withdraw
7. Transaction History
8. Account Details
9. Close Account
10. Change Pin
    
"""

"""
User Attr.
1. Username / Password
2. Balance
3. Account Number - Account Name, 
4. is_active
5. Pin
"""
import datetime

class User():
    def __init__(self, username, password, account_number: int, 
                 account_name: str, pin: int = None, is_active = True, balance = 0.00, transaction_history = []):
        self.username = username
        self.password = password
        self.__balance = balance
        self.account_number = account_number
        self.account_name = account_name
        self.__pin = pin
        self.is_active = is_active
        self.transaction_history = transaction_history
    
    def login(self, username, password):
         if username == self.username and password == self.password:
             return True
         else:
             return False
    
    def check_Balance(self, pin):
        if pin != self.__pin:
            raise Exception("Invalid pin.")
        else:
            return self.__balance
            
    
    def deposit(self, amount, pin):
        if pin == self.__pin:
            if amount <= 0 or amount >= 15000:
                self.transaction_history.append({
                    "Type": "Deposit",
                    "Amount": amount,
                    "Status": "Failed",
                    "Date": datetime.datetime.now()
                })
                return False
            else:
                self.__balance += amount
                self.transaction_history.append({
                    "Type": "Deposit",
                    "Amount": amount,
                    "Status": "Successful",
                    "Date": datetime.datetime.now()
                })
                return True
        else:
            raise Exception("Invalid pin.")
    
    def transfer(self, amount, pin):
        if pin == self.__pin:
            if amount < self.__balance:
                self.__balance -= amount
                self.transaction_history.append({
                    "Type": "Transfer",
                    "Amount": amount,
                    "Status": "Successful",
                    "Date": datetime.datetime.now()
                })
                return True
            else:
                self.transaction_history.append({
                    "Type": "Transfer",
                    "Amount": amount,
                    "Status": "Failed",
                    "Date": datetime.datetime.now()
                })
                return False
        raise Exception ("Invalid pin.")
        
    # def buy_Airtime_or_Data(self, amount, isp, t_type, phone_number):
    #     ty = int(input("Choose 1 or 2: \n1. Airtime \n2. Data "))
    #     phone_number = int(input("Enter Phone Number: "))
    #     provider = input("Choose one: \na) MTN \nb) Glo \nc) Airtel")
    #     if amount < self.__balance:
    #         self.__balance -= amount
    #         return True
    #     else:
    #         return False
    
    def withdraw(self, amount, pin):
        if pin == self.__pin:
            if amount < self.__balance:
                self.__balance -= amount
                self.transaction_history.append({
                    "Type": "Withdraw",
                    "Amount": amount,
                    "Status": "Successful",
                    "Date": datetime.datetime.now()
                })
                return True
            else:
                self.transaction_history.append({
                    "Type": "Withdraw",
                    "Amount": amount,
                    "Status": "Failed",
                    "Date": datetime.datetime.now()
                })
                return False
        else:
            raise Exception ("Invalid pin.")

    def transaction_History(self, pin):
        if pin != self.__pin:
            raise Exception ("Invalid pin.")
        else:
            return self.__transaction_history
    
    def user_Details(self, pin):
        if pin != self.__pin:
            raise Exception ("Invalid pin.")
        else:
            return(
                f"""
                Account Name: {self.account_name}
                Account Number: {self.account_number}
                Username: {self.username}
                Balance: {self.__balance}
                """
            )
    
    def close_Account(self, pin):
        if pin != self.__pin:
            raise Exception ("Invalid pin.")
        else:
            self.is_active = False
            return True
        
    def create_Pin(self, pin):
        if self.__pin is not None:
            raise Exception ("Invalid pin.")
        else:
            self.__pin = pin
            return True
        
    def change_Pin(self, pin, new_pin):
        if pin != self.__pin:
            raise Exception ("Invalid pin.")
        else:
            new_pin = input("Input your new pin: ")
            self.__pin == new_pin
            return True
            