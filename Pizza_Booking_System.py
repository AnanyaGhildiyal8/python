#Pizza Booking System
import os
import numpy as np
import pandas as pd
#Defined two files users and orders where detail of each would be saved respectively
FILE_NAME = "users.txt"
ORDER_FILE = "orders.txt"

#function to create or look for the file of users and check if correct file
def load_users():
    users = {}
    if not os.path.exists(FILE_NAME):
        return users
    with open(FILE_NAME, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != 2:
                continue
            username, password = parts
            users[username] = password
    return users
#function to save the username and password in the file
def save_user(username, password):
    with open(FILE_NAME, "a") as f:
        f.write(username + "," + password + "\n")
#function to load the login system
def login_system():
    users = load_users()
    while True:
        print("\n1. Signup\n2. Login\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            username = input("Username: ")
            if username in users:
                print("User exists")
                continue
            password = input("Password: ")
            save_user(username, password)
            users[username] = password

        elif choice == "2":
            username = input("Username: ")
            password = input("Password: ")
            if username in users and users[username] == password:
                return username
            else:
                print("Invalid credenticals")

        elif choice == "3":
            return None
        else:
            print("Invalid input")
#classes to initialize cart, add into the cart ,show cart, clear cart
class Order:
    def __init__(self):
        self.cart = []
        self.total = 0

    def add(self, name, price):
        self.cart.append((name, price))
        self.total += price
        print(name, "added to cart")

    def show(self):
        if not self.cart:
            print("Cart empty")
            return
        print("\n--- CART ---")
        for item, price in self.cart:
            print(item, "-", price)
        print("Total:", self.total)

    def clear(self):
        self.cart.clear()
        self.total = 0
#function to apply discount to the total bill
def apply_discount(total, code="NONE"):
    match code:
        case "DISC10":
            return total * 0.9
        case "DISC20":
            return total * 0.8
        case _:
            return total
#function to show the most expensive item in the cart
def show_stats(cart):
    prices = [item[1] for item in cart]
    expensive = list(filter(lambda x: x > 300, prices))
    print("Expensive items:", expensive)
#function to select size of pizza or beverage and charge accordingly
def apply_size(price, size):
    if size == "1":
        return price
    elif size == "2":
        return price + 100
    elif size == "3":
        return price + 200
    else:
        return price
#function to select the crust of the pizza and charge accordingly
def apply_crust(price, crust):
    if crust == "1":
        return price
    elif crust == "2":
        return price + 50
    elif crust == "3":
        return price + 120
    else:
        return price

user = login_system()

if user:
    print("Welcome,", user)

order = Order()
#Basic app menu
while True:
    print("\n==== PIZZA SYSTEM ====")
    print("1. Order")
    print("2. Checkout")
    print("3. History")
    print("4. Exit")

    choice = input("Enter: ")

    if choice == "1":
        #order menu
        while True:
            print("\n==== MENU ====")
            print("1. Pizza")
            print("2. Sides")
            print("3. Beverages")
            print("4. Make Your Own Pizza")
            print("5. Back")

            c = input("Enter: ")

            if c == "1":
                print("\n1. Veg\n2. Non-Veg")
                t = input("Enter: ")

                if t == "1":
                    pizzas = [
                        ("Margherita", 200), #sub menu
                        ("Farmhouse", 300),
                        ("Peppy Paneer", 350),
                        ("Veg Extravaganza", 400)
                    ]
                elif t == "2":
                    pizzas = [
                        ("Chicken Dominator", 400),
                        ("Pepperoni", 450),
                        ("Chicken Sausage", 380), #sub menu
                        ("Chicken Tikka", 420)
                    ]
                else:
                    continue

                for i in range(len(pizzas)):
                    print(i+1, pizzas[i][0], "-", pizzas[i][1])

                try:
                    p = int(input("Enter: "))
                    name, price = pizzas[p-1]

                    print("\nSelect Size:")
                    print("1. Small (+0)")
                    print("2. Medium (+100)")  #sub menu
                    print("3. Large (+200)")
                    size = input("Enter: ")
                    price = apply_size(price, size)

                    order.add(name, price)
                except:
                    print("Invalid choice")

            elif c == "2":
                print("1. Veg\n2. Non-Veg")
                s_type = input("Enter: ")

                if s_type == "1":
                    sides = [
                        ("Garlic Bread", 150),
                        ("Pasta", 200),  #sub menu
                        ("Cheese Balls", 180)
                    ]
                elif s_type == "2":
                    sides = [
                        ("Chicken Wings", 250),
                        ("Chicken Nuggets", 220) #sub menu
                    ]
                else:
                    print("Invalid choice")

                for i in range(len(sides)):
                    print(i+1, sides[i][0], "-", sides[i][1])

                try:
                    s = int(input("Enter: "))
                    name, price = sides[s-1]
                    order.add(name, price)
                except:
                    print("Invalid")

            elif c == "3":
                drinks = [
                    ("Coke", 50),
                    ("Pepsi", 50),
                    ("Juice", 70)
                ]

                for i in range(len(drinks)):
                    print(i+1, drinks[i][0])

                try:
                    b = int(input("Enter: "))
                    name = drinks[b-1][0]

                    print("\n1. Small - 50\n2. Large - 100")
                    size = input("Enter: ")
                    if size == "1":
                        price = 50
                    elif size == "2":
                        price = 100
                    else:
                        continue

                    order.add(name, price)
                except:
                    print("Invalid")

            elif c == "4":
                base = 200

                print("\nSelect Size:")
                print("1. Small\n2. Medium\n3. Large")
                size = input("Enter: ")
                price = apply_size(base, size)

                print("\nSelect Crust:")
                print("1. Thin\n2. Normal\n3. Cheese Burst")
                crust = input("Enter: ")
                price = apply_crust(price, crust)

                toppings = input("Enter toppings (comma separated): ").split(",")
                price += len(toppings) * 50

                order.add("Custom Pizza", price)

            elif c == "5":
                break
            else:
                print("Invalid choice")
#calculate the average and highest price
    elif choice == "2":
        try:
            if not order.cart:
                raise Exception("Cart empty")
            order.show()
            confirm=input("Do you wish to proceed? (y/n): ")
            if confirm.lower()!="y":
                print("Cancelling...")
                confirm2=input("do you want to delete saved cart? (y/n): ")
                if confirm2.lower()=="y":
                    print("deleting saved cart")
                    order.clear()
                else:
                    continue
                continue
            prices = [item[1] for item in order.cart]
            arr = np.array(prices)
            print("Average price:", np.mean(arr))
            print("Max price:", np.max(arr))
            final = apply_discount(order.total, input("Enter discount code: "))
            print("Final bill:", final)
            with open(ORDER_FILE, "a") as f:
                f.write(user + "," + str(final) + "\n")
            df = pd.DataFrame(order.cart, columns=["Item", "Price"])
            print("\nOrder Summary:")
            print(df)
            show_stats(order.cart)
            order.clear()

        except Exception as e:
            print("Error:", e)
#show history
    elif choice == "3":
        if not os.path.exists(ORDER_FILE):
            print("No history")
        else:
            df = pd.read_csv(ORDER_FILE, names=["User", "Total"])
            print(df[df["User"] == user])

    elif choice == "4":
        break

    else:
        print("Invalid")