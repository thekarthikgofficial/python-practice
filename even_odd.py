try:
    i = int(input("Enter a number: "))
    if i % 2 == 0:
        print("This number is Even")
    else:
        print("This number is Odd")
except ValueError:
    print("Please enter a valid whole number")
