x = lambda  a: a+10
print(x(5))

y = lambda a,b :a*b
print(y(5,6))

def myfunc(n):
    return lambda x:x*n
x = myfunc(4)
print(x(5))