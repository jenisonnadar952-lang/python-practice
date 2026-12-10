#break keyword

i =1
while i <= 5:
    if(i == 4):
        break
    print(i)
    i +=1

print("end of the loop")


nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x= 36
i=0
while i < len(nums):
    if(nums[i] == x):
        print("found at index:", i)
        break
    else:
        print("finding...")
    i += 1

print("end of the loop")



#continue keyword


i = 0
while i <=5:
    if(i == 3):
        i +=1
        continue  #skip
    print(i)
    i +=1

#skipping even number

j = 1
while j <=10:
    if(j % 2 == 0):
        j += 1
        continue
    print(j)
    j += 1

    