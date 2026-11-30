# # Challenge 1: Email Cleanup
# A user typed email = " alex@gmail.com ". Clean the input and extract only the valid email ID.

email = " alex@gmail.com "
print(email.strip())



# Challenge 2: HTTPS Verification
# Given url = "https://xyz.com", verify if the website protocol starts with "https".

url = "https://xyz.com"
if url.startswith("https"):
    print("The website is secure")
else:
    print("The website is not secure")



# Challenge 3: Log File Cleanup
# Given log_entry = "[ERROR]===System Crash===", strip away only the trailing = characters from the right.

log_entry = "[ERROR]===System Crash==="
print(log_entry.rstrip("="))



# Challenge 4: File Extension Check
# Given document = "final_report.pdf", check if the file ends with .pdf.

document = "final_report.pdf"
print(document.endswith(".pdf"))



# Challenge 5: Search Case Normalization
# User searches "IPHONE" but DB has "iphone". Convert the search string to match regardless of case.

search = "IPHONE"
print(search.lower())



# Challenge 6: Receipt Price Alignment
# price = "450". Right-justify this price inside a 10-character wide block.

price = "450"
print(price.rjust(10))



# Challenge 7: Profanity / Word Replacement
# msg = "This software has a nasty bug". Replace the word "bug" with "feature".

msg = "This software has a nasty bug"
print(msg.replace("bug", "feature"))



# Challenge 8: Comment Line Detection
# line = "# This is a comment line". Check if the line starts with a comment symbol.

line = "# This is a comment line"
print(line.startswith("#"))



# Challenge 9: Domain Prefix Removal
# domain = "www.google.com". Remove the "www." prefix using a strip-style / removeprefix approach.

domain = "www.google.com"
print(domain.removeprefix("www"))



# Challenge 10: Scoreboard Zero Padding
# score = "75". Pad with leading zeros to 5 digits (00075).

score = "75"
print(score.zfill(5))



# Challenge 11: URL Slug Generation
# title = "blue running shoes". Replace spaces with dashes → "blue-running-shoes".

title = "blue running shoes"
print(title.replace(" ", "-"))



# Challenge 12: API Key Newline Cleanup
# key = "KEY123XYZ\n". Clean so only KEY123XYZ remains.

key = "KEY123XYZ\n"
print(key.rstrip("\n"))



# Challenge 13: Server Name Formatting
# server = "sub-domain-01". Convert the name into uppercase letters.

server = "sub-domain-01"
print(server.upper())



# Challenge 14: Immutability Prediction
# Predict what this prints and explain why username did not change:

# username = "guest123"
# username.upper()
# print(username)

username = "guest123"
username.upper()
print(username)

# Strings are immutable in python, they can't be modified after they are created. Username.upper() returns a new string, but it was not stored, so username stays "guest123".To get GUEST123, we need to store it in a variable. 

username = "guest123"
username = username.upper()
print(username)



# Challenge 15: Spam Filter — Find Word Position
# email_body = "Get rich quick! Click here now!". Check if "Click" exists and get its starting position.

email_body = "Get rich quick! Click here now!"
print("Click" in email_body)
print(email_body.find("Click"))



# Challenge 16: Word Frequency in Document
# paragraph = "Python is great because python code is easy to read". Count lowercase "python".

paragraph = "Python is great because python code is easy to read"
print(paragraph.count("python"))



# Challenge 17: Username Validation
# username = "coder_99". Check if it contains only letters and numbers (no underscore).

username = "coder_99"
print(username.isalnum())



# Challenge 18: Birth Year Validation
# birth_year = "2005". Verify the string consists entirely of numbers before converting to int.

birth_year = "2005"
if birth_year.isdigit():
    print(int(birth_year))
else:
    print("Invalid year")



# Challenge 19: Title Case Formatting
# blog_title = "10 tips for learning python". Capitalize only the first letter of the sentence.

blog_title = "10 tips for learning python"
print(blog_title.capitalize())



# Challenge 20: Shouting Detection
# chat = "HELP ME PLEASE!!". Check if all alphabetical characters are uppercase.

chat = "HELP ME PLEASE!!"
print(chat.isupper())



# Challenge 21: Reverse with Slicing Only
# How do you reverse a string using only slicing?

s = "Python"
print(s[::-1])



# Challenge 22: First Upper Rest Lower
# Convert the first letter of a string to uppercase and the rest to lowercase.

s = "pYTHON"
print(s.capitalize())



# Challenge 23: Total Characters
# Find the total number of characters in a string.

s = "Jaipur"
print(len(s))



# Challenge 24: Count Letter a Without Loop
# Count how many times the letter a appears without using a loop.

s = "banana"
print(s.count("a"))



# Challenge 25: First Three Characters
# Given "Jaipur", extract just the first three characters ("Jai").

city = "Jaipur"
print(city[:3])



# Challenge 26: Ends with ing
# Check if a string ends with ing without a loop.

s = "running"
print(s.endswith("ing"))



# Challenge 27: Spaces to Hyphens
# Replace all spaces in a string with hyphens.

s = "blue running shoes"
print(s.replace(" ", "-"))



# Challenge 28: Digits Only Check
# Check if a string contains only numbers.

s = "12345"
print(s.isdigit())



# Challenge 29: Find Word Python
# Find the starting index of the word Python inside a longer sentence.

sentence = "I love Python programming"
print(sentence.find("Python"))



# Challenge 30: Palindrome with Slicing
# Check if a string is a palindrome using slicing.

s = "madam"
print(s == s[::-1])
