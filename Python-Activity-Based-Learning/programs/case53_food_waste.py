# Case Study 53: Food Waste Monitoring System

days = int(input("Number of days: "))
limit = float(input("Acceptable wastage percentage: "))

if days <= 0 or limit < 0 or limit > 100:
    print("Invalid days or percentage limit.")
else:
    total_prepared = 0
    total_served = 0

    for day in range(1, days + 1):
        prepared = int(input("Meals prepared on day " + str(day) + ": "))
        served = int(input("Meals served on day " + str(day) + ": "))

        if prepared < 0 or served < 0 or served > prepared:
            print("Invalid meal counts; day skipped.")
            continue

        leftovers = prepared - served
        if prepared == 0:
            percentage = 0
        else:
            percentage = leftovers / prepared * 100

        total_prepared = total_prepared + prepared
        total_served = total_served + served

        print("Leftovers:", leftovers)
        print("Wastage percentage:", round(percentage, 2), "%")
        if percentage > limit:
            print("Warning: wastage is above the limit.")

    print("Total prepared:", total_prepared)
    print("Total served:", total_served)
    print("Total leftovers:", total_prepared - total_served)
