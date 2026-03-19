people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]


def get_age(person):
    return person["age"]

sorted_people = sorted(people, key=get_age)

print("Sorted People by Age:", sorted_people)

