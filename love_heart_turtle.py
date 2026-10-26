"""
Love Heart & Languages Orbit
============================
A mathematical parametric love heart and orbital words visualizer
using Python Turtle Graphics.
"""

import turtle
import math
import random
from languages import LANGUAGES

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 800
BG_COLOR = "#08030d"

def heart_x(t, scale=15):
    return scale * (16 * (math.sin(t) ** 3))

def heart_y(t, scale=15):
    return scale * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))

def main():
    screen = turtle.Screen()
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.bgcolor(BG_COLOR)
    screen.title("❤️ Glowing Love Heart & 100 Languages Orbit ❤️")
    screen.tracer(0, 0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(2)

    # 1. Background stars and sparkling dust
    random.seed(101)
    for _ in range(80):
        t.penup()
        t.goto(random.randint(-420, 420), random.randint(-380, 380))
        t.pencolor(random.choice(["#ff4081", "#ea80fc", "#ffd700", "#ffffff", "#ff80ab"]))
        t.dot(random.uniform(2, 5))

    # 2. Multi-layered Glowing Parametric Heart
    scales = [
        (18, "#2d0014", 4),
        (16, "#540026", 3),
        (14, "#80003a", 3),
        (12, "#b30052", 2.5),
        (10, "#e60068", 2),
        (8,  "#ff1a8c", 2),
        (6,  "#ff66b3", 1.5),
        (4,  "#ffb3d9", 1.5),
    ]

    for scale, color, psize in scales:
        t.pencolor(color)
        t.pensize(psize)
        t.penup()
        t.goto(heart_x(0, scale), heart_y(0, scale) + 20)
        t.pendown()
        step = 0.05
        cur = 0.0
        while cur <= 2 * math.pi + step:
            x = heart_x(cur, scale)
            y = heart_y(cur, scale) + 20
            t.goto(x, y)
            cur += step
        t.penup()

    # 3. Inner Solid Heart
    t.penup()
    t.goto(heart_x(0, 9), heart_y(0, 9) + 20)
    t.fillcolor("#d81b60")
    t.pencolor("#ff4081")
    t.pensize(2)
    t.begin_fill()
    cur = 0.0
    while cur <= 2 * math.pi + 0.05:
        x = heart_x(cur, 9)
        y = heart_y(cur, 9) + 20
        t.goto(x, y)
        cur += 0.05
    t.end_fill()
    t.penup()

    # 4. Center Love Emblem
    t.goto(0, 35)
    t.color("#ffffff")
    t.write("I LOVE YOU", align="center", font=("Georgia", 24, "bold"))

    t.goto(0, 5)
    t.color("#ffebee")
    t.write("Forever & Always", align="center", font=("Arial", 12, "italic"))

    # 5. Orbiting 'I Love You' in Languages around the Heart
    radius = 320
    sample_langs = LANGUAGES[:36]  # 36 languages around the circle
    total = len(sample_langs)

    for i, lang in enumerate(sample_langs):
        angle_deg = i * (360 / total)
        angle_rad = math.radians(angle_deg)
        ox = radius * math.cos(angle_rad)
        oy = radius * math.sin(angle_rad) * 0.85 + 20

        t.penup()
        t.goto(ox, oy)
        t.color(random.choice(["#ff80ab", "#ff4081", "#ffd700", "#80d8ff", "#b388ff", "#ccff90"]))
        label = f"{lang['native']}"
        t.write(label, align="center", font=("Segoe UI", 9, "bold"))

    # 6. Bottom info
    t.goto(0, -350)
    t.color("#ffb2c9")
    t.write("💖 100 Languages • Infinite Love 💖", align="center", font=("Georgia", 14, "bold"))
    t.goto(0, -372)
    t.color("#b0bec5")
    t.write("Press 'q' or click window to exit", align="center", font=("Arial", 10, "normal"))

    screen.update()
    screen.exitonclick()

if __name__ == "__main__":
    main()
