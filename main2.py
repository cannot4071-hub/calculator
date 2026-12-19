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

excla = "!"

ask = input("Calculate more? [y/N]: ")
if ask == "y" or "Y":
    print("no", end=excla)
elif ask == "n" or "N":
    print("bye-bye", end=excla)
