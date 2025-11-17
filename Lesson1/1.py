import numpy as np

arr = [1,2,3,4,5]
d1_arr = np.array(arr)
print(d1_arr)

arr2 = [
    [1,2,3,4,5],
    [6,7,8,9,10],
    [11,12,13,14,15]
]

d2_arr = np.array(arr2)
print(d2_arr)

# arrange
range_arr = np.arange(1,10,2)
print(range_arr)

# ones
ones_arr = np.ones((3,2))
print(ones_arr)

# zeroes
zero_arr = np.zeros((3,5))
print(zero_arr)

# diagonal
diag_arr = np.eye(4)
print(diag_arr)

# fill with specific value
fill_arr = np.full((4,3),2)
print(fill_arr)