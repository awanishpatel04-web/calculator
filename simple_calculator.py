#simple calculator code in python
print("1. Addition(+) : ")
print("2. Subtaction(-) : ")
print("3. Multiplication(*) : ")
print("4. Division(/) : ")

choice = input("Enter your choice(1/2/3/4):")


if (choice == "1"):
    print("You selected Addition")
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the Second number:"))
    result = num1 + num2
    print("result: ", result)

elif (choice == "2"):
    print("You selected Subtraction")
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the Second number:"))
    result = num1 - num2
    print("result: ", result)

elif (choice == "3"):
    print("You selected Multiplication")
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the Second number:"))
    result = num1*num2
    print("result: ", result)

elif (choice == "4"):
    print("You selected Division")
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the Second number:"))
    if num2 != 0:
        result = num1 / num2
        print("Result =", result)
    else:
        print("Error! Division by zero is not allowed.")

else :
    print("Invalid choice")