def longest_word(filename):
    with open(filename, "r") as f:
        words = f.read().split()
    longest = max(words, key=len)
    print("Longest word:", longest)

# Call the function once with the absolute path
longest_word(r"C:\Users\ASUS\Downloads\Milestone 1 Assignment\IO operations\sample.txt")
