import random
import datetime

expenses = {}

def add_expenses(name, amount):
    expenses[name] = amount
    print(f"{name} been registered!")
    
def show_total():
    total = 0
    for amount in expenses.values():
        cleaned = amount.replace("k", "")
        total = total + float(cleaned)
    print(f"Total expenses: k{total}")
      
def show_expenses():
    if len(expenses) == 0:
        print("No expenses yet!")
    else:
        for name, amount in expenses.items():
            print(f"{name} : {amount}")

def search_for_expenses(name):
    if name in expenses:
        print(f"Found! {name} : {expenses[name]}")
    else:
        print(f"{name} was not registered!")

def save_expenses():
    with open("expenses.txt", "w") as file:
        for name, amount in expenses.items():
            file.write(f"{name},{amount}\n")
    print("expenses registered!")

def load_expenses():
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                expenses[parts[0]] = parts[1]
        print("expenses wired in!")
    except FileNotFoundError:
        print("let's get it worked out!")

def menu():
    load_expenses()
    while True:
        print("====================")
        print("1. Register expenses")
        print("2. Show all regiatered expenses")
        print("3. Search all registered expenses")
        print("4. Total amount of expenses")
        print("5. Save and Exit")
        print("====================")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Name of expense: ")
            amount = input("how much does it cost?: ")
            add_expenses(name, amount)
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            name = input("Enter name of expense: ")
            search_for_expenses(name)
        elif choice == "4":
             show_total()
        elif choice == "5":
            save_expenses()
            print(f"Goodbye kind user!")
            break
        else:
            print("Invalid option!")

menu()
