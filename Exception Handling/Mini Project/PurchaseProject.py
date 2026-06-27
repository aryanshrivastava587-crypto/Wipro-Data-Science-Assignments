import os

try:
    filename = input("Enter the file name: ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    purchased_items = 0
    free_items = 0
    amount_to_pay = 0
    discount = 0

    # Get the folder where this Python file is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, filename)

    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            data = line.split()

            if data[0].lower() == "discount":
                discount = int(data[1])

            elif data[1].lower() == "free":
                free_items += 1

            else:
                purchased_items += 1
                amount_to_pay += int(data[1])

    final_amount = amount_to_pay - discount

    print("No of items purchased:", purchased_items)
    print("No of free items:", free_items)
    print("Amount to pay:", amount_to_pay)
    print("Discount given:", discount)
    print("Final amount paid:", final_amount)

except FileNotFoundError:
    print("Error: File not found.")

except ValueError:
    print("Error: Invalid data in file.")

except IndexError:
    print("Error: Incorrect file format.")

except Exception as e:
    print("Unexpected error:", e)