for i in range(1, 6):  # Loop for rows
    for j in range(1, 6 - i):  # Loop for spaces
        print('  ', end='')
    for j in range(1, i + 1):  # Loop for stars
        print('* ', end='')
    print()  # Move to the next line