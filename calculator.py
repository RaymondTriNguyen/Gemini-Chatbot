num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
whileVariable=0;
while whileVariable==0:
    symbol = str(input("Enter '+', '-', '*', or '/': "))
    if symbol == "+":
        print(num1 + num2)
        break
    elif symbol == "-":
        print(num1 - num2)
        break
    elif symbol == "*":
        print(num1 * num2)
        break
    elif symbol == "/":
        print(num1 / num2)
        break
    else:
        print("Invalid symbol")
