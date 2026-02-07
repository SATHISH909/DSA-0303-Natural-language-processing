import re
text = "My email is test123@gmail.com and my phone number is 9876543210"
email_pattern = r'\w+@\w+\.\w+'
email = re.search(email_pattern, text)
number_pattern = r'\d+'
numbers = re.findall(number_pattern, text)
print("Email found:", email.group())
print("Numbers found:", numbers)






