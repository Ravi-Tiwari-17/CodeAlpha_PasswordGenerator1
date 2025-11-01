# CodeAlpha Task 3: Random Password Generator

import string
import random

print("🔐 Welcome to the Random Password Generator!\n")

# Ask user for password length
length = int(input("Enter desired password length: "))

# Define possible characters
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ''.join(random.choice(characters) for i in range(length))

# Display password
print(f"\nYour Secure Password is: {password}")

# Optional: Save password to file
with open("generated_password.txt", "w") as file:
    file.write(f"Generated Password: {password}")

print("\n✅ Password saved to 'generated_password.txt'")
