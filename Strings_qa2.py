# Take a string as input and print its length.

s = input("Enter a string: ")
print(len(s))



# Print the string in uppercase, lowercase, and title case.

s = input("Enter a string: ")
print(s.upper())
print(s.lower())
print(s.title())



# Print the first and last character of a string.

s = input("Enter a string: ")
print(s[0], s[-1])



# Print the string reversed using slicing.

s = input("Enter a string: ")
print(s[::-1])



# Print the first 3 and last 3 characters of a string.

s = input("Enter a string: ")
print(s[:3], s[-3:])



# Check whether a string starts with "Hello" and ends with "!".


s = input("Enter a string: ")
print(s.startswith("Hello") and s.endswith("!"))



# Remove leading and trailing spaces from a string.

s = input("Enter a string: ")
print(s.strip())



# Replace every space in a string with an underscore.

s = input("Enter a string: ")
print(s.replace(" ", "_"))



# Count how many times the letter "a" appears in a string.

s = input("Enter a string: ")
print(s.count("a"))



# Check whether a substring (e.g. "py") exists inside a string.

s = input("Enter a string: ")
sub = input()
print(sub in s)



# Concatenate two input strings with a space between them.

a = input("Enter a string: ")
b = input("Enter another string: ")
print(a + " " + b)



# Repeat a string 5 times, separated by a hyphen. (Hint: think about * and +.)

s = input("Enter a string: ")
print("-".join([s] * 5))
