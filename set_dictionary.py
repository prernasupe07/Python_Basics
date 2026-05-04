#Dictionary-mutable-no index-key value pair
info ={
    "key1": "value1",
    "name": "prerna",
    "age": 21,
    "is_student": True,
    "subjects": ["math", "science", "english"]
}

print(info)
print(type(info))
print(info["name"]) #prerna

info["name"] = "arjun"
info["surname"] = "sharma"
print(info) #{'key1': 'value1', 'name': 'arjun', 'age': 21, 'is_student': True, 'subjects': ['math', 'science', 'english']}

null_dict = {}
print(null_dict) #{}

#NESTED DICTIONARY
student = {
    "name": "prerna",
    "age": 21,
    "subjects": ["math", "science", "english"],
    "marks": {
        "math": 90,
        "science": 80,
        "english": 70
    }
}
print(student)
print(student["marks"]["math"]) #90
print(student["marks"])

#dic methods
print(student.keys()) #dict_keys(['name', 'age', 'subjects', 'marks'])

print(student.values()) #dict_values(['prerna', 21, ['math', 'science', 'english'], {'math': 90, 'science': 80, 'english': 70}])

print(student.items()) #dict_items([('name', 'prerna'), ('age', 21), ('subjects', ['math', 'science', 'english']), ('marks', {'math': 90, 'science': 80, 'english': 70})])

print(student.get("name")) #prerna

# print(student["name2"])#KeyError: 'name2'
print(student.get("name2")) #None

#update

student.update({"city": "delhi"})
print(student) #{'name': 'prerna', 'age': 21, 'subjects': ['math', 'science', 'english'], 'marks': {'math': 90, 'science': 80, 'english': 70}, 'city': 'delhi'}

#set in python-unorderded collection -unique-immutable-we cannot store list and dic in set
my_set = {1, 2, 3, 4, 5}
print(my_set)

collection = {1,2, 2, 3, 4}

print(collection) #{1, 2, 3, 4}
print(type(collection)) #<class 'set'>
print(len(collection)) #4

collection.add(5)
print(collection) #{1, 2, 3, 4, 5}

#set methods  sets are mutable but element of set are immutable
set = {1, 2, 3, 4, 5}

set.add(6)
print(set) #{1, 2, 3, 4, 5, 6}

set.remove(3)
print(set) #{1, 2, 4, 5, 6}

set.pop() #random removes and returns an arbitrary element from the set
print(set) #{2, 4, 5, 6}

set.clear() #removes all elements from the set
print(set) #set()

#union-combine bothe set values and return new set removing duplicates
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print(union_set) #{1, 2, 3, 4, 5}

#intersection-returns a new set containing only the common elements between the two sets

set1 = {1, 2, 3}
set2 = {3, 4, 5}
intersection_set = set1.intersection(set2)
print(intersection_set) #{3}


#practice
dictionary = {
    "cat" : "a small domesticated carnivorous mammal",
    "table" : ["application", "furniture"],
}
print(dictionary["cat"]) #a small domesticated carnivorous mammal
print(dictionary["table"]) #['application', 'furniture']


set = {"python", "java", "c++" , "python", "java", "c++",
       "javascript","python", "java", "c++"}
print(set) #{'python', 'c++', 'javascript', 'java'}

marks = {}

x = int(input("enter marks math"))
marks.update({"math": x})

x = int(input("enter marks phy"))
marks.update({"phy": x})

x = int(input("enter marks english"))
marks.update({"english": x})

x = int(input("enter marks c++"))
marks.update({"c++": x})

print(marks)


values = {9,9.0}
print(values) #{9}

values = {"float": 9.0, "int": 9}
print(values) #{'float': 9.0, 'int': 9}