"""
Problem 05: Swap Variables

Difficulty: ⭐⭐ (Easy-Medium)

DESCRIPTION:
Write a program that demonstrates THREE different methods to swap two variables:
1. Using a temporary variable
2. Using arithmetic operations (without temp variable)
3. Using Python's tuple unpacking

Take two numbers as input and show all three swap methods.

EXPECTED OUTPUT:
Enter first number: 5
Enter second number: 10

Before swap: a = 5, b = 10

Method 1 (Using temp variable):
After swap: a = 10, b = 5

Method 2 (Using arithmetic):
After swap: a = 10, b = 5

Method 3 (Using tuple unpacking):
After swap: a = 10, b = 5

LEARNING OUTCOMES:
- Variable manipulation
- Understanding references
- Tuple unpacking
- Algorithmic thinking
"""

# TODO: Write your code here
print("=== Swap Variables Program ===")

# Input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("\nBefore swap: a =", a, ", b =", b)

# Save original values
original_a = a
original_b = b

# ---------------- Method 1 ----------------
print("\nMethod 1 (Using temp variable):")
# Using temporary variable
a = original_a
b = original_b
temp = a
a = b
b = temp
print("After swap: a =", a, ", b =", b)

# ---------------- Method 2 ----------------
print("\nMethod 2 (Using arithmetic):")
# Using arithmetic
a = original_a
b = original_b
a = a + b
b = a - b
a = a - b
print("After swap: a =", a, ", b =", b)

# ---------------- Method 3 ----------------
print("\nMethod 3 (Using tuple unpacking):")
# Using tuple unpacking
a = original_a
b = original_b
a, b = b, a
print("After swap: a =", a, ", b =", b)





# ============== TEST CASES ==============
# Test with: 5 and 10
# Test with: 100 and 200
# Test with: -5 and 15

# ============== HINTS (Try solving first!) ==============
# Hint 1: Method 1: temp = a; a = b; b = temp
# Hint 2: Method 2: a = a + b; b = a - b; a = a - b
# Hint 3: Method 3 (Pythonic way): a, b = b, a
# Hint 4: Reset values between methods: a, b = original_a, original_b
