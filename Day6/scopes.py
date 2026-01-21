def fun():
  #local variable
  n=300
  print(n)
fun()

def fun():
  #local variable
  n=300
  print(n)
fun()
#print(n) error

def f():
  print(s)
s="HCL"
f()

def f():
  s="HCL"
  print(s)
s="welcome"
f()
print(s)

a=1
def f():
  print(a)
def g():
  a=2
  print(a)
def h():
  global a
  a=3
  print(a)
print(a)
f()
print(a)
g()
print(a)
h()
print(a)

# nonlocal overwrites the global variable

def outer():
  a=5
  def inner():
    nonlocal a
    a=10
  inner()
  print(a)
outer()

def outer():
    a = 44
    b = 33

    def inner():
        nonlocal a
        a = 10

        print(a)

        def sub_inner():
            nonlocal a
            a = 15
            b = 10
            print(a, b)
        sub_inner()
        print(a)

    inner()
    print(a, b)

outer()

def f():
   global x
   x=300
print(x)

# DECORATORS

def changecase(func):
   def myinner():
      return func().upper()
   return myinner
@changecase
def myfun():
   return "Hello Prince"
print(myfun())
   
def changecase(func):
   def myinner():
      return func().lower()
   return myinner
@changecase
def myfun():
   return "Hello Prince"
print(myfun())

def changecase(func):
   def myinner():
      return func().lower()
   return myinner
@changecase
def myfun():
   return "Hello Prince"

@changecase
def myfunc():
   return "Lakshya MitTAL"
print(myfun())
print(myfunc())

def changecase(func):
   def myinner(x):
      return func(x).upper()
   return myinner
@changecase
def myfunction(name):
   return "Hello "+name
print(myfunction("Prince"))

def changecase(func):
   def myinner(x):
      if(x<=0): return 1
      else:
         return x*myinner(x-1)
      return func(x)
   return myinner
@changecase
def myfunction(x):
   return x
print(myfunction(5))

def make_pretty(func):

    def inner():
        print("I got decorated")
        func()
    return inner

@make_pretty
def ordinary():
    print("I am ordinary")

ordinary()

# def changecase(func):
#    def myinner(*args,**kwargs):
#       return func(*args,**kwargs).upper()
#    return myinner

def changeCase(func):
    def myinner():
        return func().upper()
    return myinner


def aggreeting(func):
    def myinner():
        return "Hello " + func() + " Have a good day!"
    return myinner


def dynamic(func):
    def get():
        x = input("give your name : ")
        l = len(x)
        print("Length:", l)
        return x    
    return get


@changeCase
@aggreeting
@dynamic
def myfunc():
    return ""
  
print(myfunc())

#preserving function metadata

def fun():
   return "prince"
print(fun.__name__)