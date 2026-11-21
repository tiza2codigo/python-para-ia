# Satisfaction (0 to 10) by running time in minutes
def satisfaction(t):
    return 8 - (t - 110) ** 2 / 400


def derivative(f, x, h=0.001):
    return (f(x + h) - f(x)) / h


for t in [80, 110, 140]:
    print(t, satisfaction(t), round(derivative(satisfaction, t), 4))
