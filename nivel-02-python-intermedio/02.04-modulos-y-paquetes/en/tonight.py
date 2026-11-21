import math
import random
from datetime import date

from utils import format_duration

movies = ["The Matrix", "Titanic", "Coco", "Alien", "Up"]
total = 136 + 194 + 105 + 117 + 96

pick = random.choice(movies)
day = date.today().strftime("%A")
print(f"Today is {day}. Tonight's pick: {pick}")
print("All five back to back:", format_duration(total))
print("Block off", math.ceil(total / 60), "hours")
