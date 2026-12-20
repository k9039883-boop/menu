menu = {
    'Ice Cream' : 50,
    'Dosa and Idli' : 100,
    'Burger' : 50,
    'White Sauce Pasta' : 150,
    'Spaghetti' : 300,
}

#Greet the user
print("Welcome to our Nidhi restaurant!")
print("Here is our menu:")
for item, price in menu.items():
    print(f"{item}: Rs. {price}")

order_total = 0 
#Take the user's order
while True:
    order = input("please enter the item you want to order (or type 'done' to finish):")
    if order.lower() == 'done':
        break
    elif order in menu:
        order_total += menu[order]
        print(f"{order} added to your order. Current total: Rs. {order_total}")
    else:
        print("Sorry, we don't have that item on the menu. Please choose from the menu.")
        