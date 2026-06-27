def read_n_lines(filename, n):
    with open(filename, "r") as f:
        for i in range(n):
            line = f.readline().strip()
            if line:   # avoid printing empty lines
                print(line)

# Call the function once with the filename
read_n_lines(r"C:\Users\ASUS\Downloads\Milestone 1 Assignment\IO operations\sample.txt", 3)
