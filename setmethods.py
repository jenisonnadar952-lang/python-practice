collection = set()  #empty set
collection.add(1)
collection.add(2)    #add methods
collection.add(2)
collection.add(3)
collection.add("saketcollege")
collection.add((1, 2, 3))
#collection.add([3, 2, 1])   #unhashable type

collection.remove(3) #remove methods

print(collection)
print(len(collection))


collection1 = {1, 2, 3, 4, 5}
collection1.clear()                    #clear method
print(collection1)
print(len(collection1))



collection2 = {"hello", "saketcollege", "world", "coding", "python"}
print(collection2.pop())
print(collection2.pop())



set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1.union(set2))    #union methods
print(set1)
print(set2)
print(set1.intersection(set2))    #intersection method
