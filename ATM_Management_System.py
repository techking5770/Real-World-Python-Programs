import json
import os
from datetime import datetime

FILE_NAME = "atm_data.json"

# Default Account Details
default_data = {
    "name": "Sagar",
    "pin": "1234",
    "balance": 5000,
    "transactions": []
}


# Save Account Data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# Load Account Data
def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to read account data.")
            return default_data.copy()

    save_data(default_data)
    return default_data.copy()


# Transaction History
def add_transaction(data, transaction_type, amount):
    transaction = {
        "type": transaction_type,
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    data["transactions"].append(transaction)
    save_data(data)


# Check Balance
def check_balance(data):
    print("\nYour Account Balance:", data["balance"])


# Deposit Money
def deposit_money(data):
    try:
        amount = float(input("\nEnter Deposit Amount: "))

        if amount <= 0:
            print("Please Enter a Valid Amount!")

        else:
            data["balance"] += amount

            add_transaction(data, "Deposit", amount)

            print("Money Deposited Successfully!")
            print("Updated Balance:", data["balance"])

    except ValueError:
        print("Please Enter a Valid Number!")


# Withdraw Money
def withdraw_money(data):
    try:
        amount = float(input("\nEnter Withdrawal Amount: "))

        if amount <= 0:
            print("Please Enter a Valid Amount!")

        elif amount > data["balance"]:
            print("Insufficient Balance!")

        else:
            data["balance"] -= amount

            add_transaction(data, "Withdrawal", amount)

            print("Please Collect Your Cash!")
            print("Remaining Balance:", data["balance"])

    except ValueError:
        print("Please Enter a Valid Number!")


# Change PIN
def change_pin(data):
    old_pin = input("\nEnter Your Current PIN: ")

    if old_pin == data["pin"]:
        new_pin = input("Enter Your New 4-Digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            data["pin"] = new_pin
            save_data(data)

            print("PIN Changed Successfully!")

        else:
            print("PIN Must Contain Exactly 4 Digits!")

    else:
        print("Incorrect Current PIN!")


# View Transaction History
def transaction_history(data):
    print("\n========== TRANSACTION HISTORY ==========")

    if len(data["transactions"]) == 0:
        print("No Transactions Found.")

    else:
        for transaction in data["transactions"]:
            print("\nType:", transaction["type"])
            print("Amount:", transaction["amount"])
            print("Date:", transaction["date"])

    print("\n=========================================")


# Main ATM Program
def atm():
    data = load_data()

    print("================================")
    print("       WELCOME TO ATM")
    print("================================")

    pin = input("\nEnter Your ATM PIN: ")

    if pin != data["pin"]:
        print("Incorrect PIN! Access Denied.")
        return

    print("\nLogin Successful!")
    print("Welcome,", data["name"])

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")
        print("==============================")

        try:
            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:
                check_balance(data)

            elif choice == 2:
                deposit_money(data)

            elif choice == 3:
                withdraw_money(data)

            elif choice == 4:
                change_pin(data)

            elif choice == 5:
                transaction_history(data)

            elif choice == 6:
                print("\nThank You for Using Our ATM!")
                print("Have a Nice Day!")
                break

            else:
                print("Invalid Choice! Please Try Again.")

        except ValueError:
            print("Please Enter a Valid Number!")


# Start Application
atm()
