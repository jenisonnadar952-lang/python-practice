#recursive function
def show(n):
    if n == 0:   #Base case gives an idea to function to where to stop
        return      
    print(n)        #recurrsion is loop where function calls itself
    show(n-1)
    print("END")

show(5)

def fact(a):
    if(a == 1 or a == 0):
        return 1
    return fact(a-1) * a

print(fact(6))
