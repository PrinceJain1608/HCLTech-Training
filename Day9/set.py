s={}
print(type(s))

s=set()
print(type(s))

s=set("Prince")
print(s)
#print(s[0])   #error

for i in s:
  print(i,end="")

s=set("Prince")
s.add(9)
print(s)

s2=[1,2,3,4,4,3,2]
s.add(s2)
print(s)
s2.remove(1)
s2.pop()
print(s2)

str="be the change you wish to see in the world"
l=str.split()
s=set(l)
print(s)

str="be the change you wish to see in the world"
l=str.split()
dic={}
for i in l:
  if i not in dic:
    dic[i]=1
  else:
    dic[i]+=1
print(dic.keys())

s={"Prince","Lakshya","Hello"}
s.add("RAJA")
print(s)

for i in range(60):
  print(s)

# discard vs remove vs pop
s1={1,2,3}
s2={"prince","hello"}
s3=s1.union(s2)   # |
print(s3)

s1={1,2,3}
s2={"prince","hello"}
s3=s1.intersection(s2)   # &
print(s3)

s1={"prince","my","name","is","hello"}
s2={"prince","hello"}
s1.intersection_update(s2)
print(s1)

s3=s1-s2
print(s3)

# symmetric_difference  or ^

#frozenset
x=frozenset({"apple","apple","banana"})
print(x)
print(type(x))
print(id(x))

s1=set()
s2=set()
for i  in range(5):
  s1.add(i)
for i in range(3,10,2):
  s2.add(i)



t = (1, 2, 3)
t = t + (4,)
print(t)