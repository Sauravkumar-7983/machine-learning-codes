import numpy as np
arr1 = np.array([1, 2, 3, 4, 5, 6])
arr2 = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8]])

#print(np.hsplit(arr1, 2))

#print(np.split(arr1, 3))

print(np.hsplit(arr2, 2))
print(np.vsplit(arr2, 2))

arr = np.array([[[1,2,3],
                 [4,5,6]]])

print(np.dsplit(arr, 3))
