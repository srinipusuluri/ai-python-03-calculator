first = float(input("First number: "))  # input() reads text; float() converts it to a number
operation = input("Choose +, -, * or /: ")  # Read the operation
second = float(input("Second number: "))  # Read the second number
if operation == "+":  # if checks a condition
    answer = first + second  # Addition operator
elif operation == "-":  # elif checks another condition
    answer = first - second  # Subtraction operator
elif operation == "*":
    answer = first * second  # Multiplication operator
elif operation == "/" and second != 0:
    answer = first / second  # Division; and combines conditions
else:
    answer = "Invalid operation or division by zero"
print("Result:", answer)  # Display the answer
