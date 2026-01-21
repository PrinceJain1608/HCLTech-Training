#1
l=[1,2,3,4]
l.append(5)
print(len(l))

#2
l1=[1,2,3,4]
l2=l1*2
print(l2)

#3
l1=[1,2,3,4]
l1.insert(2,5)
print(l1)

#4
l1=[1,2,3,4]
l1.remove(4)
print(l1)

#5
l1=[2,3,4,56]
a=l1.pop()
print(a)

#6
l1=[1,2,3,4]
print(l1[-1])

#7
l1=[1,2,3,4]
summ=0;
for i in range(len(l1)):
  summ+=l1[i]
print(summ)

#8
l1=[1,2,3,4]
l1.clear()
print(l1)

#9
l1=[5,4,3,1]
l1.sort()
print(l1)

#10
l1=[4,5,6,7,8,9]
print(l1[2:6])

#11
l=[1,2,3,4,5]
x=[i*i for i in l]
print(x)

#12
l=[1,2,3,4,5,67,8]
x=[i for i in l if i%2==0]
print(x)

#13
l=[1,2,3,4,88]
print(max(l))

#14
l=[1,2,3,4,5]
l1=[5,7,89,76]
l.append(4)
l1.extend(l)
print(l)
print(l1)

#15
l=[3,4,6,4,3]
print(l.index(6))

#16
s="prince"
print(len(s))

#17
s="prince"
s1=" jain"
print(s+s1)

#18
s="hi "
print(s*5)

#19
s='''hello
my name
iss
prince '''
print(len(s))

#20
age=21
print(f"my age is {age}")

#21
s="prince"
print(s[0])

#22
s="prince"
print(s[-1])

#23
s="prince"
print(s[1:4])

#24
s="prince"
print(s[::-1])

#25
s="prince"
a=s.upper()
print(a)

#26
s="prince"
a=s.lower()
print(a)

#27
s="prince jain"
a=s.count("a")
print(a)


#28
s="prince hello"
a=s.replace("hello","jain")
print(a)

#29
s="    prince  jain  "
print(s.strip())

#30
s="prince"
a=s.find("p")
print(a)