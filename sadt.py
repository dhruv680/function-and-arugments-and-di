 #write a topic to list programs 10 program
#Create a list of 10 numbers and print only even numbers
# numbers = [29,28,14,69,97,15,20,25,30,68]
# for i in numbers:
#     i % 2 == 0
#     print(i)
    
# Find the sum and average of list elements
# numbers = [1,2,3,4,5,6]
# total = sum(numbers)
# Average = total / len (numbers)
# print("sum=",total)
# print("Average =",Average)
     
     
# Reverse a list without using reverse()
# my_list = [1, 2, 3, 4, 5]
# reversed_list = []

# for i in range(len(my_list) - 1, -1, -1):
#     reversed_list.append(my_list[i])

# print(reversed_list)


# Count how many times a value appears in a list
# numbers = [10,20,30,40,50,60]
# print(numbers.count(20))



# Remove duplicate elements from a list
# new_list = [1,2,2,3,4,4,5,5]
# new_list = [2,4]

# for i in new_list:
#     if i not in new_list:
#         new_list.append(i)

# print(new_list)

# Merge two lists and sort them
# list1 = [1,2,3]
# list2 = [4,6,5]
# new_list = list1 + list2
# new_list.sort()
# print(new_list)
 
# Find common elements between two lists
# list1 = [1,2,4,5,6,7,8]
# list2 = [4,5,9,14,23,13]
# for i in list1:
#     if i in list2:        
#         print(i)


# Replace all negative numbers with 0
# numbers = [5, -2, 3, 4, -8, -1, 6]

# for i in range(len(numbers)):
#     if numbers[i] < 0:
#         numbers[i] = 0

# print(numbers)


# Convert a list of strings into uppercase

# words = ["apple","Banana","mango"]
# upper_words = []
# for word in words:
#     upper_words.append(word.upper())
# print(upper_words)


# wirte to topic  TUPLE 
#  Create a tuple and print its length
# my_tuple = (10,20,30,40,50)
# print(len(my_tuple))


# Access first and last element of a tuple
# t = (10,20,30,40,50)
# first = t[0]
# last =  t[-1]
# print("first element:",first)
# print("last element:", last)

# Convert a tuple into a list and modify it
# my_tuple = (1,2,3,4,5)
# my_list = list(my_tuple)
# my_list[1] = 10
# print("tuple:",tuple)
# print("modifed list",my_list)


#Find maximum and minimum value in a tuple
# my_tuple =  (2,6,4,5,8,9)
# print(my_tuple[0])
# print(my_tuple[-1])


# Count occurrences of an element in a tuple
# my_tuple = (10,20,30,40,50,60)
# result = my_tuple.count(10)
# print(result)


# Check whether an element exists in a tuple
# my_tuple =  (10,20,30,40,50)
# num = int(input("Entter a number: "))
# if num in my_tuple:
#     print("element is found")
# else:
#     print("element not found ")


# Reverse a tuple
# t = (10,20,30,40,50,60)
# rev = t[::-1]
# print(rev)


# Convert a list into a tuple
# my_list = [10,20,30,40,50]
# my_tuple = tuple(my_list)
# print(my_tuple)


#Unpack tuple elements into variables
# my_tuple = ("Dhruv",22,"Ahmedabad")
# name,city,age = my_tuple
# print(name)
# print(city)
# print(age)


# 10. Create a tuple of squares of numbers
# t = ()
# for i in range(1,6):
#     t = t + (i*i,)
#     print(t)


# write topic to set in programs
# Create a set and add new elements
# set create
# my_set = {1, 2, 3, 4}
# print("Old Set:",my_set)
# my_set.add(5)
# my_set.add(6)

# print("New Set:", my_set)

# Remove duplicate values from a list using set
# my_list = [10,20,30,40,60,50,60]
# new_list = list(set(my_list))
# print(new_list)

# Find union of two sets
# set1 = {10,20,30,40}
# set2 = {50,60,70,80}
# result = set1.union(set2)
# print(result)

#  Find intersection of two sets
# set1 = {10,30,40,50}
# set2 = {30,40,60,50}
# result = set1.intersection(set2)
# print(result)


# Find difference between two sets
# set1 = {1,2,3,5,4,8}
# set2 = {5,9,10,12,36}
# result = set1 - set2
# print(result)


# Check whether a value exists in a set
# my_set = {10,20,30,40,50,60,70}
# print(40 in my_set)
# print(50 in my_set)


# Remove an element safely using discard()
# fruits = {"apple","mango","banana","charry"}
# fruits.discard("banana")
# print(fruits)

# Find symmetric difference of two sets
# A = {1, 2, 3, 4}
# B = {5, 6, 7, 8}

# result = A.symmetric_difference(B)
# print(result)

# 9. Convert a set into a list
# my_set = {10,20,30,40,50,60}
# my_list = list(my_set)
# print(my_list)

# Create a set of unique characters from a string
# word = "python"
# result = set(word)
# print(result)


# create a topic to dictionary

# Create a dictionary of student names and marks
# student = {
#      "Rahul": 85,
#     "Priya": 90,
#     "Amit": 78,
#     "Neha": 88
# }
# print(student)

# Access value using key

# student = {
#     "name": "Dhruv",
#     "marks": 85,
#     "city": "Surat"
# }

# print(student["name"])
# print(student["marks"])


# Add a new key-value pair

# student = {
#     "name": "Dhruv",
#     "age": 22
# }

# student["city"] = "Surat"
# print(student)


# Update value of an existing key
#  student = {
#     "name": "dhruv",
#     "age": 22
# }

#  student["age"] = 23
#  print(student)


# Print all keys and values
# student = {
#     "name": "Dhruv",
#     "age": 23,
#     "city": "Surat"
# }
# for key in student:
#     print(key, ":", student[key])
# print(student)