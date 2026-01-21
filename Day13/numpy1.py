import numpy as np
arr=np.array([1,2,3,4,7])
print(arr)
print(type(arr))

print(np.__version__)
arr=np.array(42)
print(arr)

import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(arr)

a=np.array(42)
arr=np.array([[1,2,3],[4,5,6]])

print(a.ndim)
print(arr.ndim)

arr=np.array([1,2,3,4],ndmin=5)
print(arr)
print(arr.ndim)

import numpy as np
arr=np.array([1,2,3,4])
print(arr[2]+arr[3])

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9]])
print(arr[0,1])  # 2nd element on 1st row

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9],[5,7,8,9]])
print(arr[1,3])
print(arr[1,-1])
print(arr[1,1:4])
print(arr[0:2,2])
print(arr[0:2,1:4])

print(type(arr))
print(arr.dtype) # int64    <class 'numpy.ndarray'>
# slicing

import numpy as np
arr=np.array([1,2,3,4],dtype="S")
print(arr)
print(arr.dtype)
print(np.int16)

arr=np.array([1.1,2.1,3.1])
newArr=arr.astype("i")
print(newArr)
print(newArr.dtype)

# difference between copy and view

import numpy as np
arr=np.array([1,2,3,4])
x=arr.copy()  # will not affect other array
arr[0]=42
print(arr)
print(x)
print(id(arr))
print(id(x))

import numpy as np
arr=np.array([1,2,3,4])
x=arr.view()  # will affect both original and copy arrays
arr[0]=42
print(arr)
print(x)
print(id(arr))
print(id(x))

import numpy as np
arr=np.array([1,2,3,4,5])
x=arr.copy()
y=arr.view()
print(x.base)
print(y.base)
print(id(x.base))
print(id(y.base))
print(type(x.base))

import numpy as np
arr=np.array([[1,2,3,4],[3,4,5,5]],ndmin=5)
print(arr.shape)
print(arr)

# reshaping from 1-d to 2-d

import numpy as np
arr=np.array([1,2,3,4,5,6,7,8])
newArr=arr.reshape(4,2)
print(newArr)
print(arr.shape)
print(arr)

import numpy as np
arr=np.array([x for x in range(1,21)])
newArr=arr.reshape(2,5,2)
print(newArr)

import numpy as np
arr=np.array([x for x in range(1,9)])
print(arr.reshape(2,4).base)  # view

import numpy as np
arr=np.array([x for x in range(1,9)])
newArr=arr.reshape(-1,2)
print(newArr)
newArr=arr.reshape(2,-1,2)
print(newArr)

arr=np.array([[1,2,3,4],[6,7,8,9],[5,7,8,9]])
newArr=arr.reshape(-1) # convert multidimensonal to 1D
print(newArr)

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9],[5,7,8,9]])
for x in arr:
  print(x)

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9],[5,7,8,9]])
for x in arr:
  for y in x:
    print(y)

import numpy as np
arr=np.array([[1,2,3,4],[6,7,8,9]],[[5,7,8,9],[1,2,3,4]])
for x in arr:
  for y in x:
    for z in y:
      print(z)

# nditer is used to traverse on each element in array in multiDimensional

import numpy as np
arr=np.array([1,2,3,])
for x in np.nditer(arr,flags=["buffered"],op_dtypes=["S"]):
  print(x)

import numpy as np
arr=np.array([[[1,2,3,4],[6,7,8,9]],[[5,7,8,9],[1,2,3,4]]])
for idx,x in np.ndenumerate(arr):
  print(idx,x)

import numpy as np
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
arr=np.concatenate((arr1,arr2))
print(arr)

import numpy as np
arr1=np.array([[1,2,3],[7,8,9]])
arr2=np.array([[4,5,6],[10,11,12]])
arr=np.concatenate((arr1,arr2),axis=1) #when axis=1. number of rows must match
print(arr)

import numpy as np
arr1=np.array([[1,2,3],[7,8,9]])
arr2=np.array([[4,5,6],[10,11,12]])
arr=np.concatenate((arr1,arr2),axis=0) #when axis=0. number of columns must be the same
print(arr)

arr=np.array([1,2,3,4,5,6])
newArr=np.array_split(arr,4)
print(newArr)
arr=np.array([1,2,3,4,5,6])
newArr=np.array_split(arr,4)
print(newArr[0])
print(newArr[1])
print(newArr[2])
print(newArr[3])

import numpy as np
arr1=np.array([[1,2,3],[7,8,9]])
newArr=np.array_split(arr,3,axis=1)
print(newArr)

import numpy as np
arr=np.array([1,2,3,4,5,6,4,5,7,4,4])
x=np.where(arr==4)
print(x)

import numpy as np
arr=np.array([1,2,3,4,5,6,4,5,7,4,4])
x=np.searchsorted(arr,4)
print(x)

import numpy as np
arr=np.array([1,2,3,4,5,6,4,5,7,4,4])
x=np.searchsorted(arr,[1,2,3])
print(x)
np.sort(arr)