# Conditions 

#Q1. Positive, Negative or Zero Take a number from the user and check whether it is positive, negative, or zero

num = -1

if(num>0):
    print("Positive")
elif(num<0):
    print("Negative")
else:
    print("Zero")

# Q2. Even or Odd Take a number and check whether it is even or odd.

n = 3
if(n %2==0):
    print("Even")
else:
    print("Odd")

# Q3. Find the Largest Number Take three numbers from the user and print the largest number using if-elif-else.

x = 40
y = 60
z = 90

largest = x

if(largest>y and largest>z):
    print(x)
elif(y>largest and y>z):
    print(y)
else:
    print(z)

# Q4. Grade Calculator

# Take marks from the user and print the grade:
# - 90–100 → A
# - 80–89 → B
# - 70–79 → C
# - 60–69 → D
# - Below 60 → Fail
# - Above 100 or below 0 → Invalid marks

marks = 100

if marks > 100 or marks < 0:
    print("Invalid marks")
elif marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >= 60:
    print("D")
else:
    print("Fail")

# Q5. Login System

# Create a simple login system. username = "admin" password = "12345"
# Ask the user to enter their username and password.
# - If both are correct → Login successful.
# - If username is incorrect → Invalid username.
# - If password is incorrect → Invalid password.
# - If both are incorrect → Invalid username and password.

username = "admin" 
password = "12345"
u = input("Enter User Name: ")
p = input("Enter User password: ")

if(username==u and password== p ):
    print("Login successful")
elif(username !=u and password == p):
    print("Invalid username")
elif(username ==u and password != p):
    print("Invalid password")
else:
    print("Invalid username and password")