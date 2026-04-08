#Write a function that takes a grade (from 1 to 100) as input and returns a string indicating whether the grade corresponds to a fail (below 50), pass (50-69), good (70-84), or excellent (85 and above).

a=int(input("enter your marks here:--"))
if a<50 :
  print("Fail")
elif a<=69:
  print("pass")
elif a<=84:
  print("good")
elif a<=100:
  print("excelent you done a great job")
