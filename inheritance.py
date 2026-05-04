 #del keyword-use to selete objeect properties or object itself
# class Student:
#     def __init__(self,name,marks):
#         self.name =  name
#         self.marks = marks
#         print("this is init function")
# s1 = Student("john",85)
# print(s1.name,s1.marks)
# del s1.marks #deleting marks property of s1 object
# print(s1.marks)

# del s1

#private attribute and methods
class Account:
    def __init__(self,acc_no,password):
        self.acc_no = acc_no #private attribute
        self.__password = password #private attribute

    def reset_pass(self):
        print(self.__password)

a1 = Account("12345","pass123")
print(a1.acc_no) #error because __acc_no is private attribute
print(a1.reset_pass()) #accessing private attribute through public method

#inheritance

class Car:
    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stopped")

class Audi(Car):
    def __init__(self,name):
        self.name = name

ai = Audi("audi a4")
print(ai.name)
print(ai.start())

#multiple inheritance
class A:
    def method_a(self):
        print("method a")
class B:
    def method_b(self):
        print("method b")

class C(A,B):
    def method_c(self):
        print("method c")
c1 = C()
c1.method_a()
c1.method_b()
c1.method_c()   

#multilevel inheritance
class A:
    def method_a(self):
        print("method a")

class B(A):
    def method_b(self):
        print("method b")

class C(B):
    def method_c(self):
        print("method c")

c1 = C()
c1.method_a()
c1.method_b()
c1.method_c()

#super keyword - used to call the parent class method from child class
class A:
    def method_a(self):
        print("method a")
class B(A):
    def method_a(self):
        print("method a from class B")
        super().method_a() #calling method_a of class A
b1 = B()
b1.method_a()

