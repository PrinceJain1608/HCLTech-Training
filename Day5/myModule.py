def sum(a,b):
  return a+b

def name(student):
  return f"my name is {student}"

def hello():
  print("hello prince")
if __name__=="__main__":
  print("This is executed")
hello()


import requests
r=requests.get("https://www.linkedin.com/in/prince-jain-57a5a0218")
print(r.status_code)

import webbrowser
r="https://www.linkedin.com/in/prince-jain-57a5a0218"
webbrowser.open(r)

import sys

for p in sys.path:
  print(p)


