# print pyramid
rows = 5
for i in range(rows):
    for j in range(rows-i-1):# Print stars for the current row
        print(" ",end="")
    for k in range(2*i+1):
     print("*",end="")
    print()

  
 
          