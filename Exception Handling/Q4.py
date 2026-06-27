#Check Whether the Number at a Given Index is Positive or Negative
numbers = [10, -5, 20, -15, 30, -25, 40, -35, 50, -45]

try:
    index = int(input("Enter an index (0-9): "))

    value = numbers[index]

    print("Number at index", index, "is", value)

    if value > 0:
        print("It is a positive number.")

    elif value < 0:
        print("It is a negative number.")

    else:
        print("It is zero.")

except IndexError:
    print("Error: Invalid index. Please enter a value between 0 and 9.")

except ValueError:
    print("Error: Please enter a valid integer.")

except Exception as e:
    print("Unexpected error:", e)