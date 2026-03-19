#create a list of numbers and print its length
x = [1,2,3,4,5,6]
print(len(x))

#append an element to the end of a list
x.append(8)
print(x)

#insert an element at a specific position postion in a list
x.insert(2,9)
print(x)

#remove the first occurance of elements in the list
colours =[1,20,40,50,20,45]
colours.remove(20)
print(colours)

# print the sum of all elements in a list
r = [10,20,30,40,50]
sum = 0
for i in r:
    sum = i+sum
print(sum)
