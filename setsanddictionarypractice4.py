values = {9, 9.25, 8, 8.0}
print(values)     #just for an idea to see what happens

values1 = {9, "9.0"}
print(values1)       #first possible solution

values2 = {
    ("float", 9.0),
    ("int", 9)           #second possible solution
}
print(values2)