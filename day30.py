def sum(a,b):
     sum = a + b
     print(sum)
 
sum(5,5)

def myname(names):
     print(names +" anu")
    
myname("shilpa")  
#arbitary arguments
def newfunction(*kids):
     print("Youngest child is " + kids[2])

newfunction("Tinu","Anu","Bunny")

#keyword argument
def mykey(child1,child2,child3):
     print("The youngest child is " + child3)

     mykey(child1 ="a",child2 ="b",child3 ="c")   
