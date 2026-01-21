x=lambda a:a+10
print(x(5))

x=lambda a,b:a*b
print(x(3,4))

def fun(n):
  return lambda a:a*n
b=fun(5)
print(b(11))

num=[1,2,3,4,5]
x=list(map(lambda a:a*a,num))
print(x)

odd=list(filter(lambda x:x%2!=0,num))
print(odd)

students=[("prince",21),("Lakshya",22)]
sorted_students=sorted(students,key=lambda x:x[1])
print(sorted_students)

