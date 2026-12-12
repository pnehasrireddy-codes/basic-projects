students = []
while True:
  print("\n1.Add student")
  print("2.View all students")
  print("3.Find a student")
  print("4.Show topper")
  print("5.Show class average")
  print("6. Exit")
  choice = input("Enter a choice: ")

  if choice == '1':
    try:
      name = input("Enter name:")
      maths = float(input("Enter math marks: "))
      physics = float(input("Enter physics marks: "))
      chemistry = float(input("Enter chemistry marks: "))
      if not (0 <= maths <= 100 and 0 <= physics <= 100 and 0 <= chemistry <= 100):
        print("Marks must be between 0 and 100.")
      else:
        total = maths + physics + chemistry
        students.append({"name": name, "maths": maths, "physics": physics,
                         "chemistry": chemistry, "total": total})
        print("Student added.")
    except ValueError:
      print("Please enter numbers for the marks.")

  elif choice == '2':
    if len(students) == 0:
      print("No students added")
    else:
      i = 1
      for student in students:
        print(f"{i}. {student['name']} | {student['maths']} | {student['physics']} | {student['chemistry']} | Total: {student['total']}")
        i += 1
  
  elif choice == '3':
    pass  

  elif choice == '4':
    pass  

  elif choice == '5':
    pass  

  elif choice == '6':
    break

  else:
    print("Invalid choice.")



