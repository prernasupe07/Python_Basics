# str1 = "this is a string"
# str2 = 'this is another string'
# str3 = """this is a string with'single quotes' inside"""

# print(str3)

#we can write a string in single code double 
# code or triple code. Triple code is used when we
#  want to write a string in multiple lines or when we
#  want to include both single and double quotes in the string.

#concatenation

str1 = "Hello"
str2 = "World"
final_str = str1 + " " + str2
print(final_str)

#length

str1 = "Hello"
print(len(str1))

#Indexing

str = "Hello world"
ch = str[2]
print(ch)
print(str[0])
print(str[-1])

#Slicing- accessing part of the string
str = "Hello world"
print(str[0:5]) #Hello
print(str[6:]) #world [5:len(str)]
print(str[:5]) #Hello [0:5]
print(str[:]) #Hello world [0:len(str)]

print(str[::2]) #Hlool
print(str[1::2]) #el wrd

print(str[-3:-1])


#string functions
str = "Hello world"
print(str.upper()) #HELLO WORLD
print(str.lower()) #hello world
print(str.capitalize()) #Hello world
print(str.title()) #Hello World
print(str.endswith("world")) #True
print(str.startswith("Hello")) #True
print(str.find("o")) #4
print(str.replace("o", "x")) #Hellx wxrld
print(str.split()) #['Hello', 'world']
print(str.strip()) #Hello world
print(str.find('z'))

# name = input("Enter your name: ")
# print("length of your name is: ", len(name))

str = "$$$$$$$Kinncjc"
print(str.count("$"))