# num1 = float(input("Enter a number:"))
# num2 = float(input("Enter another number:"))
# operations = input("Anything from(+, -, *, /): ")
# if operations == '+':
#   print(abs(num1 + num2))
# elif operations == '-':
#   print(abs(num1 - num2))
# elif operations == '*':
#   print(abs(num1 * num2))
# elif operations == '/':
#   print(abs(num1 / num2))
# else:
#   print("Invalid Operation.")

def add(num1, num2):
  return num1 + num2
def sub(num1, num2):
  return num1 - num2
def mul(num1, num2):
  return num1*num2
def div(num1, num2):
  if num2 == 0:
    return "Error: cannot divide with 0"
  return num1/num2
while True:
  num1 = input("Enter a value:")
  if num1 == 'q':
    break
  num1 = float(num1)
  num2 = float((input("Enter b value:")))
  operations = input("Anything from(+, -, *, /): ")
  if operations == '+':
    print(add(num1, num2))
    
  elif operations == '-':
    print(sub(num1, num2))
    
  elif operations == '*':
    print(mul(num1,num2))
    
  elif operations == '/':
    print(div(num1, num2))
    
  else:
    print("Invalid Operation.")






