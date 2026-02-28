# 4 Bank Management System Project

# Account class to manage individual accounts
class Account:
    def __init__(self, username, password, balance=0):
        self.username = username
        self.password = password
        self.balance = balance

    def Deposit_amount(self, amount):
        self.balance += amount  # deposit amount into account 
        print(f"{amount} deposited successfully.")

    def withdraw_amount(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdraw amount is: {amount} and new balance is: {self.balance}")
        else:
            print("Insufficient funds.")

    def check_balance(self):
        print(f"Your current balance is: {self.balance}")

    def Mini_statement(self):
        print("Mini statement:")
        print(f"Account name: {self.username}")
        print(f"Current balance: {self.balance}")


# Bank management class used for account transactions and user interactions 
class Bankmanagement:
    def __init__(self):
        # using dictionary to store username and Account object
        self.accounts = {}

    def Create_account(self):
        username = input("Enter the username: ")
        password = input("Enter the password: ")

        if username in self.accounts:  # check for duplicate accounts 
            print("Username already exists.")
        else:
            self.accounts[username] = Account(username, password, 0)
            print("Your account has been created successfully.")

    def login(self):
        username = input("Enter the username: ")
        password = input("Enter the password: ")

        if username in self.accounts:
            user_account = self.accounts[username]
            if user_account.password == password:
                print(f"Login successful, welcome {username}!")
                return user_account
            else:
                print("Incorrect password, please try again.")
                return None
        else:
            print("Username not found, please check again.")
            return None  # if login fails

    def Deposit_amount(self, useraccount):
        amount = int(input("Enter the deposit amount: "))
        if amount > 0:
            useraccount.Deposit_amount(amount)
        else:
            print("Invalid amount.")

    def withdraw_amount(self, useraccount):
        amount = int(input("Enter the withdrawal amount: "))
        if amount > 0:
            useraccount.withdraw_amount(amount)
        else:
            print("Invalid amount.")

    def check_balance(self, useraccount):
        useraccount.check_balance()

    def Mini_statement(self, useraccount):
        useraccount.Mini_statement()

    def exit(self):
        print("Thank you for using our ATM.")
        exit()


# Main program start 
bank = Bankmanagement()

# while loop to keep the program running 
while True:
    print("\nWelcome to SBI Bank")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")
    choice = input("Enter an option: ")

    if choice == "1":
        bank.Create_account()

    elif choice == "2":
        user_account = bank.login()
        if user_account:
            while True:
                print("\nWelcome to SBI ATM")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. Mini Statement")
                print("5. Logout")
                sub_choice = input("Enter your choice: ")

                if sub_choice == "1":
                    bank.Deposit_amount(user_account)
                elif sub_choice == "2":
                    bank.withdraw_amount(user_account)
                elif sub_choice == "3":
                    bank.check_balance(user_account)
                elif sub_choice == "4":
                    bank.Mini_statement(user_account)
                elif sub_choice == "5":
                    print("Logged out successfully.")
                    break
                else:
                    print("Invalid selection, please try again.")
    elif choice == "3":
        bank.exit()
    else:
        print("Sorry, you have entered an invalid choice, please try again.")