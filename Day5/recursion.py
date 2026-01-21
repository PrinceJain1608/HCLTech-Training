def fac(n):
  if(n<=1):
    return 1
  return n*fac(n-1)
print(fac(999))

def fun(n):
  n=n+5
  print(n)
  return n
n=5
a=fun(5)
print(a)

