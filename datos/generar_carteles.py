"""Carteles sintéticos para el nivel 6: 1.200 «carteles» de 224 × 224 en 4 géneros, dibujados con PIL.

    uv run python datos/generar_carteles.py

Salida: datos/carteles/{train,val,test}/{horror,comedy,scifi,romance}/NNNN.png (70/15/15 %).
Las carpetas se llaman en inglés en los dos idiomas (son identificadores); en el vídeo se traducen.
Cada género tiene un estilo propio, pero con mucha variación y algo de mezcla entre géneros (un cartel de
terror con algún corazón, uno de comedia de noche...), para que el problema no sea trivial.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

AQUI = Path(__file__).parent / "carteles"
GENEROS = ["horror", "comedy", "scifi", "romance"]
POR_GENERO = 300
LADO = 224


def _col(base, var, rnd):
    return tuple(max(0, min(255, c + rnd.randint(-var, var))) for c in base)


def _fondo(d, arriba, abajo):
    for y in range(LADO):
        t = y / (LADO - 1)
        d.line([(0, y), (LADO, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(arriba, abajo)))


def _corazon(d, x, y, r, color):
    d.ellipse([x - r, y - r, x, y], fill=color)
    d.ellipse([x, y - r, x + r, y], fill=color)
    d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=color)


def _estrella(d, x, y, r, color):
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y - rr * math.sin(a)))
    d.polygon(pts, fill=color)


def _persona(d, x, y, h, color):
    d.ellipse([x - h * 0.12, y - h, x + h * 0.12, y - h * 0.76], fill=color)
    d.polygon([(x - h * 0.2, y), (x + h * 0.2, y), (x + h * 0.12, y - h * 0.74), (x - h * 0.12, y - h * 0.74)],
              fill=color)


def cartel(genero: str, rnd: random.Random) -> Image.Image:
    img = Image.new("RGB", (LADO, LADO))
    d = ImageDraw.Draw(img)
    # Con un 30 % de probabilidad, el fondo es el de otro género (los carteles reales también confunden)
    estilo_fondo = genero if rnd.random() > 0.30 else rnd.choice(GENEROS)
    if estilo_fondo == "horror":
        _fondo(d, _col((25, 20, 30), 15, rnd), _col((90, 10, 15), 30, rnd))
    elif estilo_fondo == "comedy":
        _fondo(d, _col((255, 220, 80), 30, rnd), _col((255, 140, 60), 40, rnd))
    elif estilo_fondo == "scifi":
        _fondo(d, _col((5, 10, 40), 10, rnd), _col((40, 60, 140), 40, rnd))
    else:
        _fondo(d, _col((255, 190, 210), 25, rnd), _col((200, 90, 140), 40, rnd))

    if genero == "horror":
        d.ellipse([150, 20, 200, 70], fill=_col((230, 230, 200), 20, rnd)) if rnd.random() < 0.6 else None
        for _ in range(rnd.randint(2, 5)):  # árboles secos
            x = rnd.randint(0, LADO)
            d.line([(x, LADO), (x + rnd.randint(-10, 10), rnd.randint(110, 170))], fill=(10, 10, 10), width=4)
        for _ in range(rnd.randint(3, 9)):  # gotas
            x = rnd.randint(10, 214)
            d.line([(x, 0), (x, rnd.randint(20, 90))], fill=_col((150, 0, 0), 30, rnd), width=rnd.randint(2, 5))
        if rnd.random() < 0.75:
            _persona(d, rnd.randint(70, 150), LADO - 10, rnd.randint(70, 120), (5, 5, 5))
    elif genero == "comedy":
        for _ in range(rnd.randint(4, 10)):  # confeti y globos
            x, y, r = rnd.randint(0, LADO), rnd.randint(0, 150), rnd.randint(5, 18)
            d.ellipse([x - r, y - r, x + r, y + r], fill=_col(rnd.choice([(230, 60, 60), (60, 160, 230),
                                                                          (80, 200, 90)]), 30, rnd))
        cx, cy, r = rnd.randint(80, 144), rnd.randint(110, 150), rnd.randint(30, 45)  # cara sonriente
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=_col((255, 240, 120), 15, rnd), outline=(40, 40, 40), width=3)
        d.arc([cx - r * 0.6, cy - r * 0.5, cx + r * 0.6, cy + r * 0.6], 20, 160, fill=(40, 40, 40), width=3)
        d.ellipse([cx - r * 0.4, cy - r * 0.4, cx - r * 0.2, cy - r * 0.15], fill=(40, 40, 40))
        d.ellipse([cx + r * 0.2, cy - r * 0.4, cx + r * 0.4, cy - r * 0.15], fill=(40, 40, 40))
    elif genero == "scifi":
        for _ in range(rnd.randint(20, 60)):  # estrellas
            x, y = rnd.randint(0, LADO), rnd.randint(0, LADO)
            d.point((x, y), fill=(255, 255, 255))
        if rnd.random() < 0.8:  # planeta con anillo
            x, y, r = rnd.randint(40, 180), rnd.randint(40, 120), rnd.randint(20, 45)
            d.ellipse([x - r, y - r, x + r, y + r], fill=_col((120, 80, 200), 50, rnd))
            d.arc([x - r * 1.6, y - r * 0.4, x + r * 1.6, y + r * 0.4], 0, 360, fill=(220, 220, 255), width=2)
        x = rnd.randint(60, 160)  # nave
        d.polygon([(x, 150), (x - 18, 200), (x + 18, 200)], fill=_col((200, 200, 210), 20, rnd))
        d.line([(x - 8, 205), (x - 8, 220)], fill=(255, 150, 40), width=4)
        d.line([(x + 8, 205), (x + 8, 220)], fill=(255, 150, 40), width=4)
    else:
        for _ in range(rnd.randint(2, 7)):
            _corazon(d, rnd.randint(20, 204), rnd.randint(20, 140), rnd.randint(8, 22), _col((220, 40, 80), 30, rnd))
        x = rnd.randint(80, 140)
        _persona(d, x - 18, LADO - 15, rnd.randint(80, 100), _col((60, 30, 50), 20, rnd))
        _persona(d, x + 18, LADO - 15, rnd.randint(70, 95), _col((60, 30, 50), 20, rnd))
    # Un detalle «prestado» de otro género, a veces
    if rnd.random() < 0.35:
        otro = rnd.choice([g for g in GENEROS if g != genero])
        x, y = rnd.randint(20, 200), rnd.randint(20, 200)
        if otro == "romance":
            _corazon(d, x, y, 12, (220, 40, 80))
        elif otro == "scifi":
            _estrella(d, x, y, 12, (255, 255, 255))
        elif otro == "comedy":
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 230, 90))
        else:
            d.line([(x, 0), (x, y)], fill=(150, 0, 0), width=4)
    # Franja del título (sin letras: el modelo no debe leer)
    y = rnd.choice([8, 190])
    d.rectangle([20, y, 204, y + 18], fill=_col((240, 240, 240), 15, rnd) if rnd.random() < 0.5 else (20, 20, 20))
    img = img.rotate(rnd.uniform(-4, 4), resample=Image.BILINEAR, fillcolor=(0, 0, 0))
    if rnd.random() < 0.3:
        img = img.filter(ImageFilter.GaussianBlur(rnd.uniform(0.5, 1.5)))
    return img


def main():
    rnd = random.Random(2026)
    for g in GENEROS:
        for i in range(POR_GENERO):
            parte = "train" if i < POR_GENERO * 0.7 else "val" if i < POR_GENERO * 0.85 else "test"
            carpeta = AQUI / parte / g
            carpeta.mkdir(parents=True, exist_ok=True)
            cartel(g, rnd).save(carpeta / f"{i:04d}.png", optimize=True)
    print(sum(1 for _ in AQUI.rglob("*.png")), "carteles en", AQUI)


if __name__ == "__main__":
    main()
