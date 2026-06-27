import os

try:
    filename = input("Enter the file name: ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    script_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(script_dir, filename)

    with open(filepath, "r") as file:
        content = file.read()

    print("\nFile Content in Title Case:\n")
    print(content.title())

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print("Unexpected error:", e)