import math
def taylor_series(x, n):
    sum = 0
    for i in range(n + 1):
        sum += x**i / math.factorial(i)
    return sum
print(taylor_series(1, 5))

#Taylor series is a mathematical method used to approximate a function as an infinite sum of terms involving its derivatives.
#isme we're just doing sum of all x^i/i!