#function in python
#FUNCTION defination
def calculate(a,b): 
    c = a + b
    print(c)
    return c

calculate(20,30)  #function call

calculate(10, 15)
#------------------------------------------------
def calculate(a,b):
    return a + b
result = calculate(20,30)
print(result)


def print_hello():
    print("hello")

print_hello()

print_hello()

#average of three numbers
def cal_avg(a,b,c):
    avg = (a+b+c)/3
    return avg
result = cal_avg(10,20,30)
print(result)

#print lenght of list
list1 = ["delhi","mumbai", 3, 4, 5]
list2 = [1, 2, 3, 4, 5, 6]
def list_length(lst):
    print(len(lst))
    
list_length(list1)
list_length(list2)

#print the element of a list in a single line
def print_list(lst):
    for i in lst:
        print(i, end=" ")
    print() #for new line
list1 = ["delhi","mumbai", 3, 4, 5]
print_list(list1)

#factorial
n = int(input("enter the number"))
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
result = factorial(n)
print(result)

n = int(input("enter the number"))
def converter(usd_val):
    inr_val = usd_val * 82.74
    return inr_val
result = converter(n)
print(result)


#recursion - a function that calls itself is called a recursive function. It is used to solve problems that can be broken down into smaller subproblems of the same type. A recursive function typically has a base case that stops the recursion and a recursive case that continues to call the function until the base case is reached.

def show(n):
    print(n)
    if n > 0:
        show(n-1)
show(5)

def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n-1)
print(fact(5))

#calulate sum of first n natural numbers\
def sum(n):
    if n == 0:
        return 0
    else:
        return n + sum(n-1)
print(sum(5))
