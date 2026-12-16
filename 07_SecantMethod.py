def f(x):
    return x**2 - 2
x0 = 1
x1 = 2
for i in range(100):
    x_new = x1 - f(x1)*(x1-x0)/(f(x1)-f(x0))
    if abs(x_new - x1) < 0.000001:
        break
    x0 = x1
    x1 = x_new
print("Root:", x_new)

#The Secant method is an iterative numerical technique used to find the approximate root of an equation using two initial guesses.
