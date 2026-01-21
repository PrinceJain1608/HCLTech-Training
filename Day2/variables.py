s="my name is prince jain"
print(s,type(s))

a=299999999999999999222222222222222222222222299999999999922
print(a,type(a))

f=3.1234
print(f,type(f))
f1=1e3
print(f1,type(f1))

b=True
print(b,type(b))

c=1+6j
print(c,type(c))

l=[6,5,4]
print(l,type(l))
l1=[4,5,[6,33,2,[3,4]],2]
print(l1,type(l1))
l2=["prince",4]
print(l2,type(l2))
print(type(l2[0]))

t=(3,4,5)
print(t,type(t))
t1=(3,(),4,5,"prince")
print(t1,type(t1))
print(type(t1[1]))

r=range(10)
print(list(r),type(r))
r1=range(6,3)
print((r1),type(r1))

d={"name":"prince", "age":21}
print(d,type(d))

s={4,3,4,1,"prince","prince"}
print(s,type(s))
s1=frozenset({2,7,4,4})
print(s1,type(s1))

b1=True,False
print(b1,type(b1))

byt=b"prince jain"
print(byt,type(byt))
byteArr=bytearray(byt)
byteArr[0]=80
print(byteArr,type(byteArr))
memory=memoryview(b"prince")
print(memory,type(memory))

x=None
print(x,type(x))

