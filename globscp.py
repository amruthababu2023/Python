#globalscope
x = 400
def myfun():
    global x
    x = 500

myfun()
print(x)  