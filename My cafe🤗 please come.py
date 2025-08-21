# Define Menu of our Restaurant
menu = {
    'Non-veg Burger': 150,
    'Veg Burger': 120,
    'Juice': 80,
    'Non-veg Pizza': 180,
    'Veg Pizza': 130,
    'Tea': 30,
    'Coffee': 50
}

# Greet
print("Welcome to our Shop")
print("Non-veg Burger: Rs 150\nVeg Burger: Rs 120\nJuice: Rs 80\nNon-veg Pizza: Rs 180\nVeg Pizza: Rs 130\nTea: Rs 30\nCoffee: Rs 50")

order_total = 0

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Your item {item_1} is not available yet!")

another_order = input("Do you want to add another item ? (Yes/No) = ")
if another_order == "Yes":
    item_2 = input("Enter the name of item you want to order = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your item {item_2} has been added to your order")
    else:
        print(f"Your item {item_2} is not available yet!")

print(f"\nYour total bill is: Rs {order_total}")

    
    
         
        
