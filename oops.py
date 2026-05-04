#opps in python
#creating a class
class Student:
    name = "john"
s1 = Student()
print(s1.name)

s2 = Student() #creating another object of student class
print(s2.name)


class Car:
    color = "red"
    model = "sedan"
car1 = Car()
print(car1.color)
print(car1.model)

#__init__ function-when we excute si = Student() then init function will automatically execute
class Student:
    def __init__(self):   #self is a reference variable that refers to the current object of the class
        print("this is init function")
s1 = Student() #creating an object of student class



class Student:
    def __init__(self,fullname):
        self.name = fullname
        print("this is init function")
s1 = Student("john")
print(s1.name)


s2 = Student("alice")
print(s2.name)


class Student:
    def __init__(self,name,marks):
        self.name =  name
        self.marks = marks
        print("this is init function")
s1 = Student("john",85)
print(s1.name)

s2 = Student("alice",90)
print(s2.marks)


class Student:
    #default constructor
    def __init__(self):
       pass

       #parameterized constructor
    def __init__(self,name,marks):
        self.name =  name
        self.marks = marks
        print("this is init function")


s1 = Student("john",85)
print(s1.name)

s2 = Student("alice",90)
print(s2.marks)


#class and instance attributes

class Student:
    college = "abc college" #class attribute
    def __init__(self,name,marks):
        self.name =  name #instance attribute
        self.marks = marks #instance attribute
        print("this is init function")

s1 = Student("john",85)
print(s1.name,s1.marks)

s2 = Student("alice",90)
print(s2.name,s2.marks)

print(Student.college) #accessing class attribute using class name


class Student:
    college = "abc college" #class attribute
    name = "Ganesh"
    def __init__(self,name,marks):
        self.name =  name #instance attribute
        self.marks = marks #instance attribute
        print("this is init function")

s1 = Student("john",95)   #op isjohn obj atrr > class atrr
print(s1.name)

#methods
class Student:
    college = "abc college" #class attribute
    def __init__(self,name,marks):
        self.name =  name #instance attribute
        self.marks = marks #instance attribute
       

    def welcome(self):
        print("welcome to python programming",self.name)

    def get_marks(self):
        return self.marks

s1 = Student("prerna",99)
s1.welcome()
print(s1.get_marks())


class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi",self.name,"your avg is",sum/3)

s1 = Student("prerna",[85,90,95])
s1.get_avg()

s1.name = "pawan"
s1.get_avg()


#static method -methods that dont use the self paratmeter 
class Student:
    def __init__(self,name,marks):
        self.name= name
        self.marks = marks

    @staticmethod  #decorator
    def hello():
        print("hello everyone")

s1 = Student("prerna",99)
print(s1.name)
s1.hello()


#abstarction -hiding the implementation details and showing only the functionality to the user
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.cutch = True
        self.acc = True
        print("car started")

c1 = Car()
c1.start()


#practrice
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    def debit(self,amt):
        if self.balance >= amt:
            self.balance -= amt
            print("debit successful",amt)
            print("current balance",self.get_balance())
        else:
            print("insufficient balance")

    def credit(self,amt):
        self.balance += amt
        print("credit successful",amt)
        print("current balance",self.get_balance())

    def get_balance(self):
        return self.balance

a1 = Account(10000,"1234567890")
a1.debit(1000)
a1.credit(500)


