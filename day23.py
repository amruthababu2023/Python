#tuple
tup = (1,2,"Hen","peacock")
print(tup)
b = tuple(("Henna",23,45))
print(b)
print(type(tup))
print(len(tup))
print(tup[0])

x = ('a','b','c','d')
y = list(x)
print(y)
y[0] = 'g'
print(y)
x = tuple(y)
print(x)

s = ("yummy",)
print(s)
#packing
p = ("add","substract","multiple")
#unpacking
(a,s,m)= p #(a,s*)= p
print(a)
print(s)
print(m)
