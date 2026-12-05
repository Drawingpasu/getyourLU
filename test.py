from gau import *
from main import *
import numpy as np
from time import perf_counter as pc

A = np.array([
    [-1, -2, -1],
    [2, 8, 2], 
    [-2, -3, -1]
])

n_case = 90000
rd = np.random.default_rng(42)
B = rd.integers(-20, 21, size=(n_case, 3)) # 상수 값 범위는 -20~20의 정수임. 


start = pc()
for b in B:
    x1 = gauss_solve(A, b)
    #print(x1)
time1 = pc() - start

print("-----------------------------------------------------------------")
L, U = LU(A)

start = pc()
for b in B:
    x2 = solve(L, U, b)
    #print(x2)
time2 = pc() - start

print(f"시행 때마다 가우스 소거: {time1:.6f}")
print(f"LU 분해 결과 이용: {time2:.6f}")



