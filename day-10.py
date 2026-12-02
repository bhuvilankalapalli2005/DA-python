#price into value and add 200 to price
pp="1499.50"
p=float(pp)
print(type(p))
np=p+200
print(np)
print(type(np))

#age into int and add 5years
a='25'
b=int(a)
c=b+5
print(c)
print(type(c))

#band int and add 5000
bb='25000'
nb=int(bb)
db=nb+5000
print(db)
print(type(db))

#sub marks into int and total value
sub1='85'
m1=int(sub1)
sub2='90'
m2=int(sub2)
sub3='78' 
m3=int(sub3)
marks=m1+m2+m3
print(marks)
print(type(marks))

#emp salary in int and total annual salary
emp_sal='35000.75'
sal=float(emp_sal)
total_sal=sal*12
print(total_sal)
print(type(total_sal))

#distance in int and cal in mts
dt='12.5'
d=float(dt)
mts=d*1000
print(mts)
print(type(mts))

#height in float and display
h='5.8'
height=float(h)
print(height)

#restaurant bill in int and add 5% tax
bill='1250'
b=int(bill)
tax=b+(b*0.05)
print(tax)

#product quantities and total q
pq1='4'
q1=int(pq1)
pq2='5'
q2=int(pq2)
tq=q1+q2
print(tq)

#company ids in int and add them
emp1='101'
e1=int(emp1)
emp2='102'
e2=int(emp2)
emp3='103'
e3=int(emp3)
total_id=e1+e2+e3
print(total_id)

#student attendance in list
#l=['85.5','90.0','76.5']
l=list(map(float,input().split()))
print(l)

#step count as strs in list want only list
step_count=list(map(int,input().split()))
print(step_count)

#age in collection of int
age=list(map(int,input().split()))
print(age)

#rating in its type
rating='4.5'
r=float(rating)
print(r)
print(type(r))

