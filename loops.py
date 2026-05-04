#loops in python-two loop for and while

#while loops
i = 1
while i <= 5:
    print("hello")
    i += 1

print(i) #6

#print number from 10 to 1
i = 10
while i >= 1:
    print(i)
    i -= 1
print("done")

#print number from 1 to 100
i = 1
while i >=100:
    print(i)
    i += 1

#print number from 100 to 1
i = 100
while i >= 1:
    print(i)
    i -= 1  

#print the multiplication table of number n
n = int(input("enter the number"))
i = 1
while i <= 10:
    print(n,"x",i,"=",n*i)
    i += 1

#print the element of the following list using loop
list1 = [1, 2, 3, 4, 5]
i = 1
while i <= len(list1):
    print(list1[i-1])
    i += 1

#serach for a number x in this tuple using loop
tuple1 = (1, 2, 3, 4, 5)
x = int(input("enter the number to search"))
i = 0
while i < len(tuple1):
    if (tuple1[i] == x):
        print("found",i)
    else:
        print("finding..")
    i += 1

#break -used to terminate the loop when a certain condition is met

i = 1
while i <= 10:
    print(i)
    if i == 5 :
        break
    i += 1


print("end of the looped") 

#continue -used to skip the current iteration of the loop and move to the next iteration

i = 1
while i <= 10:
    if i == 5 :
        i += 1
        continue #SKIP THE CURRENT ITERATION
    print(i)
    i += 1

i = 1
while i <= 10:
    if i % 2 == 0:
        i += 1
        continue #SKIP THE CURRENT ITERATION
    print(i)
    i += 1

#for loop
list = [1, 2, 3, 4, 5]

for val in list:
    print(val)
else:
    print("done")

#print the element of the following list using loop
list1 = [1, 2, 3, 4, 5]
for el in list1:
    print(el)

#search for a number x in this tuple using loop
tuple1 = (1, 2, 3, 4, 5)
x = int(input("enter the number to search"))
for el in tuple1:
    if el == x:
        print("found" , el)
    else:
        print("finding..")


#range function-range funtion return a sequence of numbers starting from 0 by default and increments by 1 (by default) and ends at a specified number
for i in range(5): #stop
    print(i) #0 1 2 3 4

for i in range(1, 6): #start, stop
    print(i) #1 2 3 4 5

for i in range(1, 10, 2): #start, stop, step
    print(i) #1 3 5 7 9

#from 100 to 1
for i in range(100, 0 ,-1):
    print(i)

n = int(input("enter the number"))
for i in range(1, 11):
    print(n,"x",i,"=",n*i)

#pass-is a null statement in python. It is used as a placeholder for future code. When the pass statement is executed, nothing happens, but it can be used to indicate that the code is intentionally left blank.
for i in range(5):
    pass
print("this is a placeholder for future code")

#find the sum of first n number using while
n1 = 5
sum = 0
i = 1
while i <= n1:
    sum += i
    i += 1
print("the sum of first", n1, "number is", sum)




n = 5
sum = 0
for i in range(1, n+1):
    sum += i
print("the sum of first", n, "number is", sum)


#factorial of a number n using while loop
n = int(input("enter the number"))
factorial = 1
i = 1
while i <= n:
    factorial *= i
    i += 1
print("the factorial of", n, "is", factorial)

#for lopp
n = int(input("enter the number"))
factorial = 1
for i in range(1, n+1):
    factorial *= i
print("the factorial of", n, "is", factorial)
