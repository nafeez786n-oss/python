# Case Study 57: Smart Canteen Order and Stock Management

items = ["Sandwich", "Juice", "Rice Bowl"]
prices = [40, 25, 60]
stock = [10, 15, 8]

orders = int(input("Number of customer orders: "))
total_sales = 0

if orders <= 0:
    print("Enter at least one customer order.")
else:
    for order in range(1, orders + 1):
        print("\nMenu")
        for i in range(len(items)):
            print(i + 1, items[i], "- Rs.", prices[i],
                  "- Stock:", stock[i])

        choice = int(input("Choose item number: "))
        quantity = int(input("Enter quantity: "))

        if choice < 1 or choice > len(items) or quantity <= 0:
            print("Invalid order.")
        else:
            index = choice - 1
            if quantity > stock[index]:
                print("Insufficient stock. Order rejected.")
            else:
                bill = prices[index] * quantity
                stock[index] = stock[index] - quantity
                total_sales = total_sales + bill
                print("Order accepted. Bill: Rs.", bill)

    print("\nTotal sales: Rs.", total_sales)
    print("Remaining stock:")
    for i in range(len(items)):
        print(items[i], ":", stock[i])
