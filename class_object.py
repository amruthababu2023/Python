#class Myclass:
   # x = 5
#y = Myclass()
#print(y.x)

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name}({self.age})"

p1 = Person("amrutha",19)
#print(p1.name)
#print(p1.age)
print(p1)
class Student(Person):
    p3 = Student("Anil",20)
    