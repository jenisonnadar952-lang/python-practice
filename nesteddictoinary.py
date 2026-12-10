student = {
    "name": "jenison",
    "subjects": ["python", "java", "C++"],
}
print(student)


student1 = {
    "name": "jenison",
    "subjects": {
        "python" : 78,
        "java" : 88,       #Nested dictionary
        "C++" : 68,

    }
}
print(student1)
print(student1["subjects"])
print(student1["subjects"] ["python"])