"""
Problem 02: Grade Calculator

Difficulty: ⭐⭐ (Easy-Medium)

DESCRIPTION:
Create a grading system that:
1. Takes marks (0-100) as input
2. Calculates grade based on:
   - 90-100: A+ (Excellent)
   - 80-89: A (Very Good)
   - 70-79: B (Good)
   - 60-69: C (Average)
   - 50-59: D (Below Average)
   - Below 50: F (Fail)
3. Also validates input (marks should be 0-100)

EXPECTED OUTPUT:
Enter marks: 95
Grade: A+
Performance: Excellent

Enter marks: 72
Grade: B
Performance: Good

Enter marks: 45
Grade: F
Performance: Fail

Enter marks: 105
Invalid marks! Please enter marks between 0 and 100.

LEARNING OUTCOMES:
- Using elif chains
- Range checking
- Input validation
- Logical operators
"""

# TODO: Write your code here

marks = int(input("enter marks"))

if marks >=90:
   print("Grade:A+")
   print("performance:Excellent")

elif marks >=80:
   print("Grade :A")
   print("performance:very good")

elif marks >=70:
   print("grade:B")
   print("performance : good")         

elif marks >=60:
   print("grade:C")
   print("performance : average")

elif marks >=50:           
      print("Grade:D")
      print("performance:Below Average")

else:
      print("Grade:F")
      print("performance:Fail")

# ============== TEST CASES ==============
# Test with: 95 (A+)
# Test with: 72 (B)
# Test with: 45 (F)
# Test with: 105 (Invalid)
# Test with: -5 (Invalid)

# ============== HINTS (Try solving first!) ==============
# Hint 1: First check if 0 <= marks <= 100
# Hint 2: Use elif for multiple conditions:
#         if marks >= 90:
#         elif marks >= 80:
#         elif marks >= 70: ...
# Hint 3: Order matters! Check from highest to lowest
