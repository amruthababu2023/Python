def newfun():
    x = 300
    print(x)
def innfun():
    print(x)

innerfun()
  

newfun()  


#globalscope
x = 500
def myfun():
    print(x)

myfun()
print(x)  