expense = []
while True:
  print("\n1. Add expense")
  print("2. View all expenses ")
  print("3. View total spent")
  print("4. Exit")
  choice = input("Enter your choice: ")

  if choice == '1':
    try:
      amount = float(input("Enter amount: "))
      category = input("Enter category(food, travel, books, etc. ): ")
      description = input("Enter a short note: ")
      expense.append({"amount":amount, "category": category, "description": description})
      print("Expense Added.")
    except ValueError:
      print("Enter a valid number for amount")

  elif choice == '2':
    if len(expense) == 0:
      print("No expenses yet")
    else:
        i = 1
        for ex in expense:
          print(f"{i}. {ex["amount"]} | {ex["category"]} | {ex["description"]}")
          i += 1
      
           

  elif choice == '3':
    total = 0
    for ex in expense:
      total += ex["amount"]
    print("Total spent:", total)

  elif choice == '4':
    break

  else:
    print("Not a valid choice")
    
