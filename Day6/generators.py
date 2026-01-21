def my_generator():
  yield 1
  yield 2
  yield 3
for value in my_generator():
  print(value)

def count(n):
  count=1
  while(count<=n):
    yield count
    count+=1
for num in count(5):
  print(num)

#difference between return and yield

def simple_gen():
  yield "Prince"
  yield "raj"
  yield "lakshya"
gen=simple_gen()
print(next(gen))
print(next(gen))
print(next(gen))

def echo_gen():
  while True:
    received=yield
    print("Received",received)
gen=echo_gen()
next(gen)
gen.send("Hello")
gen.send("World")

#close() method
def my_gen():
  try:
    yield 1
    yield 2
    yield 3
  finally:
    print("Generator closed")
gen=my_gen()
print(next(gen))
print(next(gen))
print(next(gen))
gen.close()