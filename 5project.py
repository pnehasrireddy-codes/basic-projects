
length = int(input("Enter password length(6 to 50): "))
num = input("Include numbers? (y/n): ")
sym = input("Include symbols? (y/n): ")


import string


pool = string.ascii_lowercase + string.digits + string.ascii_uppercase + string.punctuation


import random
password = ""
for _ in range(int(length)):
  password += random.choice(pool)
print(password)

