#List
from numpy import sort


marks = [90, 80, 70, 60]
print(marks)
print(type(marks))

print(marks[0]) #90
print(marks[1]) #80

print(len(marks)) #4

student = ["prerna", 21, "female"]
print(student)

#mutable
str = ["neha",99,"delhi", 3.14, True]
print(str[0])
str[0] = "arjun"
print(str)

#list slicing
marks = [90, 80, 70, 60]
print(marks[0:2]) #[90, 80]
print(marks[2:]) #[70, 60]
print(marks[:3]) #[90, 80, 70]  
print(marks[:]) #[90, 80, 70, 60]
print(marks[::2]) #[90, 70]
print(marks[1::2]) #[80, 60]
print(marks[-3:-1]) #[80, 70]

print(marks[1:])

#list methods
list1 = [1, 3, 2]
list1.append(4)
print(list1) #add at the end of the list

list1.sort()
print(list1) 

list1.reverse()
print(list1)



#************************************************

list3 = ["banana", "apple", "orange"]
print(list3.sort())
list3.reverse()
print(list3)
list3.sort()
print(list3)

#insert

abc = [2,1,3]
abc.insert(1, 4)
print(abc) #[2, 4, 1, 3]

#remove
abc.remove(1)
print(abc) #[2, 4, 3]

#pop
abc.pop(0)
print(abc) #[4, 3]

#Tuples -immutable

tuple1 = (6,2,1)
print(type(tuple1))
print(tuple1[0]) #6

tuple1 = (6)
print(type(tuple1)) #int

tuple1 = (6,)
print(type(tuple1)) #tuple

#tuple methods
tuple1 = (6,2,1)
print(tuple1.count(2)) #1
print(tuple1.index(1)) #2   

#question

mov1 = input("Enter first movie name: ")
mov2 = input("Enter second movie name: ")
mov3 = input("Enter third movie name: ")
movies = (mov1, mov2, mov3)
print(movies)

#palindrome
str = input("Enter a string: ")
if str == str[::-1]:
    print("Palindrome") 
else:
    print("Not a palindrome")


list1 = [1, 2, 1]


copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 ==list1):
    print("Palindrome")
else:
    print("Not a palindrome")

#count
grade = ("A", "B", "A", "C", "B", "A")
print(grade.count("A")) #3

#sort tuple
grade = ["A", "B", "A", "C", "B", "A"]
grade.sort()
print(grade) #['A', 'A', 'A', 'B', 'B', 'C']
