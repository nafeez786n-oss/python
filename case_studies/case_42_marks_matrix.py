# Case Study 42: Student Marks Matrix Analysis

students = int(input("Number of students: "))
subjects = int(input("Number of subjects: "))

if students <= 0 or subjects <= 0:
    print("Counts must be positive.")
else:
    marks = []

    for i in range(students):
        row = []
        print("Enter marks for student", i + 1)
        for j in range(subjects):
            mark = float(input("Subject " + str(j + 1) + ": "))
            if mark < 0 or mark > 100:
                mark = 0
                print("Invalid mark; 0 recorded.")
            row.append(mark)
        marks.append(row)

    highest_total = -1
    top_student = 0

    for i in range(students):
        total = 0
        for j in range(subjects):
            total = total + marks[i][j]
        print("Student", i + 1, "total:", total)
        if total > highest_total:
            highest_total = total
            top_student = i + 1

    threshold = float(input("Low subject-average threshold: "))
    for j in range(subjects):
        total = 0
        for i in range(students):
            total = total + marks[i][j]
        average = total / students
        print("Subject", j + 1, "average:", round(average, 2))
        if average < threshold:
            print("Subject", j + 1, "has a low average.")

    print("Top student:", top_student,
          "with total", highest_total)
