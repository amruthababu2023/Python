last = {1, 2, 3, 5, 7}
tupe = (3, 4, 5, 7)

m = set(tupe)  
print(last.intersection(m))
#q6
set1 = {1, 2, 3}
set2 = {"A", "B", "C"}
# Compute Cartesian product using loops
product = {(x, y) for x in set1 for y in set2}
print("Cartesian Product:", product)
#q14
p = (20, 30, 40, 50)  # Original tuple
new = list(p)  # Convert tuple to list
new.sort()  # Sort the list
print(new)  # Print the sorted list
new = tuple(new)  # Convert the sorted list back to a tuple
print(new)  # Print the final sorted tuple
#q12
set3 = {1,2,3,4,5,6}
set3.add(10)
print(set3)
#q11
x= {4,8,"apple","orange","blue"}
y = {"apple","orange",9,6,}
last =x.symmetric_difference(y)
print(last)
#q1
a = (1,3,4,5,6)
print(a[1])
#q2
c = {5,8,9,2}
b = {7,8,9,3,4}
print(c.union(b))
#q3
# Creating a tuple of strings
tup = ("red", "blue", "yellow")

# Converting the tuple into a set
x = set(tup)

# Printing the set
print(x)
#q5
numbers = {10, 20, 30, 40, 50}
check = int(input("Enter a number to check: "))
if check in numbers:
    print(f"{check} is in the set.")
else:
    print(f"{check} is not in the set.")   
#q7
set1 = {2,"apple","grapes","blue"}
set2 = {"blue","red","yellow"}
print(set1.difference(set2))
#q8
print(set1 & set2)
#q9
t1 = (2,3,4,6)
t2 = (7,3,4,5)
s1 = set(t1)
s2 = set(t2)
print(s1.subset(s2))
#q13
d = [ 1, 3,3,4,5]
g = set(d)
print(g)