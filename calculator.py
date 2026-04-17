#Ask for the user's input  

num1 = int(input("enter first number: "))
op = input("enter operator: (+ , _ , * , / , %): ")
num2 = int(input("enter second number: "))

#perform the calculation based on the operator provided by the user

if op == "+":
    print(num1 + num2)

elif op == "-":
    print(num1 - num2)

elif op == "*":
    print(num1 * num2)

elif op == "/":
    print(num1 / num2)

elif op == "%":
    print(num1 % num2)

else:
    print("Wrong operator or invalid choice, please try again")
