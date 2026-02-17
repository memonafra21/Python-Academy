"""
Problem 01: Even or Odd Checker

Difficulty: ⭐ (Easy)

DESCRIPTION:
Write a program that:
1. Takes a number as input from user
2. Checks if it's even or odd
3. Also checks if it's positive, negative, or zero
4. Prints appropriate messages

EXPECTED OUTPUT:
Enter a number: 12
12 is EVEN
12 is POSITIVE

Enter a number: -7
-7 is ODD
-7 is NEGATIVE

Enter a number: 0
0 is EVEN
0 is ZERO

LEARNING OUTCOMES:
- Using if-else statements
- Modulus operator for even/odd check
- Multiple conditions
- Comparison operators
"""

# TODO: Write your code here




# Problem 01: Even or Odd Checker

# Take input from user
number = int(input("Enter a number: "))

# Check Even or Odd
if number % 2 == 0:
    print(number, "is EVEN")
else:
    print(number, "is ODD")

# Check Positive, Negative or Zero
if number > 0:
    print(number, "is POSITIVE")
elif number < 0:
    print(number, "is NEGATIVE")
else:
    print(number, "is ZERO")

# ============== TEST CASES ==============
# Test with: 12 (even, positive)
# Test with: -7 (odd, negative)
# Test with: 0 (even, zero)
# Test with: 15 (odd, positive)

# ============== HINTS (Try solving first!) ==============
# Hint 1: A number is even if number % 2 == 0
# Hint 2: Check if number > 0 (positive), < 0 (negative), or == 0
# Hint 3: You can use separate if-else blocks for even/odd and positive/negative
# Hint 4: Remember: 0 is considered even
