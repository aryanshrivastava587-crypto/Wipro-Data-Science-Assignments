def file_to_list(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]

# Call the function once with the absolute path
lines_list = file_to_list(r"C:\Users\ASUS\Downloads\Milestone 1 Assignment\IO operations\sample.txt")
print(lines_list)
