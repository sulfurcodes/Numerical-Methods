import numpy as np
x = [0, 1, 2, 3]
y = [1, 2, 5, 10]
xp = 1.5
n = len(x)
d = np.zeros((n, n))
d[:, 0] = y
for j in range(1, n):
    for i in range(j, n):
        d[i, j] = d[i, j-1] - d[i-1, j-1]
p = (xp-x[n-1])/(x[1]-x[0])
result = y[n-1]
term = 1
for i in range(1, n):
    term *= (p+i-1)/i
    result += term*d[n-1, i]
print("Result:", result)