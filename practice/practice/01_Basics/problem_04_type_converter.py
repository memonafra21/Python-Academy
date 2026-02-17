"""
Problem 04: Type Converter

Difficulty: ⭐⭐ (Easy-Medium)

DESCRIPTION:
Create a program that demonstrates type conversions:
1. Convert an integer to float, string, and boolean
2. Convert a float to int and string
3. Convert a string number to int and float
4. Show the type of each variable using type()

EXPECTED OUTPUT:
Original integer: 42
  As float: 42.0 (type: <class 'float'>)
  As string: 42 (type: <class 'str'>)
  As boolean: True (type: <class 'bool'>)

Original float: 3.14
  As integer: 3 (type: <class 'int'>)
  As string: 3.14 (type: <class 'str'>)

Original string: "123"
  As integer: 123 (type: <class 'int'>)
  As float: 123.0 (type: <class 'float'>)

LEARNING OUTCOMES:
- Type conversion functions
- Understanding data types
- Using type() function
- Type checking
"""

# TODO: Write your code here



print("=== Type Converter Program ===")

# -------- Integer --------
num = 42
print("\nOriginal integer:", num)

num_float = float(num)
print(f"  As float: {num_float} (type: {type(num_float)})")

num_str = str(num)
print(f"  As string: {num_str} (type: {type(num_str)})")

num_bool = bool(num)
print(f"  As boolean: {num_bool} (type: {type(num_bool)})")


# -------- Float --------
num2 = 3.14
print("\nOriginal float:", num2)

num2_int = int(num2)
print(f"  As integer: {num2_int} (type: {type(num2_int)})")

num2_str = str(num2)
print(f"  As string: {num2_str} (type: {type(num2_str)})")


# -------- String --------
num3 = "123"
print('\nOriginal string: "123"')

num3_int = int(num3)
print(f"  As integer: {num3_int} (type: {type(num3_int)})")

num3_float = float(num3)
print(f"  As float: {num3_float} (type: {type(num3_float)})")


# ============== TEST CASES ==============
# Use the values shown in expected output
# Try with different numbers

# ============== HINTS (Try solving first!) ==============
# Hint 1: Use int(), float(), str(), bool() for conversions
# Hint 2: Get type using: type(variable)
# Hint 3: Any non-zero number converts to True in boolean
# Hint 4: Print with: f"{value} (type: {type(value)})"
