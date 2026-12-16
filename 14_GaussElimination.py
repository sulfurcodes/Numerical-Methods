import numpy as np
import sys
n = int(input("Enter number of unknowns: "))
a = np.zeros((n, n+1))
x = np.zeros(n)
# Input
for i in range(n):
    for j in range(n+1):
        a[i, j] = float(input())
# Gauss elimination
for i in range(n):
    if a[i, i] == 0:
        sys.exit("Division by zero")
    for j in range(i+1, n):
        ratio = a[j, i]/a[i, i]

        for k in range(n+1):
            a[j, k] -= ratio*a[i, k]
# Back substitution
for i in range(n-1, -1, -1):
    x[i] = a[i, n]
    for j in range(i+1, n):
        x[i] -= a[i, j]*x[j]
    x[i] /= a[i, i]
print("Solution:", x)