# Case Study 48: Tuple-Based Employee Shift Conflict Detection

shifts = []
count = int(input("Number of shifts: "))

for i in range(count):
    employee = input("Employee name: ").lower()
    day = input("Day: ").lower()
    start = int(input("Start time (HHMM): "))
    end = int(input("End time (HHMM): "))

    if start < end:
        shifts.append((employee, day, start, end))
    else:
        print("Invalid shift; entry skipped.")

found = False
for i in range(len(shifts)):
    for j in range(i + 1, len(shifts)):
        first = shifts[i]
        second = shifts[j]

        if first[0] == second[0] and first[1] == second[1]:
            if first[2] < second[3] and second[2] < first[3]:
                print("Shift conflict for", first[0],
                      "on", first[1])
                found = True

if found == False:
    print("No employee shift conflicts found.")
