import numpy as np
arr=np.array([1,2,3,4,5,6,4,5,7,4,4])
x=np.searchsorted(arr,[1,2,3])
print(x)