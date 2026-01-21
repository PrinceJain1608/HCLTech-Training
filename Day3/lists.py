lst=["prince","jain","hello"]
for i in range(len(lst)):
  print(lst[i],end=" ")
print()
print([x for x in lst])
[print(x) for x in lst]
print(id(lst[0]))
# x=5
# print(id(x))


newLst=[x for x in lst if "a" in x]
print(newLst)
lst1=[1,2,9,7,5,3]
lst1.sort()
print(lst1)

lst3=["prince","jain","True"]  #bool will come first in case of sorting
lst3.sort()  
print(lst3)

lst3.sort(reverse=True)
print(lst3)

def myFunc(n):
  return abs(n-50)
lst4=[100,50,43,588]
lst4.sort(key=myFunc)
print(lst4)

l=["prince","Jain","my","Hello","Zebra"]
l.sort()
print(l)
import copy
l1=["prince","Jain","my","Hello","Zebra"]
l1.sort(key=str.lower)   # lower all the words and sort
print(l1)

copyLst=copy.copy(l1)
print(copyLst)
print(id(copyLst))
cop1=copy.deepcopy(l1)
print(cop1)
print(id(cop1))
l1=["prince","Jain","my","Hello","Zebra"]
l2=[1,2,3]
for i in l2:
  l1.append(i)
print(l1)
