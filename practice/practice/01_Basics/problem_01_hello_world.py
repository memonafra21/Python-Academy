"""
Problem 01: Hello World and Basic Output

Difficulty: ⭐ (Easy)

DESCRIPTION:
Write a program that:
1. Prints your name
2. Prints your age
3. Prints your favorite programming language
4. Use f-strings to print a complete sentence combining all three

EXPECTED OUTPUT:
Name: John
Age: 20
Favorite Language: Python
My name is John, I am 20 years old, and I love Python!

LEARNING OUTCOMES:
- Using print() function
- String formatting with f-strings
- Basic variable assignment
"""

# TODO: Write your code here

# Variables
name = "Memon Afra"
age = 20
language = "Python"

# Basic output
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Favorite Language: {language}")

# Combined sentence using f-string
print(f"My name is {name}, I am {age} years old, and I love {language}!")  
# name 




# ============== TEST CASES ==============
# Run your program and verify the output matches the expected format

# ============== HINTS (Try solving first!) ==============
# Hint 1: Create three variables to store name, age, and language
# Hint 2: Use f-strings: f"My name is {name}"
# Hint 3: f-strings are written as f"text {variable} text"
