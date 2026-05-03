#operators 
x = int(input("enter the number:"))
if x % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")

#logigal operators
x = int(input("enter the number:"))

if x>0 and x%2==0:
    print("the number is even positive")
else:
    print("the number is odd or negitive")

#member  operators
x = int(input("enter the number:"))
if x in range(1,10):
    print("the number is between 1 and 10")
else:
    print("the number is not between 1 and 10")