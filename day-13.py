a="data analytics"
print(a[0:2])
print(a[5:])
print(a[11:])
print(a[2:8])
print(a[1:14:2])
print(a[0:14:2])
print(a[-1::-2])
print(a[:-1])
print(a[::-1])

#f strings

a="data analytics"
b="learning"
c=3
d=4
print(a+" "+b)
print((b+" ")*3)

print(f"sum of {c} and {d} is :{c+ d}")
print(f"sum of {3} and {d} is :{a+' '+b}")

#first name and last name adding
a='bhuvan'
b='sai'
print(a+" "+b)

#character with multiple number we gave
char="bhuvan"
num=3
print(f" repeated as :{(char+" ")*num}")

#name age percentage
name='bhuvan'
age='21'
percentage=0.85
print(f"{name} and {age} with {percentage:.2%}")

a="iaMlearningpython"
print(a.upper())
print(a.lower())
print(a.capitalize())
print(a.swapcase())
print(a.title())
print(len(a))
print(max(a))
print(min(a))
print(sorted(a))

#sort a string and print it in string
a='oguifyxgfhjh'
b=sorted(a)
print(b)
c=""
for i in b:
  c=c+i
print(c) 

# for removing unnessescery spaces
a="  bhuvan sai  "
a.strip()
a.lstrip()
a.rstrip()

#to count the char in str
a="bhuvansai"
print(a.count("u"))
print(a.count('a'))

#to print two values in single line
a,b=input().split()
print(a,b)

#to print to int values in single line
a,b=map(int,input().split())
print(a,b)

# to replace one str with another str
a="bhuvansai"
a.replace("b","B")
# to find the num of str
a.find("u")

#to check the starts or ends
print(a.startswith("Bh"))
print(a.endswith("ai"))

#to join the str within str
a=["a","b"]
b="".join(a)
print(b)
# to check upper or lower case
c="bhuvan"
print(c.islower())
d="BHUVAN"
print(d.isupper())

# take string and checking only aplhabet
a="bhuvan"
print(a.isalpha())
#to check digits
b='1234'
print(b.isnumeric())
#to check alphanumeric
c="htfyjguhij345"
print(c.isalnum())