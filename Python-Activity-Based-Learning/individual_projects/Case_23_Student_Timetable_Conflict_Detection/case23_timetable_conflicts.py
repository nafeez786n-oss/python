# Case Study 23: Student Timetable Conflict Detection

schedule = []
count = int(input("Number of classes: "))

for i in range(count):
    print("Class", i + 1)
    course = input("Course name: ")
    day = input("Day: ").lower()
    start = int(input("Start time (HHMM): "))
    end = int(input("End time (HHMM): "))

    if start >= end:
        print("Invalid time interval; entry skipped.")
    else:
        schedule.append((course, day, start, end))

conflict_found = False
for i in range(len(schedule)):
    for j in range(i + 1, len(schedule)):
        first = schedule[i]
        second = schedule[j]

        same_day = first[1] == second[1]
        overlap = first[2] < second[3] and second[2] < first[3]

        if same_day and overlap:
            print("Conflict:", first[0], "and", second[0],
                  "on", first[1])
            conflict_found = True

if conflict_found == False:
    print("No timetable conflicts found.")
else:
    print("Please revise the timetable.")
