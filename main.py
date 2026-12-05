import numpy as np

#분해할 행렬
A = np.array(
    [[-1, -2, -1],
    [2, 8, 2], 
    [-2, -3, -1]]
)

def LU(A):
    n = len(A)
    Ls = np.eye(n) #여기다가 L들 넣을거
    

    for i in range(n): #i는 0~n-1(가로 인덱스라 생각)
        pivot = A[i][i]
        if pivot == 0:
            raise ValueError("LU분해할 수 없는 행렬")
        for j in range(i+1, n):
            E = np.eye(n)
            c = A[j][i] / pivot
            E[j] = E[j] - c*E[i]
            Ls = E @ Ls
            A[j] = A[j] - c*A[i] # 똑같이 A에다가도 적용


    L = np.linalg.inv(Ls)
    U = A

    return L, U
       
def solve(L, U, b):
    n = len(b) #미지수 개수
    a = np.array([])
    
    for i in range(n):
        E = L[i] 
        right = 0
        for j in range(len(a)):
            right += E[j] * a[j]

        y = (b[i] - right) / E[i]
        a = np.append(a, y)

    Y = a

    xyz = np.array([])

    for i in range(n-1, -1, -1):
        E = U[i]
        right = 0
        for j in range(len(xyz)-1, -1, -1):
            right += E[i+j-1] * xyz[j]

        w = (Y[i] - right) / E[i]
        xyz = np.append(w, xyz)

    return xyz

"""
L, U = LU(A) 
b = np.array([[6], [4], [3]])
X = solve(L, U, b)

print(X)
"""