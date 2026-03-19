s = {"apple",1,2,"s"}
k = set((1,2,'f'))
print(s)
print(k)
for  i in s:
    print(i)

#TO ADD AN  ITEM INTO THE SET
set1 = {"apple",'orange',"grapes",24,67}
set2 = {'x','y','z',2,6}
set1.add("keevi")
print(set1)
#To add items from another set into the current set, use the update() method.
set1.update(set2)
print(set1)
#remove,discard,pop
set3 = {"apple","green",40,'mango',8,90}
set3.remove("apple")
print(set3)
set3.discard("green")
t = set3.pop()
print(t)
set3.clear()
print(set3)
#del set3
#print(set3)
#join the set (union ,update,
x = {1,5,"anu","maya","unni"}
y = {"kavya","diya",6,7,8}
z = {4,6,7}
x.union(y)
print(y)
x.union(y,z)
print(x)
print(x|y|z)
print(x)
#intersection &
name = {"jo","kallu","henna"}
nick = {"thulasi","diya","pathu","kallu"}
name.intersection(nick)
print("name")
name &= nick
print(name)
#differece
nam = name.difference(nick)
print(nam)