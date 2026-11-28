# Case Study 68: Energy Conservation Before-and-After Analysis

names = []
before_usage = []
after_usage = []

count = int(input("Number of appliances: "))

for i in range(count):
    name = input("Appliance name: ")
    before = float(input("Usage before (kWh): "))
    after = float(input("Usage after (kWh): "))

    if before <= 0 or after < 0:
        print("Invalid readings; appliance skipped.")
    else:
        names.append(name)
        before_usage.append(before)
        after_usage.append(after)

if len(names) == 0:
    print("No valid appliance readings.")
else:
    best_index = 0
    greatest_saving = before_usage[0] - after_usage[0]

    for i in range(len(names)):
        saving = before_usage[i] - after_usage[i]
        percentage = saving / before_usage[i] * 100

        print(names[i], "saved:", round(saving, 2), "kWh")
        print("Saving percentage:", round(percentage, 2), "%")

        if saving > greatest_saving:
            greatest_saving = saving
            best_index = i

        if saving < 0:
            print("Consumption increased.")
        elif saving == 0:
            print("No change in consumption.")
        else:
            print("Energy consumption reduced.")

    print("Greatest saving:", names[best_index],
          "with", round(greatest_saving, 2), "kWh")
