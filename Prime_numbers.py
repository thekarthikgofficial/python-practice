def prime_num(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


try:
    n = int(input("Enter the number: "))
    print("Is prime:", prime_num(n))
except ValueError:
    print("Please enter a valid whole number")
