class A:
  pass
obj=A()
print(A.__mro__)  

print(help(int))

'''
types of bugs
1 syntax error
2 runtime error
3 logical error
'''
def fun(a,b):
  return a/b
try:
  print(fun(4,0))
except ZeroDivisionError as e:
  print(e)
print("Prince")

a=[10,20,30,40,50]
try:
  print(a[5])
except IndexError:
  print("Index Error")
print("Prince")

a=[10,20,30,40,50]
try:
  print(a[0])
except IndexError:
  print("Index Error")
else:
  print("Prince")


try:
  a=int(input("enter first value:"))
  b=int(input("enter second value:"))
  ans=a/b
except ZeroDivisionError:
  print("divide by zero error")
except TypeError:
  print("Invalid type")
except ValueError:
  print("invalid value")
else:
  print(ans)
print("Prince Jain")

try:
  l=[1,2,3,4]
  print(l[5])
  with open("xyz.txt","r") as f:
    print(f.read())
  for i in range(5):
    print("hii")
except IndexError:
  print("index not allowed")
except FileNotFoundError:
  print("no file exits")
except IndentationError:
  print("indentation")

try:
  for i in range(5):
    print(i)
except IndentationError:
  print("indentation error")
except SyntaxError:
  print("sysntax")


# finally try ke bina nhi chalta

try:
  print("hello")
finally:
  print("44")


# Nested Try-Except

try:
    # ans = 10/0        # not here
    try:
        dict = {
            101 : 'a',
            102 : 'b'
        }
        ans1 = dict[105]
    except KeyError:
        print ("Invalid Key")
    else:
        print (ans1)
    
    ans = 10/0
except ZeroDivisionError:
    print ("Divide by zero not allowed")

else:
    print (ans)

age=int(input("enter number:"))
if age<=0:
  raise ValueError("age below 0")

age=int(input("enter age:"))
try:
  if age<=0:
    raise ValueError("age below")
except ValueError as e:
  raise A("RAm RAm saa")
  print(e)


try:
  age=int(input("enter age:"))
  if age<=0:
    raise ValueError("invalid age")
except Exception as e:
  print(e)
print("Hello")

class AgeERROR(Exception):
  def __init__(self, *args):
    super().__init__(*args)
age=int(input("enter age "))
if age<=0:
  raise AgeERROR