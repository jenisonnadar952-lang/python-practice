#dict_keys

student1 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(student1.keys())


student2 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(list(student2.keys()))    #type casting into list
print(len(student2))

#dict_values

student3 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(student3.values())

student4 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(list(student4.values()))


#dict_items

student5 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(student5.items())

student6 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
pairs = list(student6.items())
print(pairs[0])
print(pairs[1])

#dict_get

student7 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
print(student7["name"])
print(student7.get("name"))


#print("BEFORE")
#print(student7["name2"])    #error
#print("AFTER")   #it won't print because of error

#print("BEFORE1")
#print(student7.get("name2"))  #it won't show error it show none and continous to run other program smoother
#print("AFTER1")


#dict_update

student8 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
student8.update({"city" : "mumbai"})
print(student8)


student9 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       
        "C++" : 68,

    }
}
new_dict = {"name" : "jones", "city" : "mumbai", "age" : 17}
student9.update(new_dict)
print(student9)