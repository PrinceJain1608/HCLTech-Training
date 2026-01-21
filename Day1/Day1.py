# # My first program in Python
# print("Hello, World!")

# # okdjasdnaksd
# # hello
# # prince 
# # here

# ''' hii my name
# is prince 
# i love programming '''

# import pyjokes
# print("the jokes are as follows:")
# joke=pyjokes.get_joke()
# print(joke)

import Day5.myModule as myModule
add=myModule.sum(3,4)
print(add)
sub=myModule.sub(1,2)
print(sub)

a=11.5
circum=2*3.14*a
area=3.14*11.5**2
print("circum:",circum)
print("area:",area)

c=38
f=(9/5)*c +32
print("fareignet:",f)

n=56789
sum=0
while(n>0):
  sum+=n%10
  n//=10
print("sum of digits:",sum)

import sys
print(sys.version)

# help("modules")  to show all modules
# print avg of 10 random numbers
import random

# summ = [random.randint(0, 100) for i in range(10)]
# avg = sum(summ) / 10

# print(avg)


i=1
while(i<=5):
  print(i)
  i+=1

#write a program to print first 10 even numbers
for i in range(2,21,2):
  print(i)