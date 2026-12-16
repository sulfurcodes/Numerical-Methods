def f(x):
    return x**2 - 2
def df(x):
    return 2*x
x = 1.5
for i in range(100):
    x_new = x - f(x)/df(x)
    if abs(x_new - x) < 0.000001:
        break
    x = x_new
print("Root:", x_new)

#The Newton-Raphson method is an iterative numerical technique used to find the approximate root of an equation using its derivative
#Here we are doing fx = x^2 - 2 and df(x) = 2x 