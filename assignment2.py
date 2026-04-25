# type() is a built in funtion that automatically  detects the data type of the variable and returns its string representation. It is used to check the data type of a variable or value in Python. For example, if you have a variable x = 5, then type(x) will return <class 'int'>, indicating that x is an integer. Similarly, if you have a variable y = "Hello", then type(y) will return <class 'str'>, indicating that y is a string. This function is useful for debugging and ensuring that variables are of the expected data type in your code.
X = 5
Y = "Hello"
print(type(X))
print(type(Y))

#typecatsing is the process of converting a variable from one data type to another data type. In Python, you can use built-in functions like int(), float(), str(), etc. to perform typecasting. For example, if you have a variable x = "10" (a string) and you want to convert it to an integer, you can use int(x) which will return 10 as an integer. Similarly, if you have a variable y = 3.14 (a float) and you want to convert it to a string, you can use str(y) which will return "3.14" as a string.
X = 10
print(str(X))

#operators
#the operators are arthmetic operators,comparrison opertaor,logical,assignment etc
X = 10
Y = 5
print(X+Y)
print(X-Y)
print(X*Y)
print(X/Y)
print(X%Y)
#Comparison operators
print(X == Y)
print(X != Y)
print(X > Y)
print(X < Y)
print(X >= Y)
print(X <= Y)
#logical operators
a = True
b = False 
print (a and b)