#list
a = list(("apple","banana","orange","keevi"))
print(a)
b = ["strawberry","grapes","greenapple"]
print(b)
print(len(a))
print(type(a))
print(type(b))
print(a[0:2])
print(a[-1])
c = ["orange","apple",1,3.5,"grapes"]
print(c[-1:-4:-1])
print(c[-1:-6:-4])
print(c[0:5:2])
c[0]= "mango"#a[0:2]=["mango","pineapple"]
c[1] = "pineapple"
print(c)

#insert,append,extend,remove
c.append("cherry")
print(c)
c.insert(2,"blueberry")
print(c)

d = [1,2,3,4,5]
c.extend(d)
print(c)

c.remove("cherry")
print(c)
c.pop(3)
del c
print(c)
b.clear()
print(b)

k =[20,"anna","nanda","neeli"]
for i in k:
    print(i)