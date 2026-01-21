tup=("my","name","prince","jain")
tup1=("name")   #string
print(type(tup1))
tup2=("name",)   #tuple
print(type(tup2))

t1=1,2,3,4,5
print(type(t1))  #tuple

x=("apple",)
print(id(x))
y=list(x)
y.append("banana")
x=tuple(y)
print(id(x))


print(t1+x)

del x
print(x)  #no longer exists

# unpack tuples
fruits=("apple","banana","cherry")
(green,yellow,red)=fruits
print(green,yellow,red)

fruits1=("apple","banana","cherry","prince","jain")
(green,yellow,*red)=fruits1
print(green,yellow,red)

fruits1=("apple","banana","cherry","prince","jain")
(green,*yellow,red)=fruits1
print(green,yellow,red)
i=0
while(i<len(fruits1)):
  print(fruits1[i])
  i+=1
  