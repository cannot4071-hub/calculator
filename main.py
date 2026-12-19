print("+ - * /")
x = input("Enter mathematical operator: ")

a = int(input("Now the first value: "))
b = int(input("Enter another value: "))

if x == "-":
    print(a-b)
elif x == "+":
    print(a+b)
elif x == "*":
    print(a*b)
elif x == "/":
    print(a/b)
else:
    print("Enter a valid mathematical operator.")