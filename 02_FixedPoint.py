x = 1.25
y = 0.75
scale = 2**2
a = int(x * scale)
b = int(y * scale)
add = (a + b) / scale
multiply = (a * b) / scale**2
print(add)
print(multiply)

#Fixed-point arithmetic represents fractional numbers as integers using a fixed scaling factor. Arithmetic operations are performed on these integers, and the results are converted back into fractional numbers.
#convert decimals into integers → perform calculations → convert back to decimals