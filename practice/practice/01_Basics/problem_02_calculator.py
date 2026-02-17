"""
Problem 02: Simple Calculator

Difficulty: ⭐⭐ (Easy-Medium)

DESCRIPTION:
Create a simple calculator that:
1. Takes two numbers as input from user
2. Performs all basic operations (add, subtract, multiply, divide, modulus, power)
3. Prints the results in a formatted way

EXPECTED OUTPUT:
Enter first number: 10
Enter second number: 3

Results:
10 + 3 = 13
10 - 3 = 7
10 * 3 = 30
10 / 3 = 3.33
10 % 3 = 1
10 ** 3 = 1000

LEARNING OUTCOMES:
- Taking user input
- Type conversion (string to number)
- All arithmetic operators
- Formatting output with f-strings
"""

# TODO: Write your code here


# Take input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("\nResults:")

# Calculations
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2:.2f}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")



# ============== TEST CASES ==============
# Test with: 10 and 3 (expected output shown above)
# Test with: 20 and 5
# Test with: 7 and 2

# ============== HINTS (Try solving first!) ==============
# Hint 1: Use input() to get user input, but remember it returns a string
# Hint 2: Convert to numbers using int() or float()
# Hint 3: Division result can be formatted as: f"{num1 / num2:.2f}"
# Hint 4: ** is the power operator, % is modulus
