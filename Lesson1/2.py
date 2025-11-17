import numpy as np

arr= [
    [1,2,3],
    [4,5,6],
    [7,8,9.4]
]
np_arr = np.array(arr)
print(np_arr)

# shape
print(np_arr.shape)

# size
print(np_arr.size)

# dimensions
print(np_arr.ndim)

# dtype 
print(np_arr.dtype)

int_arr = np_arr.astype(int)
print(int_arr)