print("Prince"=="ecnirP")
print("Prince" is "ecnirP")

tuple1=(1)
print(type(tuple1))
t=("HCL","mICROSOFT","HELLO")
print(t[0:9])

a=4
print(id(a))
a=(4)
print(id(a))


# DICTIONARY
#dict is ordered from 3.7
print(type({}))  #dict

#zip

#find frquency count of a word method1
name=input("enter your name:")
dic={}
for i in name:
  if i not in dic:
    dic[i]=1
  else:
    dic[i]+=1
print(dic)

#2nd method
from collections import Counter
name="prince jain"
print(Counter(name))

t=(1,2,3,4)
t2=(5,6,7,8)
t3=(t,t2)
print(t3)
print(type(t3))

a=(("HCL",)*3 + ("Google",)*3)*3 + ("Prince",)
print(a)
print(type(a))

t=(1,2,3,)
n=5
for i in range(n):
  t=(t,)
  print(t)

di={1:"prince",2:"jain"}
print(di[1])
print(di.get(1),di.values())

val=di.pop(1)
print(val)
print(di)

t=(1,2,3)
print(id(t))
t=()
print(id(t))

# popitem gives the last key value pair
di={1:"prince",2:"jain",3:"hello"}
print(id(di))
key,val=di.popitem()
print(key,val)
di.clear()
print(id(di))

'''stack
1. push
2. pop
3. peek
4. isEmpty'''

dic={
  "brand":"Ford",
  "model":"Ford",
  "Year":12
}

for x,y in dic.items():
  print({{x,y}})
  
  
