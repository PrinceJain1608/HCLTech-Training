# Hiding the implementation details
class car:
  def __init__(self):
    self.accelerate=False
    self.brk=False
    self.clutch=False
  def start(self):
    self.clutch=True
    self.accelerate=True
    print("Car Started...")
  def stop(self):
    self.brk=False
car1=car()
print(car1.accelerate)
car1.start()
print(car1.accelerate)
car1.stop()

# wrapping data and functions into a single unit

#using delete
class student:
  def __init__(self,name):
    self.name=name
s1=student("HCL STUDENTS")
print(s1)
del s1
# print(s1)

# Private
class bank:
  def __init__(self,acc_no,acc_pass):
    self.acc_no=acc_no
    self.__acc_pass=acc_pass
  def reset_pass(self):
    print(self.__acc_pass)
a=bank(1234,"abcd")
print(a.acc_no)
#print(a.__acc_pass)
a.reset_pass()
