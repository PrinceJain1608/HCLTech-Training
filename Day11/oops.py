class HCL:
  name="Prince"
  language="python"
  salary=100000
obj=HCL()
print(obj.name,obj.language,obj.salary)

class HCL:
  name="Prince"
  language="python"
  salary=100000
obj=HCL()
print(obj.name,obj.language,obj.salary)
obj1=HCL()
obj1.name="Lakshya"
print(obj1.name,obj1.language,obj1.salary)


class emp:
  name="Prince"
  language="python"
  salary=100000

  def info(self):
    print(f"the language of the {self.name} is {self.language}")

obj=emp()
obj.info()


class emp:
  name="Prince"
  language="python"
  salary=100000

  def info(self):
    print(f"the language of the {self.name} is {self.language}")

obj=emp()
obj.name="Lakshya"
obj.info()


class emp:
  name="Prince"
  language="python"
  salary=100000

  def info(self):
    print(f"the language of the {self.name} is {self.language}")
  def greet(self):
    print("Hello Prince")

obj=emp()
obj.info()
obj.greet()

class emp:
  name="Prince"
  language="python"
  salary=100000

  def info(self):
    print(f"the language of the {self.name} is {self.language}")
  @staticmethod   #if not want to use self
  def greet():
    print("Hello Prince")

obj=emp()
obj.info()
obj.greet()

class emp:
  name="Prince"
  language="python"
  salary=100000

  def __init__(self):   # Dunder method
    print("I am a  constructor")
  def info(self):
    print(f"the language of the {self.name} is {self.language}")
  @staticmethod   #if not want to use self
  def greet():
    print("Hello Prince")

obj=emp()
obj.info()
obj.greet()

#file handling
with open("file.txt", "r") as f:
    a = int(f.readline())
    b = int(f.readline())
ans = a * b
with open("output.txt", "w") as f:
    f.write("result = " + str(ans))

class Programmers:
    def __init__(self, *args):
        print("Information of the employees working in Microsoft")
        self.names = args

    def show(self):
        for name in self.names:
            print(name)

obj = Programmers("Prince", "Lakshya", "Rahul Sir")
obj.show()

class calculator:
   def __init__(self,n):
      self.n=n
   def square(self):
      return "The square is ",(self.n * self.n)
   def cube(self):
      return "The cube is ",(self.n * self.n *self.n)
cal=calculator(9)
print(cal.square())
print(cal.cube())

class hello:
   a=4
obj=hello()
print(obj.a)
obj.a=0
print(obj.a)
print(hello.a)

class a:
   @staticmethod
   def greet():
      print("hELLO pRINCE")
obj=a()
obj.greet()

import random
class train:
   def __init__(self):
      print("WELCOME TO INDIAN RAILWAYS")
   def book(self,n):
      self.n=n
      print("The Train number is ",self.n)
   def status(self,n):
      self.n=n
      print("Total seats you want to book is/are ",self.n)
   def fare(self,n):
      self.n=n
      print("Your total fare is ",self.n)
t=train()
t.book(12196)
t.status(3)
t.fare(random.randint(500,600))


   