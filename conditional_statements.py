#1)Implement a program that asks the user for their age and then tells them if they are eligible to vote based on a minimum voting age of 18.
a=int(input("enter your age:--"))
if a>= 18:
  print("you are eligible for voting")
else:
  print("you need to wait until you get 18 to vote!!")




#2)Write a function that takes a grade (from 1 to 100) as input and returns a string indicating whether the grade corresponds to a fail (below 50), pass (50-69), good (70-84), or excellent (85 and above).

a=int(input("enter your marks here:--"))
if a<50 :
  print("Fail")
elif a<=69:
  print("pass")
elif a<=84:
  print("good")
elif a<=100:
  print("excelent you done a great job")

#3)Create a simple calculator that takes in two numbers and an operator (+, -, *, /) and performs the operation based on the operator, handling division by zero errors using conditional statements.

a=int(input("enter a your first number:--"))
b=int(input("enter a your second number:--"))
c=input("enter your operator here:--")
if c== "+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="*":
    print(a*b)
elif c=="/":
    if b==0:
        print("can not divide with zero")
    else:
        print(a/b)
else:
    print("enter valid operator!!1")


#4)Develop a program that determines whether a given year is a leap year or not, using conditional statements to apply the rules for leap years


year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("The year is a Leap Year")
else:
    print("The year is not a Leap Year")

#5)Write a conditional statement that checks if a given number is odd or even and prints out the result.

x=int(input("enter any number here:--"))
if x%2==0:
    print("enterd num is even number")
else:
    print("enterd number is odd number")
