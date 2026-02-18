# Assignment Question 01

print("Assignment Question 01")

for i in range(1,11,1):
    print(i)

# Assignment Question 02

print("Assignment Question 02")

for j in range(2,22,2):
    print(j)

# Assignment Question 03

print("Assignment Question 03") 

word = "PYTHON"
for letter in word:
    print(letter)

# Assignment Question 04

print("Assignment Question 04") 

k = 5
while k>=1:
    print(k)
    k-=1

# Assignment Question 05

print("Assignment Question 05")

l = 1
while l<=5:
    print(l)
    l+=1

# Assignment Question 06

print("Assignment Question 06")

def kitty():
    print("Hello Python")

kitty()

# Assignment Question 07

print("Assignment Question 07")  

def one_number(x):
    print("You entered :",x)

one_number (int(input("Enter one number :")))

# Assignment Question 08

print("Assignment Question 08")

def num(a,b):
    print("Sum of first and second number : ",a+b)

y = (int(input("Enter first number : ")))
z = (int(input("Enter second number : ")))
num(y,z)

# Assignment Question 09

print("Assignment Question 09")

def hello(h):
    if(h%2==0):
        print(h,"IS EVEN NUMBER")
    else:
        print(h,"IS ODD NUMBER")

hello (int(input("Enter a number : ")))

# Assignment Question 10

print("Assignment Question 10") 

def loops():
    for i in range(1,6,1):
      print(i)
loops()

# Assignment Mini Project

print("Assignment Mini Project") 

def choco(k):
    i = 1
    while i<=10:
        print(k,"x",i,"=",k*i)
        i+=1

choco(int(input("Enter a number for table : ")))