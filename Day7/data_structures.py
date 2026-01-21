lst=[1,3,"Hcl",4.5,5j]
lst2=[4,5,["prince","jain",[4,5]]]
print(lst)
print(lst2)
print(lst2[2][2][1])
lst2.extend("4")
print(lst2)


stack=[]
stack.append("H")
stack.append("C")
stack.append("L")

from collections import deque
q=deque()
q.append("H")
q.append("C")
q.append("L")
print(q)

print(q.popleft())
print(q.pop())

#implementation using queue module
from queue import LifoQueue
stack=LifoQueue(maxsize=3)
print(stack.qsize())
stack.put("H")
stack.put("C")
stack.put("L")
print(stack.full())
print(stack.qsize())
print(stack.get())
print(stack.get())
print(stack.get())
print(stack.empty())


l=[3,2,4,32,[5,4,3]]
l[-1].sort()
l.sort()
print(l)

array=[7,12,9,4,11,8]
mini=array[0]
for i in range(1,len(array)):
  if array[i]<mini:
    mini=array[i]
print(mini)

new=[x for x in range(10)]
print(new)
fruits=["apple","banana","grapes"]
neww=[x.upper() for x in fruits if x!="grapes"]
print(neww)

s1='Prince'
s2="Prince"
s3='''Prince'''
print(s1,s2,s3)

s4="He, said \"Hello\" "
print(s4)
s5=s4[1:]
print(s5)
print(s4[1:3]+s4[6:11])

a="Prince Jain"
print(id(a))
a="Prince " + "Jain"
print(id(a))

b=["My","name","is","Prince","Jain"]
res="#".join(b)
print(res)

num=[1,2,3,4,2,1,3,4,5j,True,None]
joinn="".join(str(num) for num in num)
print(joinn)

s6="Prince"
s7=21
print("{}, your age is {}".format(s6,s7))

def name(func):
  def myinner(start):
    end=input("enter name:")
    return start+" "+end
  return myinner

'''
TASK
imput("enter the name)
def fun1()
hello prince how are you
@using decorator
'''
  
#decorators and generators

