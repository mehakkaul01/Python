# Check whether a number is positive, negative or zero.

n = int(input("Enter a number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")



# Check whether a number is even or odd.

n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")



# Check whether a person is eligible to vote (age ≥ 18).

    age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")



# Find the largest of three numbers.

a, b, c = map(int, input("Enter three numbers: ").split())
if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)



# Check whether a year is a leap year.
# (Divisible by 4, but century years must be divisible by 400.)

y = int(input("Enter year: "))
if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")



# Check whether a character is a vowel or consonant.

ch = input("Enter a letter: ").lower()
if ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")



# Check whether a number is divisible by both 5 and 11.

n = int(input("Enter a number: "))
if n % 5 == 0 and n % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both")



# Take marks out of 100 and print Pass or Fail (pass mark = 40).

marks = int(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")



# Assign a grade based on marks.
# 90+ → A, 80–89 → B, 70–79 → C, 60–69 → D, 40–59 → E, below 40 → F

m = int(input("Enter marks: "))
if m < 0 or m > 100:
    print("Invalid marks")
elif m >= 90:
    print("Grade A")
elif m >= 80:
    print("Grade B")
elif m >= 70:
    print("Grade C")
elif m >= 60:
    print("Grade D")
elif m >= 40:
    print("Grade E")
else:
    print("Grade F")



# Given three sides, check whether they form a triangle, and if so, whether it is equilateral, isosceles or scalene.

a, b, c = map(int, input("Enter three sides: ").split())
if a + b > c and b + c > a and a + c > b:
    if a == b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Not a valid triangle")



# Find the nature of the roots of a quadratic equation ax² + bx + c = 0.

a, b, c = map(float, input("Enter a, b, c: ").split())
if a == 0:
    print("Not a quadratic equation")
else:
    d = b**2 - 4*a*c
    if d > 0:
        print("Two distinct real roots")
    elif d == 0:
        print("Two equal real roots")
    else:
        print("Complex (imaginary) roots")



# Simple calculator: take two numbers and an operator (+, -, , /, %) and print the result.

a = float(input("First number: "))
b = float(input("Second number: "))
op = input("Operator (+, -, *, /, %): ")

if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
elif op == "%":
    if b != 0:
        print("Result:", a % b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")



# Electricity bill calculation.
# First 100 units: ₹5/unit. Next 100 units (101–200): ₹7/unit. Above 200 units: ₹10/unit.

u = int(input("Enter units consumed: "))
if u <= 100:
    bill = u * 5
elif u <= 200:
    bill = 100 * 5 + (u - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (u - 200) * 10
print("Total bill: ₹", bill)



# Check whether a character is an uppercase letter, lowercase letter, digit or special character (using comparisons, no built-in helpers).

ch = input("Enter a single character: ")
if 'A' <= ch <= 'Z':
    print("Uppercase letter")
elif 'a' <= ch <= 'z':
    print("Lowercase letter")
elif '0' <= ch <= '9':
    print("Digit")
else:
    print("Special character")



# Given the coordinates (x, y) of a point, find where it lies: which quadrant, on an axis, or at the origin.

x, y = map(int, input("Enter x and y: ").split())
if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("On the Y-axis")
elif y == 0:
    print("On the X-axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0 and y < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")
