"""
Problem 03: Area Calculator

Difficulty: ⭐⭐ (Easy-Medium)

DESCRIPTION:
Write a program that calculates areas of different shapes:
1. Rectangle (length × width)
2. Circle (π × radius²)
3. Triangle (½ × base × height)

Take appropriate inputs from user and display results with 2 decimal places.

EXPECTED OUTPUT:
=== Area Calculator ===
Enter rectangle length: 5
Enter rectangle width: 3
Rectangle Area: 15.00

Enter circle radius: 7
Circle Area: 153.94

Enter triangle base: 6
Enter triangle height: 4
Triangle Area: 12.00

LEARNING OUTCOMES:
- Multiple input operations
- Mathematical calculations
- Using constants (π)
- Number formatting
"""

# TODO: Write your code here
# Hint: You can use 3.14159 for π or import math and use math.pi


print("=== Area Calculator ===")

# Constant value of PI
PI = 3.14159

# -------- Rectangle --------
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))

rectangle_area = length * width
print(f"Rectangle Area: {rectangle_area:.2f}")

print() 

# -------- Circle --------
radius = float(input("Enter circle radius: "))

circle_area = PI * radius * radius
print(f"Circle Area: {circle_area:.2f}")

print()  

# -------- Triangle --------
base = float(input("Enter triangle base: "))
height = float(input("Enter triangle height: "))

triangle_area = 0.5 * base * height
print(f"Triangle Area: {triangle_area:.2f}")



# ============== TEST CASES ==============
# Test with: rectangle(5,3), circle(7), triangle(6,4)
# Test with: rectangle(10,2), circle(3), triangle(8,5)

# ============== HINTS (Try solving first!) ==============
# Hint 1: Define π as a constant at the top: PI = 3.14159
# Hint 2: Or import math module: import math; then use math.pi
# Hint 3: Format to 2 decimals: f"{area:.2f}"
# Hint 4: Triangle area = 0.5 * base * height
