#list with str
l=list(input().split())
print(l)
#list with int
l1=list(map(int,input().split()))
print(l1)
#tuple with str
t=tuple(input().split())
print(t)
t1=tuple(map(float,input().split()))
print(t1)

#take name as input and display type
name=input("name is:")
print(name)
print(type(name))

#age as input and disply
age=int(input("age is :"))
print(age)
print(type(age))


#price as input and display type
price=int(input("price is:"))
print(price)
print(type(price))

#3marks in list and display type
marks=list(map(int,input().split()))
print(marks)
print(type(marks)) 

#five city names in tuple and display type
cities=tuple(input().split())
print(cities)
print(type(cities))

#num as input and display type
num=set(map(float,input().split()))
print(num)
print(type(num))

#student details as name age course and college in dict and display type
details=eval(input())
print(details)
print(type(details))

#int and float in single line with datatype
nums=list(map(float,input().split()))
print(nums)
print(type(nums))

#int,float,str,complex values as input and display type
l=eval(input())
print(l)
print(type(l))

