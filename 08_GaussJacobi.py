x = y = z = 0
for i in range(20):
    x1 = (12-y-z)/10
    y1 = (13-2*x-z)/10
    z1 = (14-2*x-2*y)/10
    x = x1
    y = y1
    z = z1
print("x =", round(x, 4))
print("y =", round(y, 4))
print("z =", round(z, 4))

#The Gauss-Jacobi method is an iterative numerical technique used to solve a system of simultaneous linear equations.