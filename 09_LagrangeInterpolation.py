def lagrange(x, y, interp_pt):
    sum = 0
    for i in range(len(x)):
        term = y[i]
        for j in range(len(x)):
            if i != j:
                term *= (interp_pt-x[j])/(x[i]-x[j]) #main formula
        sum += term
    return sum
x = [1, 2, 3, 4]
y = [1, 4, 9, 16]
print(lagrange(x, y, 2.5))