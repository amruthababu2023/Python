for i in range (1,6):#0,1,2,3,4
   for j in range(1,i+1):
      print('* ',end='')
   print() 

   #left triangle pattern
   n = 6
   for i in range(1,n+1):
      for j in range(i):
         print("*",end="")
         