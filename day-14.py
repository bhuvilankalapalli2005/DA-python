#list methods
l=[1,9,7,5,8,4,2,7]
print(l)
l.sort()
print(l)
l.reverse()
print(l)
l.append(2)
print(l)
l.insert(1,3)
l.extend([1,2,4,6,9])
print(l)
l.pop(5)
print(l)
l.remove(7)
print(l)
print(len(l))
print(l.count(4))
l.clear()
print(l)
del l[1:6]
print(l)

#palindrome check
s=input()
t=s[::-1]
if s == t :
  print('polindrome')
else:
  print('not')  

#anagram or not
s1=input()
s2=input()
if len(s1)==len(s2):
  if sorted(s1)==sorted(s2):
    print("anagram")
  else:
    print("not")
else:
  print("not")  

#remove the duplicates from the string
s1="bhuvansaipandu"
s2=" "
for i in s1:
  if i not in s2:
    s2=s2+i
print(s2)

 #display unique elements 
s="anababjsdbsaccdbc"
a1=" "

for i in s:
  if s.count(i)==1:
    a1=a1+i
    print(a1)

student = ["Ravi","Priya","Ravi","Arjun","Ravi"]
while'Ravi'in student:
  student.remove("Ravi")
print(student)

#take a int list and check 9 is there or not
l=[1,8,4,6,7,8,]
if 9 in l:
  print("9 in list")
else:
  print("not")

#take list and print sum of their cubes and squares place into another list
l1=[1,2,3,4,5]
l2=[]
for i in l1:
  l2.append(i**3+i**2)
print(l2)

#q1
students.append("Rahul")
print(students)

#q2
students.extend(['sanjay','sampath','charan'])
print(students)

#q3
students.insert(2,"divya")
print(students)

#q4
products.insert(3,"printer")
print(products)

#q5
students.remove("arjun")
print(students)

#q6
students.pop()
print(students)

#q7
students.pop(1)
print(students)

#q8
products.clear()
print(products)

#q9
print(len(students))

#q10
print(len(products))

#q11
print(marks.count(90))

#q12
print(numbers.count(20))

#q13
numbers.append(60)
print(numbers)

#q14
numbers.remove(30)
print(numbers)

#q15
cart = ['Mobile','Laptop','Mobile','Tablet','Mobile']
print(cart.count('Mobile'))

#q16
ID = [101,102,103,102,104,102]
print(ID.count(102))


#q17
student = ["Ravi","Priya","Ravi","Arjun","Ravi"]
while "Ravi" in student:
    student.remove("Ravi")
print(student)


#q18
cart = []
cart.append("Mobile")
print("Total items:",len(cart))
cart.append("Laptop")
print("Total items:",len(cart))
cart.append("Watch")
print("Total items:",len(cart))
cart.append("Headphones")
print("Total items:",len(cart))
cart.append("CPU")
print("Total items:",len(cart))


#q19
employees = [101,102,103,104,105,106]
if 105 in employees:
    employees.remove(105)
print(employees)


#q20
products = ["laptop","Mouse","Keyboard","Monitor"]
products.append("Keyboard")
products.append("Keyboard")
products.remove("Watch")
print("Available products",products)
print("Total products",len(products))