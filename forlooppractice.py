nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
for val in nums:
    print(val)


#first method of solving the practice quesstion

multi = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
x = 36
for num in multi:
    if(num == x):
        print("number x is found")        
        break
    print(num)

else:
    print("number x is not found")



#second method of solving the practice quesstion

multi = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for num in multi:
    if(num == multi[5]):
        print("number x is found")        
        break
    print(num)

else:
    print("number x is not found")



#Third method of solving the practice quesstion

tups = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

j = 36
idx = 0
for sup in tups:
    if(sup == j):
        print("number found at idx", idx)
        idx += 1
                


