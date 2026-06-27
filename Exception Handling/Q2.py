#Prime Number Check with Exception Handling
try:
    num = int(input("Enter a number: "))

    if num <= 1:
        print(num, "is not a prime number.")

    else:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, "is a prime number.")
        else:
            print(num, "is not a prime number.")

except ValueError:
    print("Error: Please enter a valid integer.")

except Exception as e:
    print("Unexpected error:", e)