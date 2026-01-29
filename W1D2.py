"""Week 1 Day 2 Exercises."""

global task
task = 1
def space():
    global task
    print("\n\n---------------------")
    print(f"Task {task}\n\n")
    task += 1

"""
User Input:
Input Prompt:
Write a program that takes the user's name as input and prints a personalized greeting.
Numeric Input:
Create a program that asks the user to enter two numbers and calculates their sum.
Favorite Color:
Prompt the user to enter their favorite color and display a message acknowledging their choice.
"""

# User Input - Input Prompt
space()
name = input("Enter your name: ")
print(f"Hello, {name}! Welcome!")

# User Input - Numeric Input
space()
ui_num1 = int(input("Enter first number: "))
ui_num2 = int(input("Enter second number: "))
print(f"The sum of {ui_num1} and {ui_num2} is {ui_num1 + ui_num2}.")

# User Input - Favorite Color
space()
color = input("Input your favorite color: ")
print(f"{color}, good choice!")

"""
Output:
Print Multiple Lines:
Write a program that prints a message on one line, and then on the next line, prints a different message.
Formatted Output:
Create a program that prints a sentence with placeholders for the user's name and age.
Repeated Output:
Print the message "Hello" five times using a loop.
"""

# Output - Print Multiple Lines
space()
# Option 1
print("Line 1")
print("Line 2")
print("Line 3")
# Option 2
print("Line 4\nLine 5\nLine 6")

# Output - Formatted Output
space()
user_name = "Jeff"
user_age = 30
print(f"My name is {user_name} and I am {user_age} years old.")

# Output - Repeated Output
space()
for i in range(5):
    print("Hello")

"""
Variables:
Variable Swap:
Swap the values of two variables and print the result.
Variable Concatenation:
Concatenate two strings stored in variables and print the combined string.
Variable Initialization:
Declare a variable to store your age and initialize it with your actual age.
"""

# Variables - Variable Swap
space()
a = 5
b = 10
a, b = b, a
print(f"Value 1: {a}\nValue 2: {b}")

# Variables - Variable Concatenation
space()
string1 = "Hello, "
string2 = "World!"
print(string1 + string2)

# Variables - Variable Initialization
space()
age = 18

"""
Operators:
Arithmetic Operations:
Write a program that takes two numbers as input and performs addition, subtraction, multiplication, and division.
Comparison Operators:
Create a program that compares two numbers and prints whether they are equal or not.
String Concatenation:
Concatenate two strings and print the result.
"""

# Operators - Arithmetic Operations
space()
o_num1 = int(input("Enter first number: "))
o_num2 = int(input("Enter second number: "))
print(f"Add: {o_num1} + {o_num2} = {o_num1 + o_num2}")
print(f"Subtract: {o_num1} - {o_num2} = {o_num1 - o_num2}")
print(f"Multiply: {o_num1} * {o_num2} = {o_num1 * o_num2}")
print(f"Divide: {o_num1} / {o_num2} = {o_num1 / o_num2}")

# Operators - Comparison Operators
space()
compare1 = int(input("Value 1: "))
compare2 = int(input("Value 2: "))
if compare1 == compare2:
    print(f"{compare1} is equal to {compare2}.")
else:
    print(f"{compare1} is not equal to {compare2}.")

# Operators - String Concatenation
space()
print("Hello, " + "World!")

"""
Control Flow:
If-Else Statement:
Write a program that takes a user's age as input and prints whether they are eligible to vote or not.
Nested If Statements:
Implement a program that checks if a number is positive, negative, or zero.
Looping Control Flow:
Use a loop to print the numbers from 1 to 10
"""

# Control Flow - If-Else Statement
space()
cf_age = int(input("Enter your age: "))
if cf_age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

# Control Flow - Nested If Statements
space()
num = int(input("Enter a number: "))
if num > 0:
    print(f"{num} is positive.")
elif num < 0:
    print(f"{num} is negative.")
else:
    print("The number is zero.")

# Control Flow - Looping Control Flow
space()
for i in range(1, 11):
    print(i)