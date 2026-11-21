# Satisfacción (de 0 a 10) según la duración en minutos
def satisfaction(t):
    return 8 - (t - 110) ** 2 / 400


def derivative(f, x, h=0.001):
    return (f(x + h) - f(x)) / h


for t in [80, 110, 140]:
    print(t, satisfaction(t), round(derivative(satisfaction, t), 4))
