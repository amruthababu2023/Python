#q10
ch = input("Enter the character:")
vowels ='AEIOUaeiou'
if ch in vowels:
    print("The character is vowels")
else:
    print("The character is consonant")

    #q11
    a = int(input("Enter the side1: "))
    b = int(input("enter the side2:"))
    c = int(input("enter the side3:"))
    if a == b == c :
        print("equilateral")
    elif a == c and a == b:
        print("isosceles")
    else:
        print("scalene")
        #q12
    number = int(input("Enter the number:"))
    if 1<=number>=100:
        print("is within a range")
    else:
        print("not in the range")
        #q13
day = int(input("Enter the day:"))
if day==1:
  print("Monday")
elif day ==2:
 print("Tuesday")
elif day == 3:
 print("Wednesday")
elif day == 4:
 print("Thursday")
elif day == 5:
 print("Friday")
elif day == 6:
   print("saturday")
else:
   print("invalid")
   #q5  
string = int(input("Enter the string:"))
if string == "":
 print("string is empty")
else:
   print("string is not empty")
   #q14
   
  