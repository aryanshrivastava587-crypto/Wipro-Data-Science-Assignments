def append_to_file(filename):
    data = input("Enter text to append: ")
    with open(filename, "a") as f:
        f.write(data + "\n")
    print("Data appended successfully.")

# Call the function once with the absolute path
append_to_file(r"C:\Users\ASUS\Downloads\Milestone 1 Assignment\IO operations\sample.txt")
