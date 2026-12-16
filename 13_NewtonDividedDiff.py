import numpy as np
x = [1, 2, 3, 4]
y = [1, 4, 9, 16]
xp = 2.5
n = len(x)
d = np.zeros((n, n))
d[:, 0] = y
for j in range(1, n):
    for i in range(n-j):
        d[i, j] = (d[i+1, j-1] - d[i, j-1])/(x[i+j]-x[i])
result = y[0]
term = 1
for i in range(1, n):
    term *= xp-x[i-1]
    result += term*d[0, i]
print("Result:", result)