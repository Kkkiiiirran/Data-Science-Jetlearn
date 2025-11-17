import numpy as np

# indexing
# slicing
# fancy indexing
# boolean masking/filtering

arr = [1,2,3,4,5,6,7,8,9]
arr = np.array(arr)

print(arr[0])

print(arr[1::2])
print(arr[::-1])

# fancy index
print(arr[[0,2,4]])

# filtering/boolean masking
print(arr[(arr > 3) | (arr< 6)])