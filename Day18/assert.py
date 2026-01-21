def sqr(x):
  return x+x
assert sqr(2)==4,"Logical error"
assert sqr(3)==9,"Logical error"
assert sqr(4)==16,"Logical error"

def sqr(x):
  return x+x
try:
    assert sqr(2) == 4, "Error! Result should be 4."
except AssertionError as err:
    print (err)
else:
    print ("Case 1 Passed!")

try:
    assert sqr(3) == 9, "Error! Result should be 9."
except AssertionError as err:
    print (err)
else:
    print ("Case 2 Passed!")

try:
    assert sqr(4) == 16, "Error! Result should be 16."
except AssertionError as err:
    print (err)
else:
    print ("Case 3 Passed!")