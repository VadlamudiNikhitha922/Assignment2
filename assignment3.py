num = int(input("enter the 3 digit number:"))
a = num // 100
print("how many hundreds are there in the number:",int(a))
b = num - (a*100)
c = b // 10
print("how many tens are there in the number:",int(c))
d = num - (a*100) - (c*10)
print("how many ones are there in the number:",int(d))

#program 2
x = int(input("enter the number:"))
y = int(input("enter the number:"))
print(x + y)