menu = {
    "pizza": 3.00,
    "nacos": 3.40,
    "popcorn": 6.00,
    "fries": 2.50,
    "chips": 1.00,
    "pretzel": 3.50,
    "soda": 3.00,
    "lemonade": 4.25
}

cart = {}
total = 0


print("------ MENU ------")

for name, price in menu.items():
    print(f"{name}: ${price}")


while True:

    food = input("\nEnter what you want ('q' to finish, 'restart' to clear): ").lower()

    if food == "q":
        break

    if food == "restart":
        cart.clear()
        total = 0
        print("Cart cleared")
        continue

    if food not in menu:
        print(f"{food} is not available")
        continue


    if food in cart:

        ask = input(
            f"You already ordered {cart[food]} {food}. Add more? yes/no: "
        ).lower()

        while ask not in ["yes","no"]:
            ask = input("Please enter yes/no: ").lower()

        if ask == "no":
            continue


    amount = input(f"How many {food} do you want: ")

    while not amount.isdigit():

        if amount == "restart":
            cart.clear()
            total = 0
            break

        amount = input("Enter a valid number: ")

    amount = int(amount)


    cart[food] = cart.get(food,0) + amount

    total += menu[food] * amount

    print(f"Added {amount} {food} (${menu[food]*amount})")


print("\n------ ORDER ------")

for name, amount in cart.items():
    print(f"{amount} {name} --- ${menu[name]*amount}")

print(f"Total price: ${total}")
