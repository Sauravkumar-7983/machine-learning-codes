import numpy as np 
import .random.cpython-313 



#random integer
print("random integer")
arr = np.random.randint(1, 10, size=5)
print(arr)

#random floats
print("random integer")
arr = np.random.rand(5)
print(arr)

#2d random integer array
print("random integer")
arr = np.random.randint(1, 100, size=(3, 4))
print(arr)
 
 #random integer
print("random integer")
arr = np.random.rand(3, 2)
print(arr)

#3d random 
print("3drandom integer")
arr = np.random.randint(1, 10, size=(2, 3, 4))
print(arr)

#random floats
print("random integer")
arr = np.random.randn(4, 3)
print(arr)


#fixed random output (using seed)
print("using seed")
np.random.seed(42)
arr = np.random.randint(1, 10, size=5)
print(arr)
