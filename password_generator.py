import secrets
import string
import random

print("~~~ Random Password Generator ~~~")

# Keep asking until the user enters a valid length
while True:
    try:
        length = int(input("Enter password length (minimum 4): "))
        if length >= 4:
            break
        print("Too short! Please enter 4 or more.")
    except ValueError:
        print("Please enter a valid number.")

# Character sets from Python's built-in module
letters = string.ascii_letters   # a-z and A-Z
digits = string.digits           # 0-9
symbols = string.punctuation     # !@#$%^&* etc.
all_characters = letters + digits + symbols

# Pick one of each type first, so that password always has a mix
password = [
    secrets.choice(letters),
    secrets.choice(digits),
    secrets.choice(symbols),
]

# Fill the remaining length with random characters
for _ in range(length - 3):
    password.append(secrets.choice(all_characters))

# Shuffle so the first three characters aren't predictable
random.shuffle(password)

# Join the list into one stringR
final_password = "".join(password)

print("Your generated password:", final_password)


