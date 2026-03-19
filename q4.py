list = [2,9,4,7,6,25,49,50,8,10]
new = []

new=[x**2 for x in list]
print(new)
#upper

#2filter out even numbers from a list
list1 = [2, 4, 5, 6, 8, 9, 41, 21]

# Correct way to filter even numbers
even = [i for i in list1 if i % 2 == 0]

print(even)  # Output: [2, 4, 6, 8]

#3uppercase
flowers = ["rose", "jasmine", "lily"]
# Convert each element to uppercase
uppercase_flowers = [flower.upper() for flower in flowers]
print(uppercase_flowers)  # Output: ['ROSE', 'JASMINE', 'LILY']