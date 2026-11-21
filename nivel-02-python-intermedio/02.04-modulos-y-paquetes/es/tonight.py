import math
import random
from datetime import date

from utils import format_duration

movies = ["Matrix", "Titanic", "Coco", "Alien", "Up"]
total = 136 + 194 + 105 + 117 + 96

pick = random.choice(movies)
day = date.today().strftime("%A")
print(f"Hoy es {day} y toca: {pick}")
print("Las cinco seguidas:", format_duration(total))
print("Reserva", math.ceil(total / 60), "horas")
