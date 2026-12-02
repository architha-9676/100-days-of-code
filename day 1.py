# program 1 : Hello world
print("Hello World!")
print("Hello Architha")
# program 2 : Calculator
a = int(input("enter a number:"))
b = int(input("enter a number:"))
addition = a +b
subtraction = a-b
multiplication = a * b
division = a / b
print("sum:", addition)
print("difference:",subtraction)
print("multiply:",multiplication)
print("divide:",division)
# program 3 : swap two numbers
a = 6
b = 7 

a ,b = b,a

print(a,b)
# program 4 :simple interest
principal = int(input())

rate = int(input())
time = int(input()) 
simple_interest = (principal * time * rate)/100
print(simple_interest)
# program 5 : f-string greeting
name = input("enter your name:")
age = int(input("enter your age:"))
print(f" Hi {name} ,you are {age} years old")