def numeric_gradient(f, x, y, h=1e-5):
    gx = (f(x + h, y) - f(x, y)) / h
    gy = (f(x, y + h) - f(x, y)) / h
    return gx, gy


def f(x, y):
    return (x - 3) ** 2 + (y + 1) ** 2


x, y = 0.0, 0.0
for step in range(1, 4):
    gx, gy = numeric_gradient(f, x, y)
    x -= 0.1 * gx
    y -= 0.1 * gy
    print(f"paso {step}: x = {x:.3f}, y = {y:.3f}, altura = {f(x, y):.2f}")
