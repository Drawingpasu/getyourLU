import numpy as np

def gauss_solve(A, b):
    b = np.array(b, dtype=float).reshape(-1)
    M = np.column_stack((A, b)) #첨가행렬
    n = len(A)

    for i in range(n):
        pivot = M[i][i]
        if pivot == 0:
            raise ValueError("피벗이 0이라서 행교환 필요...")

        for j in range(i + 1, n):
            c = M[j][i] / pivot
            M[j] = M[j] - c * M[i] #우변도 같이 계산

    xyz = np.zeros(n)

    for i in range(n - 1, -1, -1):
        right = 0
        for j in range(i + 1, n):
            right += M[i][j] * xyz[j]

        xyz[i] = (M[i][-1] - right) / M[i][i]

    return xyz