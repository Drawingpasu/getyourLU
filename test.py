import numpy as np

A = np.array(
    [[-1, -2, -1],
    [2, 8, 2], 
    [-2, -3, -1]]
)

X = np.linalg.solve(A, np.array([[6], [4], [3]]))


print(X)
