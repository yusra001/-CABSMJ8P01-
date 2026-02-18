import numpy as np

# 1D array
arr = np.array([10, 20, 30, 40, 50])

print("1D Array:", arr)

# Indexing - first element
print("First element:", arr[0])

# Slicing - first three elements
print("First three elements:", arr[0:3])

# 2D array
arr_2d = np.array([[1, 2], [3, 4]])

print("\n2D Array:\n", arr_2d)

# 2D Indexing - element at row 1, column 0
print("Element at row 1, col 0:", arr_2d[1, 0])

# 2D Slicing - first row, all columns
print("First row:", arr_2d[0, :])
