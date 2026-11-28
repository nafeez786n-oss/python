# Case Study 49: Tuple-Based Product Catalogue Audit

products = []
count = int(input("Number of products: "))
reorder_level = int(input("Reorder level: "))

if count <= 0 or reorder_level < 0:
    print("Enter a positive product count and non-negative reorder level.")
else:
    for i in range(count):
        product_id = input("Product ID: ")
        price = float(input("Price: "))
        quantity = int(input("Stock quantity: "))

        if price >= 0 and quantity >= 0:
            products.append((product_id, price, quantity))
        else:
            print("Invalid product record; skipped.")

    total_value = 0
    for product in products:
        product_id, price, quantity = product
        value = price * quantity
        total_value = total_value + value

        print(product_id, "inventory value:", value)
        if quantity < reorder_level:
            print("Reorder required for", product_id)

    print("Total inventory value:", total_value)
