MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit  = 0

on = True

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def is_res_suf(order):
    for items in order:
        if order[items] > resources[items]:
            print(f"sorry we don't have enough {items}")
            return False
    return True

def process_coins():
    print("Insert the coins")
    total = int(input("number of quarters: "))*0.25
    total+= int(input("number of dimes: "))*0.10
    total += int(input("number of nickles: ")) * 0.05
    total += int(input("number of pennies: ")) * 0.01

    return total

def is_trans_successful(user_money, cost_price):
    global profit
    if user_money < cost_price:
        print("Sorry you don't have enough money. Amount refunded.")
        return False
    elif user_money>= cost_price:
        change = round(user_money-cost_price,2)
        profit += cost_price
        print(f"here is your change, {change}")
        return True

def make_coffee(coffee_name, order):
    for items in order:
        resources[items] -= order[items]
    print(f"Here is your {coffee_name}. Enjoy!")

def check_input_is_correct(MENU,user_choice):
    if user_choice in MENU.keys():
        return True
    else:
        return False

while on:
    user_choice = input(" What would you like? (espresso/latte/cappuccino):").lower()
    if user_choice == "off":
        on = False
    elif user_choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")

    elif check_input_is_correct(MENU,user_choice):
        coffee = MENU[user_choice]
        if is_res_suf(coffee["ingredients"]):
            payment = process_coins()
            if is_trans_successful(payment,coffee["cost"]):
                make_coffee(user_choice,coffee["ingredients"])

    else:
        print("Please enter valid input")






