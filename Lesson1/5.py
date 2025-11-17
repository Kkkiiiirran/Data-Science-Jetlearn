# reshaping
import numpy as np



arr = np.array([1,2,3,4,5,6])
reshaped_arr = arr.reshape(2,3)
print(reshaped_arr)

# does not reuturn a copy rather a view

# flattening

# revel -->view (modifies original)
# flatten --> copy

ravelled = reshaped_arr.ravel()
flattened_arr = reshaped_arr.flatten()
print(ravelled)
print(flattened_arr)

 
