class student:
  name="Prince"
  age=21
  def hello(self):
    print("Hello")
    print(id(self))
    
obj=student()
print(obj.name)
print(id(obj.name))
print(id(obj.age))
print(id(student))
print(type(obj))

class human:
  cnt=0
  def __init__(self,name,age,salary):
    self.name=name
    self.age=age
    self.salary=salary
    human.cnt+=1
    print("cnt:",self.cnt)
obj=human("prince",21,21333)
print(obj.name,obj.age,obj.salary)
obj=human("hello",21,21333)

class human:
    cnt = 0
    data = []

    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def greet(self):
        print(f"Hey {self.name}, hii how are you")

        human.cnt += 1
        human.data.append([self.name, self.age, self.salary])

        # Append data with count
        with open("Human_info.txt", "a") as f:
            f.write(
                f"Count: {human.cnt}, "
                f"Name: {self.name}, "
                f"Age: {self.age}, "
                f"Salary: {self.salary}\n"
            )


obj = human("Prince", 21, 2222)
obj.greet()

obj1 = human("Lakshya", 34, 54443333)
obj1.greet()

print(human.cnt)
print(human.data)


# inheritance
#single inheritance
class car:
   @staticmethod
   def start():
      return "Car Starts"
   @staticmethod
   def stop():
      return "Car Stops"
class BMW(car):
   def __init__(self,name):
      self.name=name
e1=BMW("S200")
print(e1.name)
print(e1.start(),e1.stop())

#multilevel
class car:
   @staticmethod
   def start():
      return "Car Starts"
   @staticmethod
   def stop():
      return "Car Stops"
class BMW(car):
   def __init__(self,brand):
      self.brand=brand
class s200(BMW):
   def __init__(self,type,brand):
      super().__init__(brand)
      self.type=type
e1=s200("Petrol","s200")
print(e1.brand)
print(e1.type)
print(e1.start(),e1.stop())

#multiple
class A:
   varA="welcome to class A"
class B:
   varB="welcome to class B"
class C(A,B):
   varC="welcome to class C"
c=C()
print(c.varA,c.varB,c.varC)

# Herarichial

class parent:
   def fun1(self):
      print("parent class")
class child1(parent):
   def fun2(self):
      print("child1")
class child2(parent):
   def fun3(self):
      print("child2")

# Hybrid inheritance
# single/multilevel + multiple

# class car:
#    def __init__(self,type):
#       self.type=type
#    @staticmethod
#    def start():
      
class students:
   name="Hello"
   def changeName(self,name):
       self.__class__.name="Prince"
      # self.__class__.name=name
p1=students()
p1.changeName("XYZ")
print(p1.name)
print(students.name)

class student:
  def __init__(self,phy,chem,maths):
     self.phy=phy
     self.chem=chem
     self.maths=maths
     self.percentage=str((self.phy+self.chem+self.maths)/3)+"%"
  @property
  def changepercent(self):
     return str((self.phy+self.chem+self.maths)/3)+"%"
student1=student(99,88,97)
print(student1.percentage)
student1.phy=66
print(student1.changepercent)

# operator overloading
class complex:
   def __init__(self,real,img):
      self.real=real
      self.img=img
   def showNumber(self):
      print(self.real,"i +",self.img,"j")
   def add(self,num3):
      newReal=self.real+num3.real
      newImg=self.img+num2.img
      return complex(newReal,newImg)
num1=complex(1,3)
num1.showNumber()
num2=complex(4,6)
num2.showNumber()
num4=num1.add(num2)
num4.showNumber()