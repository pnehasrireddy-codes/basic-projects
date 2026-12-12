# def sum(a, b):
#   return a+b
# result = sum(2, 3)
# print(result)

# def add(*args):
#   sum = 0
#   for arg in args:
#     sum += arg
#   print(sum)
# result = add(2,4,6)

# def primenumber(n):
#   if n == 1:
#     print("It is not defined")
#     return
#   for i in range (2,n):
#     if n%i == 0:
#       print(n,"Not a prime number")
#       break
#   else:
#     print("It is a prime number")

# n = int(input("Enter a number: "))
# primenumber(n)

# def reverseofstring(str):
#   rev = ''
#   for ch in str:
#     rev = ch + rev
#   print(rev)
# name = input("Enter a name: ")
# reverseofstring(name)

# def fibonacci(n):
#   if n == 0:
#     return n
#   a, b = 0, 1
#   for _ in range (n):
    
#     c = a + b
#     a, b = b, c
#     print(b)
# n = int(input())
# fibonacci(n)

# from array import *
# import array as arr
# arr.array()

# vals = array('i', [2, 3, 4, 5,6])

# print(vals.buffer_info())
# print(vals.typecode)

# vals.reverse() ## append remove are used
# print(vals)

# print(vals[0]) ## indexing

# for i in range(5):
#   print(vals[i])
# for i in range(len(vals)):
#   print(vals[i])  
# for i in vals:
#   print(i)
# for i in vals:
#   print(i*i)

# from array import *

# arr = array('i', [])
# n = int(input("Enter the  length of a number: "))
# for i in range(n):
#   x = int(input("Enter a value: "))
#   arr.append(x)
# print(arr)

# from array import *
# arr = array('i', [3, 2, 45, 67, 99])
# n = int(input("Enter a number: "))
# k = 0
# for i in arr:
#   if i == n:
#     print(k)
#     break
#   k+=1
# else:
#   print("Not found")
#       ## orr
# print(arr.index(2))


# list1 = [10, 20, 30, 40, 50, 60]
# print(list1.index(10))
# print(list1.index(30))
# print(list1.index(60))

# list1 = [10, 20, 30, 40, 50, 60]
# print(list1[0:3])
# print(list1[-2:])
# print(list1[ : :-1])
# for i in range(0, len(list1), 2):
#   print(list1[i])  

# list1 = [10, 20, 45, 60, 80, 77]
# print(sum(list1))
# sum = 0
# for i in list1:
#   sum += i
# print(sum)
# count = 0
# for i in list1:
#   if i % 2 == 0:
#     count += 1
# print(count)

# lists = []
# for i in range(1, 11):
#   lists.append(i*i)
# print(lists)

# list1 = [10, 20, 30, 40, 50]
# list1.insert(2, 40)
# print(list1)
# list1.pop(1)
# print(list1)
# list1.remove(30)
# print(list1)
# print(max(list1))
# print(min(list1))
# list1.clear()
# print(list1)
# del list1[1]
# print(list1)

# list1 = [10, 20, 20, 30, 55, 30]
# list2 = []
# for i in list1:
#   if list1.count(i) > 1 and i not in list2:
#     list2.append(i)
# print(list2)


# list1 = [10, 20, 20, 30, 55, 30]
# list2 = []
# for i in list1:
#   if list1.count(i) == 1:
#     list2.append(i)
# print(list2)

# list1 = [1, 2, -5, -1, 6, 9]
# list2 = []
# for i in list1:
#   if i >= 0:
#     list2.append(i)
# print(list2)

# s = [1, 2, 3, 4, 5]
# n = int(input("Enter a value: "))
# for i in s:
#   if i == n:
#     print(i,"Present in the list")
#     break
# else:
#   print("Not present in the list")
  
# list1 = [10, 10, 20, 30]
# print(list1.count(10))
# print(list1.index(20))
# list1 = [10, 10, 20, 30]
# list2 = []
# for i in list1:
#   if list1.count(i) > 1 and i not in list2:
#     print(i)
#     list2.append(i)

# list = [1, 2, 3, 4, 2, 4, 4, 4, 5]
# list1 = []
# n = int(input("Enter a value: "))
# count = 0
# for i in list:
#   if n == i and i not in list1:
#     print(list.count(i))
#     list1.append(i)

# list = [1, 2, 3, 4, 6, 10, 5, 7]
# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)  

# list = [1, 2, 3, 4, 6, 10, 5, 7]
# # list.reverse()
# # print(list)
# reverse = []
# for i in list:
#   reverse.insert(0, i)
# print(reverse)

# a = [1, 2, 3, 4, 5, 7, 6]
# is_sorted = True
# for i in range(len(a)-1):
#   if a[i] > a[i+1]:
#     is_sorted = False
#     break
# if is_sorted:
#   print("Sorted list")
# else:
#   print("Not a sorted list")

# list = [1, 2, 55, 66]
# largest = list[0]
# for i in list:
#   if i >= largest:
#     largest = i
# print(largest)


# list = [1, 2, 55, 66]
# smallest = list[0]
# for i in list:
#   if i <= smallest:
#     smallest = i
# print(smallest)

# list =[1, 2, 3, 4]
# total = 0
# for i in list:
#   total += i
# print(total)
# average = total / len(list)
# print(average)

# list = [1, 2, 3, 4, 5]
# second = 0
# largest = list[0]
# for i in list:
#   if i > largest:
#     second = largest
#     largest = i
#   elif i != largest and (second is None or i > second):
#     second = i
# print(second)

from numpy import *
arr = array([1,2,3,4,5,6])
print(arr)




  
    














  