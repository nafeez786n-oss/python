# Case Study 68: Energy Conservation Before-and-After Analysis

names = []
before_usage = []
after_usage = []
savings = []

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
    for i in range(len(names)):
        saving = before_usage[i] - after_usage[i]
        percentage = saving / before_usage[i] * 100
        savings.append((names[i], saving, percentage))

        print(names[i], "saved:", round(saving, 2), "kWh")
        print("Saving percentage:", round(percentage, 2), "%")

        if saving < 0:
            print("Consumption increased.")
        elif saving == 0:
            print("No change in consumption.")
        else:
            print("Energy consumption reduced.")

    # Sort appliances by absolute energy saved, highest first.
    for i in range(len(savings)):
        for j in range(i + 1, len(savings)):
            if savings[j][1] > savings[i][1]:
                temp = savings[i]
                savings[i] = savings[j]
                savings[j] = temp

    print("\nAppliance ranking by energy saved:")
    for i in range(len(savings)):
        name, saving, percentage = savings[i]
        print(i + 1, name, "-", round(saving, 2),
              "kWh (", round(percentage, 2), "%)")
