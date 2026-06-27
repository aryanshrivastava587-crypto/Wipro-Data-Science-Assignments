def read_file(filename):
    with open(filename, "r") as f:
        content = f.read()
    print(content)

# Just call it ONCE with the filename
read_file(r"c:\Users\ASUS\Downloads\Milestone 1 Assignment\Io operations\sample.txt")
