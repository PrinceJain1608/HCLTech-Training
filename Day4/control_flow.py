n=int(input("enter number:"))
for i in range(n+1):
  print(i*i,end=" ")

a=4
if(a==4):
  print(True)
else:
  print(False)

age=21
if(age>=18):
  print("eligible for voting")
elif(age<18):
  print("bachpan jee le")

a=11
print("a is 11") if a==11 else print("a is not 11")

b=5
c=2
if(b>c): print(f"{b} is greater than {c}")

is_logged_in=True
if is_logged_in:
  print("welcome back, user")
else:
  print("not allowed")

marks=int(input("enter number:"))
if(marks>=90): print("grade A")
elif(marks>=80): print("grade B")
elif(marks>=40): print("grade C")
else: print("fail")

import random
pass1="hariram"
pass2="rajesh"
pass3="manas"
lst=[23,24,303,34,32,12,55]
n=random.randint(0,len(lst)-1)
ele=lst[n]
print(ele)
pass4=""
pass4+=pass1[0]+pass2[1]+pass3[2]+str(ele)
print(pass4)

aa=random.choice(lst)  #find out the random element from the list
print(aa)

username="admin"
if(len(username)==0):
  print("invalid username")
else:
  print("welcome",username)

import this

a=222
b=333
big=a if a>b else b
print(big)

print(print(print(print())))

user="prince"
passwd="123" 
logged=False
if(user and passwd and logged):
  print("login successful")
else:
  print("invalid user")

agee=25
has_license=True
if(agee>=18):
  if(has_license):
    print("allowed to drive")
  else:
    print("you need a driving license")
else:
  print("not allowed to drive")

import random
special=["#","_","@","$"]
numeric=[-2,4,6,5,-9]
alphaBig=["A","B","R","W","Z"]
alphaSmall=["a","b","r","w","z"]
passwdd=""
for i in range(random.randint(0,5),random.randint(10,20)):
  a1=random.choice(special)
  a2=random.choice(numeric)
  a3=random.choice(alphaBig)
  a4=random.choice(alphaSmall)
  passwdd+=str(a1)+str(a2)+str(a3)+str(a4)
  print(passwdd)


#password generator+

import random
special=["!","@","$","%","&","?","#"]
num=[0,1,2,3,4,5,6,7,8,9]
alpha=["A","B","C","D","E","F","G","H","I"]
alpha_small=["a","b","c","d","e","f","g","h","i"]

all_char=special+num+alpha+alpha_small

for i in range(10):
    pass_length=random.randint(10,20)
    Final_password=""
    for j in range(pass_length):
        Final_password+=str(random.choice(all_char))
    print("generated password is : ", Final_password)


day=8
match day:
  case 1:
    print("Monday")
  case 2:
    print("Tuesday")
  case 3:
    print("Wednesday")
  case 4:
    print("Thursday")
  case 5:
    print("Friday")
  case 6:
    print("Saturday")
  case 7:
    print("Sunday")
  case _:
    print("Default Value")


