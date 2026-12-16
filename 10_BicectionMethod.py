def f(x):
    return x**2 - 2
a = 1
b = 2
if f(a)*f(b) >= 0:
    print("Invalid interval")
else:
    while abs(b-a) > 0.000001:
        c = (a+b)/2
        if f(c) == 0:
            break
        elif f(a)*f(c) < 0:
            b = c
        else:
            a = c
    print("Root:", c)