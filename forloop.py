nums = [1, 2, 3, 4, 5]
for val in nums:
    print(val)

veggies = ["potato", "tomato", "cauliflower", "pumpkin", "onion"]
for veg in veggies:
    print(veg)

tup = (1, 2, 3, 4, 5, 6, 7, 8, 9,)
for num in tup:
    print(num)

str = "saketcollege"
for char in str:
    if(char == 'o'):
        print("'o' FOUND")
        break
    print(char)
else:
    print("END")