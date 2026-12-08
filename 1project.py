import random
secret_number = random.randint(1, 100)
attempt = 0
while attempt <= 7:
  number = int(input("Enter your guess: "))
  attempt += 1
  if number > secret_number:
    print("Too high! Guess a lower number")
  elif number < secret_number:
    print("Too low! Guess a higher number")
  else:
    print("Congratulations! You guessed correctly")
    break
  