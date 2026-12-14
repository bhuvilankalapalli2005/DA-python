###### LOOPS 
####FOR LOOP
# print 1to 11
for i in range(1,12,1):
  print(i)

#even num from 2 to 10;
for i in range(2,11,2):
  print(i)

#print odd from 1to10
for i in range(1,11,2):
  print(i)

#90 to 110
for i in range(90,111,1):
  print(i)

#double of 11 to 20 
for i in range(11,21,1):
  print(i*2)

#write a programm to print the cubes of numbers from 1 to n
n=int(input())
for i in range(1,n+1):
  print(i**3)

#print 1 to 5 sum
sum=0
for i in range(1,6):
  sum=sum+i
  print(sum)

#print 1 to n sum 
n=int(input())
sum=0
for i in range(1,n):
  sum+=i
print(sum)

# for factorial of n
n=int(input())
fact=1
for i in range(1,n+1):
  fact=fact*i
  print('factorial of :',fact)

#take a list [1 to 5] print in list using list
a=[1,2,3,4,5]
for i in a:
  print (i)

#2 table
n=int(input())
for i in range(1,13):
  print(i*n)
  
#squares of 1 to 10
sum=0
for i in range(1,11,1):
  sum=sum+(i**2)
  print(sum)

#avg of n numbers
n=int(input())
avg=0
for i in range(1,n+1,1):
  avg+=i
average=avg/n
print(average) 

#sum of 5 divisbles from 1 to 100
sum=0
for i in range(1,101,1):
  if i%5==0:
    sum=sum+i
print(sum)

#find a number is prime OR NOT
n=int(input())
for i in range (2,n):
  if n%i==0:
    print('not a prime')
    break
else:
   print('prime')

#write a code to find the count of vowels in a strings
a=str(input())
count=0
for i in a:
  if i in 'aeiouAEIOU':
    count=count+1
print(count)

#code to find number of consonents in str
a=str(input())
count=0
for i in a:
  if i not in 'aeiouAEIOU':
    count=count+1
print(count)

#sum of elemets in list
l=[1,2,3,4,5,6]
sum=0
for i in l:
  sum=sum+i
  print(sum)

#find the number of digits in a given number
num=12345
c=0
for i in str(num):
  c=c+1
print(c) 





###WHILE LOOP
#1 TO 5
i=1
while i<=5:
  print(i)
  i=i+1

#print 5 to 1
i=5
while i>=1:
  print(i)
  i=i-1

#even from 20 to 40
i=20
while i<=40:
  print(i)
  i=i+2

#odd from 60 to 40
i=59
while i>=40:
  print(i)
  i=i-2

#user name and pwd from user allow the gmail login if both are correct deny if not.
username='bhuvangmail.com'
pwd='12345'
u=input('username:')
p=input('password:')
if username==u and pwd==p:
  print("login")
  
elif username==u and pwd!=p: 
  print("pwd wrong")
elif username!=u and pwd==p:  
  print("username wrong")
else:
  print("login failed")  

#user name and pwd from user allow the gmail login if both are correct deny if not.
#unlimited attempts until login 
username='bhuvangmail.com'
pwd='12345'
while True:
 u=input('username:')
 p=input('password:')
 if username==u and pwd==p:
   print("login")
   break
 elif username==u and pwd!=p: 
   print("pwd wrong")
 elif username!=u and pwd==p:  
   print("username wrong")
 else:
   print("login failed") 

#atm pin with 3 attempts 
pin='123456'
i=1
while i<=3:
  atmpin=input('pin:')
  i=i+1
  if atmpin==pin:
    print('correct')
    break
  else:
    print('invalid')  
else:
  print('blocked')     

#mobile pin with5 attempts
mobile_pin='9999'
i=1
while i<=5:
  pin=input('enter pin:')
  i=i+1
  if mobile_pin==pin:
    print("unlocked")
    break
  else:
     print("try again")
else:   
  print("locked") 
  
                 
