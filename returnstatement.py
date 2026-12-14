#def demo():
#    return "hello"

#message = demo()
#print(message, "Jenison")


def calculate(num1, num2):
    add = num1 + num2
    sub = num1 - num2
    mul = num1 * num2
    div = num1 / num2
    return add, sub, mul, div

a,s,m,d = calculate(5, 7)
print("addition",a)
print("subtraction",s)
print("multiplication",m)
print("division",d)


