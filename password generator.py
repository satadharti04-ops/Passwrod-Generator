import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)

if length >= 12:
    print("Password Strength: Strong")
elif length >= 8:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")