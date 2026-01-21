se={True,True,1,1,2,False,0,-1,False,None}
print(se)

class CustomSet:
    def __init__(self):
        self.items = {}

    def add(self, value):
        key = (type(value), value)  # (type, value) makes True ≠ 1
        self.items[key] = value

    def __repr__(self):
        return "{" + ", ".join(map(str, self.items.values())) + "}"

# Usage
s = CustomSet()
s.add(True)
s.add(1)
s.add(0)
s.add(False)
s.add(None)
s.add(2)
s.add(-1)

print(s)


se.add("kiwi")
print(se)

se={True,True,1,1,2,False,0,-1,False,None}
t=(1,2,3,4,5)
l=[4,3,2,9]
se.update(t)
se.update(l)
print(se)

se.remove(True)
print(se)
se.discard(True)
print(se)
se.pop()
print(se)
#del se
#se+=se  error


s1={True,True,1,1,2,False,0,-1,False,None}
s2={1,2,3,True,"true"}
# s3 = s1.union(s2)
# print(s3)
s1 = s1.union(s2)
print(s1)
s1=s1|s2
print(s1)
s1=s1&s2  
s1.intersection(s2)
s2={1,2,3,True,"true"}
tt=(1,2,3,2)
s2.update(tt)
print(s2)

ss={1,2,3,4,45}
for i in range(10):
    print(ss)
print()
ss.add(99)
for i in range(10):
    pass
ss.discard(99)
for i in range(10):
    print(ss)

sss={1,2,3,4,5}
print(sss)

s1={True,True,1,1,2,False,0,-1,False,None}
s2={1,2,3,True,"true"}
s3=s1.symmetric_difference(s2)

print(s3)