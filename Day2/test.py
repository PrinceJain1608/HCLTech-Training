#1

a=int(input("enter number:"))
b=int(input("enter number:"))
print(a+b)

#2
c=float(input("enter number"))
d=float(input("enter number"))
e=float(input("enter number"))
avg=(c+d+e)/3
print(avg)

#3
p=float(input("enter number"))
q=float(input("enter number"))
area=0.5*p*q
print(area)

#4
s=int(input("enter number:"))
t=int(input("enter number:"))
peri=2*(s+t)
area=s*t
print(peri,area)

#5
time=367
min=time//60
sec=time%60
print(min,sec)

#6
l=12345
sum=0
while(l>0):
  sum+=l%10
  l//=10
print(sum)

#7

a=5
b=7
a,b=b,a
print(a,b)

#8

s=5
t=4
d=s*t
print(d)

#9
p=1000
r=4
t=1
si=(p*r*t)/100
print(si)
