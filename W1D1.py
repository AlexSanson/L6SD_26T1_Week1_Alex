"""Week 1 Day 1 Exercises."""

global task
task = 1
def space():
    global task
    print("\n\n---------------------")
    print(f"Task {task}\n\n")
    task += 1


# Exercise 1 - Write a Simple Calculator that takes user input for two numbers, 
# takes the two numbers, and adds the two and prints the result. 
# Repeat for subtraction, multiplication, and division.
space()
value1 = int(input("Enter first number: "))
value2 = int(input("Enter second number: "))
print(f"Add: {value1} + {value2} = {value1 + value2}")
print(f"Subtract: {value1} - {value2} = {value1 - value2}")
print(f"Multiply: {value1} * {value2} = {value1 * value2}")
print(f"Divide: {value1} / {value2} = {value1 / value2}")

# Exercise 2 - Create a Python script that checks if a given number is even or odd. 
# Print a message indicating the result.
space()
oe_num = int(input("Check if value is odd or even: "))
if oe_num % 2 == 0:
    print(f"{oe_num} is even.")
else:
    print(f"{oe_num} is odd.")

# Exercise 3 - Write a program that takes a user input for their age and checks if they are eligible to vote (age 18 or older).
space()
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# Exercise 4 - Given the expression a = 5 * 2 + 3, calculate the value of ‘a’ using operator precedence. 
# Explain the steps in a comment in your code.
space()
a = 5 * 2 + 3
# Because of operator precedence, multiplication is done before addition so the answer will be 13 (5*2=10, 10+3=13)

# Exercise 5 - Implement a program that prompts the user for two numbers and an arithmetic operation (+, -, *, /). 
# Use nested if-else statements to perform the operation and print the result. Handle division by zero appropriately.
space()
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter an arithmetic operation (+, -, *, /): ")
if operation == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif operation == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif operation == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif operation == "/":
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("Error: Cannot divide by zero.")