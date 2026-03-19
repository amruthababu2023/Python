  #print pyramid in reverse
rows = int(input("Enter the number of rows: "))

for i in range(rows):  # Outer loop for rows
    for j in range(i):  # Inner loop for spaces
        print(" ", end="")
    for k in range(2 * (rows - i) - 1):  # Inner loop for stars
        print("*", end="")
    print()  # Move to the next line4