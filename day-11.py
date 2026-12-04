#divisible by 2 and 3
#divisible by 3and9 or 6
n=int(input())
if n%2==0 and n%3==0:
  print('divisible')
elif (n%3==0 and n%9==0 )or n%7==0:  
  print('also divisible')
else:
  print('not divisible')

#check>1k and <1.5k
n=int(input())
if n>1000 and n<1500:
  print("valid")
else:
  print("invalid")

#which num is greater
n1=int(input("enter num1:"))
n2=int(input("enter num2:"))
n3=int(input("enter num3:"))
if n1>n2 and n1>n3:
  print("n1 is greater")
elif n2>n1 and n2>n3:  
  print("n2 is greater")
elif n3>n1 and n3>n2:
  print("n3 is greater")  
else:
  print("hence proved")

  #nested if
marks=int(input())
if marks>100:
  print("invalid")   
elif marks>=75:
  if marks>=90 and marks<=100:
    print("A")
  elif marks>=75 and marks<90:
    print("B")
else:
  print("c")  

#leap year #%4 #%100 #%400
year=int(input())
if year%4==0:
  print("leap year")
else:
  print("not a leap year") 

#weeks
day=int(input())
if day<=0 or day>7:
  print("invalid")
if day==1:
  print("mon")
elif day==2:
  print("tue")
elif day==3:      
  print("wed")
elif day ==4:
  print("thu")  
elif day==5:
  print("fri")
elif day ==6:
  print("sat")
elif day==7:
  print("sun")   

#calculator
a=float(input())
b=float(input())
o=input("enter operator:")
if o=="+":
  print(a+b)
elif o=="-":
  print(a-b)
elif o=="*":
  print(a*b)
elif o=="/":      
  print(a/b)
elif o=="%":
  print(a%b)

#units
units=int(input())
if units>1 and units<=100:
  print(units*2)
elif units>100 and units<=200:
  print(units*3)
elif units>200:
  print(units*5)            