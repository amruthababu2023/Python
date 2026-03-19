n = 6
for i in range(1, n+1):  # Outer loop for rows
    for j in range(i):   # Inner loop for stars
        print("*", end=" ")  # Print stars on the same line
    print()  # Move to the next line after finishing one row
    