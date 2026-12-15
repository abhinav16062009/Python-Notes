# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(5))

# LEGB Rule

a=10
def greet():
    global a
    a=40
    print(a)

greet()
print(a)

b=10 #global variable
def outer():
    a=10 #enclosing variable
    def inner():
        nonlocal a #local variable
        a=20
        print(a)
    inner()
    print(a)
outer()