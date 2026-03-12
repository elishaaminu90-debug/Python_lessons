# Build a Bank System using functions
#Requirements:
#create_account()
#deposit()
#withdraw()
#check_balance()
#transfer() (bonus)
import json
import os
import hashlib
from datetime import datetime

# Load accounts file
if os.path.exists("bank_v4.json"):
    with open("bank_v4.json", "r") as f:
        accounts = json.load(f)
else:
    accounts = {}

# Save accounts file
def save_accounts():
    with open("bank_v4.json", "w") as f:
        json.dump(accounts, f, indent=4)

# Hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Create new account
def create_account(name, password, pin):
    if name in accounts:
        return " Account already exists."

    accounts[name] = {
        "password": hash_password(password),
        "pin": str(pin),
        "balance": 0.0,
        "failed_attempts": 0,
        "locked": False,
        "history": []
    }

    save_accounts()
    return f" Account created for {name}."

# Add transaction history
def add_history(name, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    accounts[name]["history"].append(f"[{timestamp}] {message}")
    save_accounts()

# Login system (password or PIN)
def login(name):
    if name not in accounts:
        return False, " Account does not exist."

    if accounts[name]["locked"]:
        return False, " Account is locked due to too many failed attempts."

    print("\n1. Login with Password\n2. Login with PIN")
    method = input("Choose method: ")

    if method == "1":
        password = input("Enter password: ")
        if accounts[name]["password"] != hash_password(password):
            accounts[name]["failed_attempts"] += 1
            if accounts[name]["failed_attempts"] >= 3:
                accounts[name]["locked"] = True
                save_accounts()
                return False, " Account locked after 3 failed attempts."
            save_accounts()
            return False, " Wrong password."
        accounts[name]["failed_attempts"] = 0
        save_accounts()
        return True, f" Login successful. Welcome {name}!"

    elif method == "2":
        pin = input("Enter PIN: ")
        if accounts[name]["pin"] != pin:
            return False, " Incorrect PIN."
        return True, f" Login successful via PIN. Welcome {name}!"

    else:
        return False, " Invalid login choice."

# Deposit
def deposit(name, amount):
    if amount <= 0:
        return " Amount must be positive."
    accounts[name]["balance"] += amount
    add_history(name, f"Deposited {amount:.2f}")
    return f" Deposited {amount:.2f}"

# Withdraw
def withdraw(name, amount):
    if amount <= 0:
        return " Amount must be positive."
    if accounts[name]["balance"] < amount:
        return " Insufficient funds."
    accounts[name]["balance"] -= amount
    add_history(name, f"Withdrew {amount:.2f}")
    return f" Withdrawn {amount:.2f}"

# Check balance
def check_balance(name):
    balance = accounts[name]["balance"]
    return f" Balance: {balance:.2f}"

# Transfer money
def transfer(from_name, to_name, amount):
    if to_name not in accounts:
        return " Receiver does not exist."
    if amount <= 0:
        return " Amount must be positive."
    if accounts[from_name]["balance"] < amount:
        return " Insufficient funds."

    accounts[from_name]["balance"] -= amount
    accounts[to_name]["balance"] += amount

    add_history(from_name, f"Transferred {amount:.2f} to {to_name}")
    add_history(to_name, f"Received {amount:.2f} from {from_name}")

    return f" Transferred {amount:.2f} to {to_name}"

# Print statement
def print_statement(name):
    print("\n===== TRANSACTION HISTORY =====")
    for record in accounts[name]["history"]:
        print(record)
    print("===============================")

# Close account
def close_account(name):
    del accounts[name]
    save_accounts()
    return "🗑 Account closed successfully."

# Interest calculation (2% monthly)
def add_interest(name):
    interest = accounts[name]["balance"] * 0.02
    accounts[name]["balance"] += interest
    add_history(name, f"Interest added: {interest:.2f}")
    return f" Interest of {interest:.2f} added."

# Admin panel
def admin_panel():
    print("\n===== ADMIN PANEL =====")
    print("1. View All Accounts")
    print("2. Unlock Account")
    print("3. Exit Admin")

    choice = input("Choose option: ")

    if choice == "1":
        for acc in accounts:
            print(f"- {acc} | Balance: {accounts[acc]['balance']}")
    elif choice == "2":
        name = input("Enter account to unlock: ")
        if name in accounts:
            accounts[name]["locked"] = False
            accounts[name]["failed_attempts"] = 0
            save_accounts()
            print(" Account unlocked.")
        else:
            print(" Account doesn't exist.")
    else:
        print("Exiting admin panel.")

# Logged-in menu
def user_menu(name):
    while True:
        print("\n===== BANK MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance")
        print("4. Transfer")
        print("5. Transaction History")
        print("6. Add Monthly Interest")
        print("7. Close Account")
        print("8. Logout")

        choice = input("Choose: ")

        if choice == "1":
            amt = float(input("Amount: "))
            print(deposit(name, amt))

        elif choice == "2":
            amt = float(input("Amount: "))
            print(withdraw(name, amt))

        elif choice == "3":
            print(check_balance(name))

        elif choice == "4":
            to = input("Send to: ")
            amt = float(input("Amount: "))
            print(transfer(name, to, amt))

        elif choice == "5":
            print_statement(name)

        elif choice == "6":
            print(add_interest(name))

        elif choice == "7":
            print(close_account(name))
            return

        elif choice == "8":
            print(" Logged out.")
            return

        else:
            print(" Invalid choice.")

# Main
def main():
    while True:
        print("\n===== BANK SYSTEM V4 =====")
        print("1. Create Account")
        print("2. Login")
        print("3. Admin Panel")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            name = input("Enter name: ")
            password = input("Set password: ")
            pin = input("Set 4-digit PIN: ")
            print(create_account(name, password, pin))

        elif choice == "2":
            name = input("Enter account name: ")
            ok, msg = login(name)
            print(msg)
            if ok:
                user_menu(name)

        elif choice == "3":
            admin_pass = input("Admin password: ")
            if admin_pass == "admin123":
                admin_panel()
            else:
                print(" Wrong admin password.")

        elif choice == "4":
            print(" Goodbye.")
            break

        else:
            print(" Invalid option.")

main()