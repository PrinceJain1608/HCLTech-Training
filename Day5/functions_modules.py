def hello(name,endling):
  print("hii",name,endling)
  
hello("Prince","how are you")
a=hello("lakshya","hii cutie")
print(a)  #None

def hello(name,endling):
  print("hii",name,endling)
  return "OK"
  
hello("Prince","how are you")
a=hello("lakshya","hii cutie")
print(a) 

def hello(name,endling="defualt value"):
  print("hii",name,endling)
  
hello("Prince","how are you")
hello("lakshya")

def hello(name,endling="defualt value"):
  print(f"hii {name} how can i assist you!! and {endling}")
  
hello("Prince","how are you")
hello("lakshya")


def hello(name,endling):
  print("name:",name)
  print("ending:",endling)
  
hello("Prince","how are you")
a=hello("lakshya","hii cutie")


def funn(*n):
  a=sum(n)
  print(a)
funn(3,4,32,2,4,5,5)

def greet(*hii,name,msg):
  print(hii,msg,name)
greet(4,msg="hello",name="prince")

def example(a,b,*args,name="prince",**kwargs):
  print(a,b)
  print(args)
  print(name)
  print(kwargs)
example(1,2,3,4,5,6,name="Jain",age=21,address="Agra",data=True)

def add(a,b):
  return (a+b) 
print(add(4,3))

def fun():
  name="HCL"
  age=25
  return {name:age}
#name,age=fun()
print(fun())

def fun1(msg):
  def fun2():
    return f"mssg {msg}"
  return fun2
fun3=fun1("HCL")
print(fun3)
print(id(fun3))

import math as m
print(m.factorial(5))