#conditional statment

#if statement
age = 21
if age >=18:
    print("you can vote, you are 18 now")


# if-else statement
age = 21
if age >=18:
    print("you can vote")
else:
    print("you cannot vote")

# if-elif-else statement
marks = input("Enter your marks: ")
marks = int(marks)
if marks >= 90:
    print("you got A grade")
elif marks >= 80:
    print("you got B grade")
elif marks >= 40:
    print("you got C grade")
else:
    print("Failed!")

#nesting 
age = 21
if age >= 18:
   if age >=80:
       print("you cannot drive")
   else:
       print("you can drive")
else:
    print("you cannot drive")
       

# odd or even
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even number")
else:
    print("odd number")

#grestest number
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
if num1 >= num2 and num1 >= num3:
    print("num1 is greatest")
elif num2 >= num1 and num2 >= num3:
    print("num2 is greatest")
else:
    print("num3 is greatest")

#multiple of 7 or not
num = int(input("Enter a number: ")) 
if num % 7 == 0:
    print("Multiple of 7")
else:
    print("Not a multiple of 7")
