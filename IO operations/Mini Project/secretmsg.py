from collections import Counter
import os
import string

def secret_message(filename):
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found. Please check the path.")
        return

   
    with open(filename, "r") as f:
        lines = f.readlines()
    num_lines = len(lines)
    if num_lines <= 12:
        meeting_time = f"{num_lines} AM"
    else:
        meeting_time = f"{num_lines - 12} PM"

    words = []
    for line in lines:
        for word in line.split():
            clean_word = word.strip(string.punctuation)
            words.append(clean_word)

    freq = Counter(words)
    place_word, count = freq.most_common(1)[0]

    print("Meeting time:", meeting_time)
    print("Meeting place:", place_word, "Street")

secret_message("sample.txt")
