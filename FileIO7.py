with open("smile7.txt", "r") as h:          #with syntax automatically closes the file
    data = h.read()
    print(data)

with open("smile7.txt", "w") as h:
    h.write("new data")