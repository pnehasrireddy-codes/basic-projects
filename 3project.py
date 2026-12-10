# tasks =[]
# while True:
#   print("1. Add task")
#   print("2. View task")
#   print("3. Remove task")
#   print("4. Exit")
#   choice = input("Enter your choice:")

#   if choice == '1':
#     task = input("Enter a task!:")
#     tasks.append(task)
#     print("Task Added")

#   elif choice == '2':
#     if len(tasks) == 0:
#       print("Invalid task")
#     else:
#       i = 1
#       for task in tasks:
#         print(f"{i}. {task}")
#         i += 1
#   elif choice == '3':
#     if len(tasks) == 0:
#       print("No task to remove")
#     else:
#       try:
#         task_number = int(input("Enter a task number:"))
#         if 1 <= task_number <= len(tasks):
#             removed=tasks.pop(task_number-1)
#             print(removed)
#         else:
#             print("Invalid task")
#       except ValueError:
#         print("Please enter only number.")

#   elif choice == '4':
#     print("Good Bye!")
#     break

#   else:
#     print("Invalid choice")      

tasks = []
while True:
  print("1. Add task")
  print("2. View task")
  print("3. Remove task")
  print("4. Exit task") 
  choice = input("Enter your choice: ")

  if choice == '1':
    task = input("Enter a task: ")
    tasks.append(task)
    print("Task Added!")

  elif choice == '2':
    if len(tasks) == 0:
      print("Invalid task")
    else:
      i = 1
      for task in tasks:
        print(f"{i}. {task}")
        i += 1

  elif choice == '3':
    if len(tasks) == 0:
      print("Invalid task")
    else:
      try:
        task_number = int(input("Enter a task number: "))
        if 1 <= task_number <= len(tasks):
          removed = tasks.pop(task_number-1)
          print("Remooved", removed)
        else:
          print("Invalid task")
      except ValueError:
        print("Enter task number only!")

  elif choice == '4':
    print("Good Bye!")
    break

  else:
    print("Invalid choice!")
        



  
