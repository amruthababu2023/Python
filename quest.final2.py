import math

# Base class
class Shape:
    def area(self):
        pass

# Subclasses
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

# Using polymorphism
shapes = [Circle(3), Rectangle(4, 5), Triangle(6, 7)]

for shape in shapes:
    print(f"{shape.__class__.__name__} area: {shape.area():.2f}")

#Animalsound polymorphism
# Base class
class Animal:
    def sound(self):
        pass

# Subclasses
class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class Bird(Animal):
    def sound(self):
        return "Chirp!"

# Using polymorphism
animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(f"{animal.__class__.__name__} sound: {animal.sound()}")

#global variable
# Global variable
x = 10

def modify_global():
    global x
    x = 20
    print("Inside function, x =", x)

# Print value of x before calling the function
print("Before function call, x =", x)

# Call the function that modifies the global variable
modify_global()

# Print value of x after calling the function
print("After function call, x =", x)
#local variable 
def local_example():
    x = 5
    print("Inside function, x =", x)

local_example()

# Try to access x outside the function (This will raise an error)
try:
    print("Outside function, x =", x)
except NameError as e:
    print("Error:", e)
import math

# Define the radius of the circle
radius = 5

# Calculate the area
area = math.pi * radius ** 2

# Calculate the circumference
circumference = 2 * math.pi * radius

# Print the results
print(f"Area of the circle with radius {radius}: {area:.2f}")
print(f"Circumference of the circle with radius {radius}: {circumference:.2f}")

import random

# Generate a random number between 1 and 100
random_number = random.randint(1, 100)

# Print the random number
print(f"Random number between 1 and 100: {random_number}")

import datetime

# Get the current date
current_date = datetime.date.today()

# Print the current date
print(f"Current Date: {current_date}")

from datetime import date

# Define two dates
date1 = date(2025, 5, 8)
date2 = date(2025, 6,10)

# Calculate the difference between the two dates
difference = date2 - date1

# Print the result
print(f"Difference between {date1} and {date2}: {difference.days} days")

import json

# Create a Python dictionary
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

# Encode the dictionary to JSON
json_data = json.dumps(person, indent=4)

# Print the JSON encoded string
print("JSON Encoded:")
print(json_data)


# Read the contents of a file and print to console
file_path = 'example.txt'

try:
    with open(file_path, 'r') as file:
        content = file.read()
        print("File Contents:")
        print(content)
except FileNotFoundError:
    print(f"The file {file_path} does not exist.")

# Write a string to a file
file_path = 'example.txt'
text_to_write = "Hello, this is a new line in the file."

with open(file_path, 'w') as file:
    file.write(text_to_write)

print(f"Text written to {file_path}")

# Append a string to an existing file
file_path = 'example.txt'
text_to_append = "\nThis is a new line appended to the file."

with open(file_path, 'a') as file:
    file.write(text_to_append)

print(f"Text appended to {file_path}")

import json

# Function to store student information in a JSON file
def store_student_info(student_data, filename='students.json'):
    try:
        # Write student information to the JSON file
        with open(filename, 'w') as file:
            json.dump(student_data, file, indent=4)
        print("Student information stored successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Sample student data
students = [
    {"name": "John Doe", "age": 21, "major": "Computer Science"},
    {"name": "Jane Smith", "age": 22, "major": "Mathematics"},
    {"name": "Emily Brown", "age": 20, "major": "Physics"}
]

# Store the student information
store_student_info(students)

# Function to read the stored student information from the JSON file
def read_student_info(filename='students.json'):
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
            print("Stored Student Information:")
            print(json.dumps(data, indent=4))
    except Exception as e:
        print(f"An error occurred: {e}")

# Read and display student information
read_student_info()

from datetime import date

# Function to calculate the difference between two dates and store the result
def calculate_date_difference(date1, date2, filename='date_difference.txt'):
    try:
        # Calculate the difference
        difference = date2 - date1
        with open(filename, 'w') as file:
            file.write(f"Difference between {date1} and {date2}: {difference.days} days\n")
        print("Date difference saved to file.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example dates
date1 = date(2023, 5, 1)
date2 = date(2025, 5, 8)

# Call the function to calculate the difference and store it in a file
calculate_date_difference(date1, date2)


import json
import math

# Base class Shape with a method area
class Shape:
    def area(self):
        pass

# Circle class inheriting from Shape
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

# Rectangle class inheriting from Shape
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Triangle class inheriting from Shape
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

# Function to calculate areas and store them in a JSON file
def store_shape_areas(shapes, filename='shape_areas.json'):
    areas = {}
    for shape in shapes:
        areas[type(shape).__name__] = shape.area()
    
    try:
        # Store areas in JSON file
        with open(filename, 'w') as file:
            json.dump(areas, file, indent=4)
        print("Shape areas saved to file.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Create instances of shapes
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 7)

# Call the function to store the areas in a JSON file
store_shape_areas([circle, rectangle, triangle])

