#Asking  for the first number;
num1=float(input("Please enter the first number of your arithmetic problem: "))

#Asking for the second number;
num2=float(input("Please input the second number of your arithmetic problem: "))

#Asking for the arithmetic operator the user wishes to use:
operator=input("Please input the operator you wish to use(+, -, *, /,) either; adding, subtraction, multiplication, or division: ")

#Perform the calculation based on the operator the user chooses;
if operator=="+":
    result = num1 + num2
elif operator=="-":
    result = num1- num2
elif operator=="*":
    result=num1 * num2
elif operator=="/":
    result=num1 / num2
else: 
    result= "INVALID OPERATOR!"

#output the final result
print(f"{num1} {operator} {num2} = {result}")