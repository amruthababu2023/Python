#q1
#q2
def checkeven(n):
    return n % 2 == 0

num = int(input("Enter the number: "))
if checkeven(num):
    print("true")
else:
    print("false")

    #section2

# 1. Square Numbers using lambda
num = [1, 2, 3, 4, 5]
square = list(map(lambda x: x**2, num))

# 2. Filter Even Numbers using lambda
even_numbers = list(filter(lambda x: x % 2 == 0, num))

# 3. Sort Dictionary using lambda
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]


def get_age(person):
    return person["age"]

sorted_people = sorted(people, key=get_age)

print("Sorted People by Age:", sorted_people)

