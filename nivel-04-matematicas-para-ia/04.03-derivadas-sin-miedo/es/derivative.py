def f(x):
    return x ** 2


def derivative(f, x, h=0.001):
    return (f(x + h) - f(x)) / h


for x in [-2, 0, 1, 3]:
    print(x, round(derivative(f, x), 4), 2 * x)

for h in [1, 0.1, 0.001]:
    print(h, round(derivative(f, 3, h), 4))
