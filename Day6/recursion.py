def count(n):
  if(n==0):
    return
  print(n)
  count(n-1)
count(5)

def summ(lst):
  if(len(lst)==0):
    return 0
  else:
    return lst[0]+summ(lst[1:])
lst=[1,2,3,4,5]
print(summ(lst))


l=[4,3,2,4,1,3,55,2]
def maxi(l):
  if(len(l)==0):
    return 1
  else:
    max_rest=maxi(l[1:])
    return l[0] if l[0]>max_rest else max_rest
print(maxi(l))

import sys
print(sys.getrecursionlimit())  #1000