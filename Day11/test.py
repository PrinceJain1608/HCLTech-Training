class emp:
  def fun(self,salary):
    print( salary*12)
obj=emp()
obj.fun(25000)

class student:
  a=5
  def instance(self,marks):
    print(self.a+self.marks)
s=student()
s.instance(80)

class area:
  def square(self,n):
    print(self.n*self.n)
a=area()
a.square(6)

class rectangle:
  def __init__(self,l,b):
    self.l=l
    self.b=b
  def area(self):
    print(self.l*self.b)
a=rectangle(10,5)
a.area()

class counter:
  a=7
  def value(self,n):
    print(self.a+self.n)
b=counter()
b.value(3)
