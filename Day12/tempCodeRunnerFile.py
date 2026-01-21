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