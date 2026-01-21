
#1
n=5
if(n>=0):
  print("Positive")
else:
  print("negative")

n=5
if(n%2==0): print("even")
else: print("odd")

a=4
b=5
if(a>b): print("a>b") 
else:
  print("b>a")

a=1
b=5
c=3
if(a>b and a>c): print("a greater")
elif(b>a and b>c): print("b greater")
else: print("c greater")
  
n=2004
if(n%4==0 or n%400==0): print("leap year")

n=18
if(n>=18): print("eleigible")
else:
  print("not eligible")

n=55
if(n%5==0 and n%11==0): print("yes")
else: print("No")

n=33
if(n>=32): print("pass")
else:
  print("fail")

n=50
if(n>80): print("grade A")
elif(n>50): print("grade B")
else:
  print("FAIL")

#electricity bill
units=10
price=7
print(units*price)

#traingle
a=40
b=30
c=80
if(a+b+c==180):
  print("valid traingle")
else:
  print("invalid traingle")

a=1
b=3
c=2
d=5
maxi=max(a,b,c,d)
print(maxi)

n=50
if(1<n<100):print("true")
else:
  print("false")

n=300
if(n>50): print("hottest")
else:
  print("normal")

n=21
if(n%3==0 and n%7==0):
  print("true")
else:
  print("false")
