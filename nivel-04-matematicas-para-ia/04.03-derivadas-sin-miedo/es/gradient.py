def f(x, y):
    return (x - 3) ** 2 + (y + 1) ** 2


h = 1e-5
x, y = 0, 0
gx = (f(x + h, y) - f(x, y)) / h
gy = (f(x, y + h) - f(x, y)) / h
print("gradiente:", round(gx, 5), round(gy, 5))
print("para bajar:", round(-gx, 5), round(-gy, 5))
