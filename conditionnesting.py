age = int(input("enter your age:"))

if(age >= 18):
    if(age >=80):
        print("cannot drive")   #nesting, nesting allows to write condition within a condition
    else:
        print("can drive")

else:
    print("cannot drive")