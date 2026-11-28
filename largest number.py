a=int(input("Enter your number:"))
b=int(input("Enter your number:"))
c=int(input("Enter your number:"))
if a>=b and a>=c:
    print(a,"is largest")
elif b>=a and b>=c:
    print(b,"is largest")
else:
    print(c,"is largest")