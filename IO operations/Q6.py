def word_frequency(filename):
    word = input("Enter word to count: ")
    with open(filename, "r") as f:
        words = f.read().split()
    count = words.count(word)
    print(f"Frequency of '{word}':", count)

# Call the function once with the absolute path
word_frequency(r"C:\Users\ASUS\Downloads\Milestone 1 Assignment\IO operations\sample.txt")
