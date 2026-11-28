# Case Study 16: Multi-Day Water Tank Simulation

capacity = float(input("Tank capacity (litres): "))
level = float(input("Initial water level (litres): "))
threshold = float(input("Target level (litres): "))
days = int(input("Number of days: "))

if capacity <= 0 or level < 0 or level > capacity:
    print("Invalid tank details")
elif threshold < 0 or threshold > capacity or days <= 0:
    print("Invalid threshold or number of days")
else:
    first_day = -1
    for day in range(1, days + 1):
        inflow = float(input("Day " + str(day) + " inflow: "))
        outflow = float(input("Day " + str(day) + " outflow: "))

        if inflow < 0 or outflow < 0:
            print("Invalid reading; enter non-negative values.")
            continue

        level = level + inflow
        overflow = 0
        shortage = 0

        if level > capacity:
            overflow = level - capacity
            level = capacity

        if outflow > level:
            shortage = outflow - level
            level = 0
        else:
            level = level - outflow

        print("Day", day, "level:", level,
              "overflow:", overflow, "shortage:", shortage)

        if first_day == -1 and level >= threshold:
            first_day = day

    if first_day == -1:
        print("Target level was not reached.")
    else:
        print("Target level first reached on day", first_day)
