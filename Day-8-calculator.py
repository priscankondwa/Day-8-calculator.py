# calculator.py

# Ask the user for input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter an operator (+, -, *, /, %, **): ")

# Perform calculation based on operator
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    # Handling division by zero
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
elif operator == "%":
    result = num1 % num2
elif operator == "**":
    result = num1 ** num2
else:
    result = "Invalid operator!"

# Print the result
print(f"The result of {num1} {operator} {num2} is: {result}")


