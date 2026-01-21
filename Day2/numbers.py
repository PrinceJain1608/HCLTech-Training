x=1
y=2.8
z=1j
a=float(x)
print(a,type(a))

# s="p"
# s1=int(s)
# print(s1,type(s1)) //error
ss="12345"
intt=int(ss)
print(intt,type(intt))

c=1+3j
i=int(c.imag)
r=int(c.real)
print(i,type(i))
print(r,type(r))

# random module
import random
print(random.randint(4,1000))
print(random.randrange(1,1000))
print(random.random())
print(random.uniform(0.1,0.2))

s="prince jain"
print(s[6])
print(len(s))
for i in "prince":
  print(i,end=" ")
print()

s1="my name is prince jain"
print("prince" in s1)
print("5" in s1)
print("prince" not in s1)
print("5" not in s1)

#s1=input("enter a sentence:")
# slicing

print(s1.lower())
print(s1.upper())
print(s1.strip())
print(s1.replace("Prince","Lakshya"))
s2="kNEWKND qewkjfnkbn efbfkjwebf fiewJHDSFCbnsdf nfjdefasdfsd ijjdhfbsd ihdfsdf ijfwefkjabsf jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj"    # alt+z to view full
print(s2.split())

b="prince"
d="jain"
c=b+d
print(c)
print(b+" "+d)

#Format string
# age=21
# print(f"my age is {age}")

# name=input("enter name:")
# age=int(input("enter age:"))
# salary=float(input("enter salary:"))
# print(f"my name is {name} and my age is {age} and i am expecting a salary of {salary:.3f}")
# print(f"{33*55}")

# escape chsracters
txt="we the \"people\" of India"
print(txt)

#boolean values
print(3>2)
print(3<2)
print(3!=2)
print(3>=2)
print(3<=3)

a=200
b=22
c=2
if(a>b):
  print(a)
elif(b>c):
  print(b)
else:
  print(c)

class myClass():
  def __len__(self):
    return 0
myobj=myClass()
print(bool(myobj))

X=200
print(isinstance(X,int))

xx='Welcome'
print(xx[3:5])

# p=int(input("enter number:"))
# q=int(input("enter number:"))
# print("addition:",p+q)
# print("subtraction:",p-q)
# print("multiplication:",p*q)
# print("division:",p/q)
# print("modulus:",p%q)
# print("exponentitation:",p**q)

print(id(4))
print(id(4**2))

# bitwise operators
import copy
#identity operators
a=["prince","jain"]
b=["prince","jain"]
c=[]
print(id(c))
c=copy.copy(a)
print(id(c))
o=print(a is c)
print(id(o))


#membership operators
l=[3,4,2,1,"prince",'/0']
x=3
if(x in l):
  print(True)
else:
  print(False)
print(len(l))

listt=list((2,3,4,5))
print(listt)

lst=["apple","banana","banana"]
lst.append("hello")
print(lst)

tup=(1,2,3,4,5)
tup1=(1,2,3)
lst.extend(tup)
print(lst)

lst.remove("banana")
print(lst)

lst.pop(1)
lst.pop()
print(lst)

