#1
def sum(a,b,c):
  return a+b+c
print(sum(3,4,5))

#2
def mul(a,b,c):
  return a*b*c
print(mul(3,4,5))

#3
def si(p=1000,r=5,t=3):
  return (p*r*t)/100
print(si)

#4
def final(cost=500,tax=18):
  return (cost*tax)/100
print(final)

#5
def area(a=5,b=10):
  return a*b
print(area())

#6
def power():
  return 7**2
power()

#7
def summ(*args):
  return sum(args)
print(summ(1,2,3,4))

#8
def maxi(*args):
  return max(args)
print(maxi(1,2,3,4))

#9
def total(*args):
  return sum(args)
print(total(88,92,8))

#10
def totala(*args):
  return sum(args)
print(totala(50,40,30))

#11
def hii(*args):
  summ=sum(args)
  dis=sum-sum*10/100
  return dis
print(hii(100,200,300))

#12


#13
def area(l,b=5):
  return l*b
print(area(10))

#14
import math
def areaa(*args):
  avg=sum(args)/len(args)
print(areaa(10,20,40))

#15
def price(discount,*items):
  base=50
  dis=10
  summ=sum(items)
  bill=base+summ-discount
print(price(10,100,200,150))