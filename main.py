import numpy as np
import time

#Performing Creation of an array
arr = np.array([1,2,3,4,5,6])
print("Array:", arr)

#Performing Indexing & slicing
print("First element:", arr[0])
print("Slice:", arr[1:4])

#Performing Math operations
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Max:", np.max(arr))

#Performing Reshape
reshaped = arr.reshape(2,3)
print("Reshaped:\n", reshaped)

#Performing Broadcasting
broadcast = reshaped + 10
print("After broadcasting:\n", broadcast)

#Performing Save & load
np.save("array.npy", arr)
loaded = np.load("array.npy")
print("Loaded array:", loaded)

#Performance comparison
py_list = list(range(1000000))
np_array = np.arange(1000000)

start = time.time()
[x+1 for x in py_list]
print("Python list time:", time.time()-start)

start = time.time()
np_array + 1
print("NumPy time:", time.time()-start)
