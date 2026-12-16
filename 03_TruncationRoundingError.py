import numpy as np
# Truncation
x = 0.1
y = 0.2
z = x + y
print("Actual result:", z)
print("Truncated:", np.trunc(z))

# Rounding
x = 0.123456
y = round(x, 2)
print("Actual result:", x)
print("Rounded:", y)

#Truncation: Removing digits beyond a certain point without modifying the remaining digits
#Approximating a number to a specified precision by adjusting the last retained digit based on the discarded digits