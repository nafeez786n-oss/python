# Case Study 23: Student Timetable and Room Conflict Detection

schedule = []
count = int(input("Number of classes: "))

if count <= 0:
    print("Enter at least one class.")
else:
    for i in range(count):
        print("Class", i + 1)
        course = input("Course name: ")
        room = input("Room number: ").lower()
        day = input("Day: ").lower()
        start = int(input("Start time (HHMM): "))
        end = int(input("End time (HHMM): "))

        start_hour = start // 100
        start_minute = start % 100
        end_hour = end // 100
        end_minute = end % 100

        valid_start = (0 <= start_hour <= 23 and
                       0 <= start_minute <= 59)
        valid_end = (0 <= end_hour <= 23 and
                     0 <= end_minute <= 59)

        if valid_start and valid_end and start < end:
            schedule.append((course, room, day, start, end))
        else:
            print("Invalid time interval; entry skipped.")

    conflict_found = False
    for i in range(len(schedule)):
        for j in range(i + 1, len(schedule)):
            first = schedule[i]
            second = schedule[j]

            same_day = first[2] == second[2]
            overlap = first[3] < second[4] and second[3] < first[4]

            if same_day and overlap and first[1] == second[1]:
                print("Room conflict:", first[0], "and", second[0],
                      "both require", first[1], "on", first[2])
                conflict_found = True

    if conflict_found == False:
        print("No room conflicts found. Timetable is valid.")
    else:
        print("Please revise the room allocation.")
