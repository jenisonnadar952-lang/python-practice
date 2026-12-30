f = open("smile6.txt", "r+")
f.write("abc")
print(f.read())
f.close()

#r+ overwrites at the beginning