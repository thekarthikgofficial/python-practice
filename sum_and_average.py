try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    nums = [a, b, c]
    print("The sum of the numbers:", sum(nums))
    print("The average of the numbers:", sum(nums) / len(nums))
    print("The maximum number:", max(nums))
    print("The minimum number:", min(nums))
except ValueError:
    print("Please enter valid whole numbers")
