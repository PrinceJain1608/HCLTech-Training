'''
Docstring for Day17.debugger
n  next line
s  step into function
c  continue
l
p var
q

'''
import pdb
def add(a,b):
  ans=a+b
  pdb.set_trace()
  return ans
def sub(a,b):
  ans=a-b
  return ans
x=10
add(10,5)
sub(10,5)

import debugger
debugger.sub(3,4)