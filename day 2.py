# program 1 : even or odd number
n = int(input("enter a number:"))
if n % 2 == 0:
    print(f"{n} is a even number")
else:
    print(f"{n} is a  odd number")
# program 2:  largest number among three
a = 6
b  = 9
c = 60
if a > b and a > c:
    print(f" {a} is larger ")
elif b >c and b  >a:
    print(f"{b} is larger")
else:
    print(f"{c} is larger")
# program 3: Take marks and print the grade: 90+ is A, 75 to 89 is B, 50 to 74 is C, below 50 is Fail.
marks = int(input("enter your marks:"))
if marks > 90:
    print("grade: A")
elif 89 <marks >=75:
    print("grade: B")
elif 74 < marks >=50:
    print("grade:C")
else:
    print("fail")
#program 4: multiplication table
n = int(input("enter a number:"))
for i in range(1,11):
    print(f"{n} *{i} = {n*i}")

# program 5: Factorial of a number
n = int(input("enter a number:"))
fact = 1
for i in range(1,n+1):
    fact = fact*i
print(f"factorial of {n} is {fact}")
# program 6: check whether number is prime
n = int(input("Enter a number: "))

if n <= 1:
    print(f"{n} is not a prime number")
else:
    for i in range(2, n):
        if n % i == 0:
            print(f"{n} is not a prime number")
            break
    else:
        print(f"{n} is a prime number")

