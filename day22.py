#copy
list1 = ["apple","orange","pineapple","kiwi"]
list2= list1.copy()
print(list1)
#list method
list3 = list(list1)
print(list1)

#sort
a =[20,50,30,10,5]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
#for loop copy
for i in list1:
    h=[i]
    print(h)
#join,extend
x =[1,2,4,5,6]
y = ["anu","manu"]
z = x + y
print(z)
x.extend(y)
print(x)