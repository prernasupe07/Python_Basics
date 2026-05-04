#file handling
#file i/o

#open ,read ,write and close a file

f = open("demo.txt","r")
data = f.read(5) #i am
print(data)
f.close()

#'w'-write mode 'x'-create a new file 'a'-append mode
#'r'-read mode 'b'-binary mode(rt) 't'-text mode '+'-read and write mode

#read()-reads the entire file and returns it as a string
#readline()-reads a single line from the file and returns it as a string
#readlines()-reads the entire file and returns it as a list of strings

f = open("demo.txt","r")
line1 = f.readline()
print(line1) #i am leaner

line2 = f.readline()
print(line2) #i am learning python 
f.close()

#writing to a file
f = open("demo.txt","a")
f.write("\ni am learning python")
f.close()

f = open("demo.txt","r+") #overwrite the file
f.write("abc")
print(f.read()) #am learning python
f.close()


f = open("demo.txt","w+") #truncate the file
print(f.read()) 
f.close()

#a+-append and read mode
f = open("demo.txt","a+")
f.write("i am learning python")
f.seek(0) #move the file pointer to the beginning of the file
print(f.read()) #i am learning python
f.close()


#read file with syntax-automaticallly close file
with open("demo.txt","r") as f:
    data = f.read()
    print(data)

with open("demo.txt","w") as f:
    f.write("i am student")

#deleting a file -using os module
# import os
# os.remove("sample.txt")

#practice
with open("practice.txt","w") as f:
    f.write("hi everyone\nwelcome to python programming\nnoe we start i/o \n")
    f.write("file handling is an important topic in python\n")


#replce python word with java
with open("practice.txt","r") as f:
    data = f.read()
new_data = data.replace("python","java")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)

def check():
    word = "handling"
    with open("practice.txt","r") as f:
        data = f.read()
        if(data.find(word) != -1):
             print("word found")
        else:
             print("word not found")
check()
 
with open("numbers.txt","r") as f:
    data = f.read()
    print(data)

    num = ""
    for i in range(len(data)):
       if (data[i] == ","):
            print(num)
            num = ""
       else:
            num += data[i]
    print(num)
    
count = 0
with open("numbers.txt","r") as f:
    data = f.read()
    print(data)

    numbers = data.split(",")
    for num in numbers:
        if (int(num) % 2 == 0):
            count += 1
print("the count of even numbers is", count)
           
