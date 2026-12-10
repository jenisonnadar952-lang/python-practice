dictionary = {}


marks1 = int(input("enter your marks:"))
marks2 = int(input("enter your marks:"))
marks3 = int(input("enter your marks:"))

dictionary.update({"java" : marks1})
dictionary.update({"python" : marks2})
dictionary.update({"javascript" : marks3})
print(dictionary)