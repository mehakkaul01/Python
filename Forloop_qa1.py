# Write a program that prints all numbers from 1 to 10 using a for loop.

for x in range(1, 11):
    print(x)



# Print all even numbers between 1 and 50.

for x in range(2, 51, 2):
    print(x)



# Take a number N from the user and calculate the sum of numbers from 1 to N.

a = int(input("Enter N: "))
total = 0
for x in range(1, a + 1):
    total += x
print("Sum =", total)



# Take a number from the user and print its multiplication table (up to 10).

a = int(input("Enter a number: "))
for x in range(1, 11):
    print(f"{a} x {x} = {a * x}")



# Find the factorial of a given number using a for loop (e.g., 5! = 120).

a = int(input("Enter a number: "))
fact = 1
for x in range(1, a + 1):
    fact *= x
print("Factorial =", fact)



# Print numbers from 10 down to 1.

for x in range(10, 0, -1):
    print(x)



# Take a string from the user and print each character on a separate line.

text = input("Enter a string: ")
for ch in text:
    print(ch)



# Find the sum of all odd numbers between 1 and 100.

total = 0
for x in range(1, 101, 2):
    total += x
print("Sum of odd numbers =", total) 



# Print a 5x5 pattern of stars using nested for loops:

for x in range(5):
    for j in range(5):
        print("*", end=" ")
    print()



# Print the first 10 numbers of the Fibonacci series (0, 1, 1, 2, 3, 5, ...).

a, b = 0, 1
for x in range(10):
    print(a, end=" ")
    a, b = b, a + b