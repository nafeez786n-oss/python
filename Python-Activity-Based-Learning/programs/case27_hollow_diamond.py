# Case Study 27: Advanced Numeric Pattern Generator

width = int(input("Enter an odd width (3 to 19): "))

if width < 3 or width > 19 or width % 2 == 0:
    print("Invalid width. Enter an odd number from 3 to 19.")
else:
    middle = width // 2

    for row in range(width):
        distance = middle - abs(row - middle)
        outer_spaces = " " * distance
        inner_count = 2 * (middle - distance) - 1

        if inner_count < 0:
            print(outer_spaces + "*")
        else:
            print(outer_spaces + "*" +
                  " " * inner_count + "*")
