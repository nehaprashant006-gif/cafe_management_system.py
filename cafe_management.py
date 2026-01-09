# Cafe Management System

menu = {
    "Coffee": 50,
    "Tea": 30,
    "Sandwich": 80,
    "Burger": 120,
    "Pizza": 200
} 
def show_menu():
    print("\n____Cafe Menu____")
    for item, price in menu.items():
        print(f"{item}: rupees{price}")
    print("_______________")

def take_order():
    total = 0
    order_details = {}

    while True:
        item = input("\nEnter item name (or 'done' to finish): ").title()
        if item == "Done":
            break

        if item in menu:
            quantity = int(input(f"Enter quantity of {item}: "))
            cost = menu[item] * quantity
            total += cost
            order_details[item] = quantity
        else:
            print("Item not available!")

    return total, order_details

def print_bill(total, order_details):
    print("\n____BILL____")
    for item, qty in order_details.items():
        print(f"{item} * {qty} = rupees{menu[item] * qty}")
        print("________")
        print(f"Total Amount: rupees{total}")
        print("Thank you! Visit Again.")

def main():
    print("Welcome to Cafe Management System")
    show_menu()
    total, order_details = take_order()
    print_bill(total, order_details)

if __name__ == "__main__":
    main()
  