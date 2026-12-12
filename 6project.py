import random
choose = input("Choose any of this(Rock/Scissor/Paper): ").lower().strip()
choices = ("rock","scissor","paper")
computer_choice = random.choice(choices)
print("Computer chooses:",computer_choice)
if choose not in choices:
  print("Invalid choice")
elif choose == computer_choice :
  print("It's a tie")
elif ((choose=="paper") and (computer_choice=="rock")) or ((choose=="rock") and (computer_choice=="scissor")) or ((choose=="scissor") and (computer_choice=="paper")):
  print("Congratulations!! You won the game.")
else:
  print("You lost")

