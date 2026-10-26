"""
Flower Bouquet & Love in 100 Languages
======================================
An artistic Python Turtle program that renders a stunning flower bouquet,
a radiant glowing love heart, and an animated slideshow of 'I Love You'
in 100 different languages.

Controls:
- Spacebar: Next language
- 'p': Pause / Resume slideshow
- Click: Create floating hearts
- 'q' or Esc: Quit
"""

import turtle
import math
import random
import time
from languages import LANGUAGES

# ----------------- CONFIGURATION -----------------
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 800
BG_COLOR = "#0b0514"  # Midnight Velvet
IS_PAUSED = False
CURRENT_LANG_INDEX = 0

def init_screen():
    screen = turtle.Screen()
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
    screen.bgcolor(BG_COLOR)
    screen.title("💐 Blooming Flower Bouquet & Love in 100 Languages ❤️")
    screen.tracer(0, 0)
    return screen

# ----------------- DRAWING HELPERS -----------------

def create_turtle(color="white", speed=0, visible=False):
    t = turtle.Turtle()
    t.speed(speed)
    t.hideturtle() if not visible else t.showturtle()
    t.color(color)
    t.penup()
    return t

def draw_star(t, x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.color(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

def draw_background_stars(t, count=45):
    random.seed(42)
    colors = ["#ffc0cb", "#ffe4e1", "#e6e6fa", "#fff0f5", "#ffd700", "#ffffff"]
    for _ in range(count):
        x = random.randint(-SCREEN_WIDTH // 2 + 20, SCREEN_WIDTH // 2 - 20)
        y = random.randint(-150, SCREEN_HEIGHT // 2 - 30)
        size = random.uniform(2, 6)
        color = random.choice(colors)
        draw_star(t, x, y, size, color)

def draw_filled_polygon(t, points, fill_color, border_color=None, border_width=1):
    if not points:
        return
    t.penup()
    t.goto(points[0])
    if border_color:
        t.pencolor(border_color)
        t.pensize(border_width)
    else:
        t.pencolor(fill_color)
    t.fillcolor(fill_color)
    t.pendown()
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()
    t.penup()

def draw_heart_shape(t, cx, cy, scale, fill_color, border_color=None):
    t.penup()
    t.goto(cx, cy)
    t.setheading(0)
    if border_color:
        t.pencolor(border_color)
        t.pensize(2)
    else:
        t.pencolor(fill_color)
    t.fillcolor(fill_color)
    t.begin_fill()
    # Parametric heart curve:
    # x = 16 sin^3(t)
    # y = 13 cos(t) - 5 cos(2t) - 2 cos(3t) - cos(4t)
    first = True
    for step in range(0, 361, 5):
        rad = math.radians(step)
        x = cx + scale * (16 * (math.sin(rad) ** 3))
        y = cy + scale * (13 * math.cos(rad) - 5 * math.cos(2 * rad) - 2 * math.cos(3 * rad) - math.cos(4 * rad))
        if first:
            t.goto(x, y)
            t.pendown()
            first = False
        else:
            t.goto(x, y)
    t.end_fill()
    t.penup()

# ----------------- BOUQUET PARTS -----------------

def draw_wrapper_and_ribbon(t):
    """Draws the luxurious paper wrapping and satin ribbon bow."""
    # Outer wrapping cone (soft blush pink & deep rose)
    # Background fold (darker)
    draw_filled_polygon(
        t,
        [(-140, -100), (140, -100), (60, -320), (-60, -320)],
        fill_color="#4a1525",
        border_color="#732238",
        border_width=2
    )

    # Left fold of wrapping paper
    draw_filled_polygon(
        t,
        [(-160, -80), (-30, -80), (-40, -310), (-120, -180)],
        fill_color="#b83253",
        border_color="#f8a5c2",
        border_width=2
    )

    # Right fold of wrapping paper
    draw_filled_polygon(
        t,
        [(160, -80), (30, -80), (40, -310), (120, -180)],
        fill_color="#911f3d",
        border_color="#f8a5c2",
        border_width=2
    )

    # Center overlap wrapper
    draw_filled_polygon(
        t,
        [(-110, -90), (110, -90), (45, -310), (-45, -310)],
        fill_color="#ff4b72",
        border_color="#ffffff",
        border_width=1.5
    )

    # Wrapper fold highlights
    t.pensize(2)
    t.pencolor("#ff8da1")
    t.penup()
    t.goto(-110, -90)
    t.pendown()
    t.goto(0, -310)
    t.penup()
    t.goto(110, -90)
    t.pendown()
    t.goto(0, -310)
    t.penup()

    # Silk Ribbon Bow at the stem waist (-210 to -240)
    ribbon_y = -220
    bow_color = "#ffd700"  # Golden silk ribbon
    bow_dark = "#d4af37"

    # Ribbon tails
    t.pensize(8)
    t.pencolor(bow_dark)
    t.goto(-10, ribbon_y)
    t.pendown()
    # Left tail
    t.setheading(250)
    t.circle(70, 60)
    t.penup()
    # Right tail
    t.goto(10, ribbon_y)
    t.pendown()
    t.setheading(290)
    t.circle(-70, 60)
    t.penup()

    # Ribbon wrap band
    draw_filled_polygon(
        t,
        [(-55, ribbon_y + 12), (55, ribbon_y + 12), (50, ribbon_y - 12), (-50, ribbon_y - 12)],
        fill_color=bow_color,
        border_color="#fff",
        border_width=1.5
    )

    # Left bow loop
    draw_filled_polygon(
        t,
        [(0, ribbon_y), (-65, ribbon_y + 35), (-80, ribbon_y + 10), (-20, ribbon_y - 10)],
        fill_color=bow_color,
        border_color="#fff",
        border_width=1.5
    )
    # Right bow loop
    draw_filled_polygon(
        t,
        [(0, ribbon_y), (65, ribbon_y + 35), (80, ribbon_y + 10), (20, ribbon_y - 10)],
        fill_color=bow_color,
        border_color="#fff",
        border_width=1.5
    )

    # Central knot
    draw_filled_polygon(
        t,
        [(-15, ribbon_y + 14), (15, ribbon_y + 14), (12, ribbon_y - 14), (-12, ribbon_y - 14)],
        fill_color="#fff099",
        border_color=bow_dark,
        border_width=2
    )

def draw_leaf(t, x, y, length, angle, leaf_color="#2e7d32"):
    """Draws a stylized rose leaf with central vein."""
    t.penup()
    t.goto(x, y)
    t.setheading(angle)
    t.fillcolor(leaf_color)
    t.pencolor("#1b5e20")
    t.pensize(1.5)
    t.pendown()
    t.begin_fill()
    t.circle(length, 70)
    t.left(110)
    t.circle(length, 70)
    t.end_fill()

    # Vein
    t.left(110)
    t.pencolor("#81c784")
    t.pensize(1.2)
    t.circle(length, 45)
    t.penup()

def draw_eucalyptus_branch(t, start_x, start_y, angle, length=120):
    """Draws eucalyptus branch with soft silver-green rounded leaves."""
    t.penup()
    t.goto(start_x, start_y)
    t.setheading(angle)
    t.pensize(2.5)
    t.pencolor("#4a6b53")
    t.pendown()
    steps = 6
    segment = length / steps
    for i in range(steps):
        t.forward(segment)
        cx, cy = t.position()
        h = t.heading()
        # Draw side pair of eucalyptus leaves
        t.penup()
        t.fillcolor("#7fa988")
        t.pencolor("#3d5743")
        t.pensize(1)
        # Left leaf
        t.setheading(h + 65)
        t.forward(12)
        t.pendown()
        t.begin_fill()
        t.circle(9 + i)
        t.end_fill()
        t.penup()
        t.goto(cx, cy)
        # Right leaf
        t.setheading(h - 65)
        t.forward(12)
        t.pendown()
        t.begin_fill()
        t.circle(9 + i)
        t.end_fill()
        t.penup()
        t.goto(cx, cy)
        t.setheading(h)
        t.pencolor("#4a6b53")
        t.pensize(2.5)
        t.pendown()
    t.penup()

def draw_babys_breath(t, cx, cy, count=12):
    """Draws clusters of tiny baby's breath (Gypsophila) flowers."""
    random.seed(int(cx * 10 + cy))
    t.pensize(1)
    for _ in range(count):
        ox = random.uniform(-40, 40)
        oy = random.uniform(-40, 40)
        t.penup()
        t.goto(cx, cy)
        t.pencolor("#5c7a58")
        t.pendown()
        t.goto(cx + ox, cy + oy)
        # Blossom
        t.penup()
        t.goto(cx + ox, cy + oy)
        t.fillcolor(random.choice(["#ffffff", "#fce4ec", "#ede7f6", "#e1bee7"]))
        t.pencolor("#e0e0e0")
        t.begin_fill()
        t.circle(random.uniform(2.5, 4.5))
        t.end_fill()
    t.penup()

def draw_blooming_rose(t, cx, cy, radius, primary_color, highlight_color, dark_shade):
    """
    Renders an opulent multi-layered spiral blooming rose with gradient petals.
    """
    t.penup()
    # 1. Outer petals
    layers = [
        (radius * 1.0, 7, dark_shade),
        (radius * 0.82, 6, primary_color),
        (radius * 0.65, 5, highlight_color),
        (radius * 0.48, 5, primary_color),
        (radius * 0.32, 4, highlight_color),
        (radius * 0.16, 3, dark_shade),
    ]

    for lay_rad, petal_count, color in layers:
        angle_step = 360 / petal_count
        offset_angle = random.uniform(0, 30)
        for i in range(petal_count):
            ang = math.radians(offset_angle + i * angle_step)
            px = cx + (lay_rad * 0.45) * math.cos(ang)
            py = cy + (lay_rad * 0.45) * math.sin(ang)
            t.goto(px, py)
            t.setheading(math.degrees(ang) + 45)
            t.fillcolor(color)
            t.pencolor(dark_shade)
            t.pensize(1.2)
            t.pendown()
            t.begin_fill()
            t.circle(lay_rad * 0.55, 120)
            t.left(100)
            t.circle(lay_rad * 0.55, 120)
            t.end_fill()
            t.penup()

    # Rose heart / bud center
    t.goto(cx, cy - 4)
    t.fillcolor("#ffffff" if highlight_color == "#ffb6c1" else highlight_color)
    t.pencolor(dark_shade)
    t.begin_fill()
    t.circle(radius * 0.12)
    t.end_fill()
    t.penup()

def draw_blooming_tulip(t, cx, cy, size, color_main, color_light):
    """Draws a romantic tulip blossom."""
    t.penup()
    t.goto(cx, cy)
    t.setheading(0)
    # Left petal
    draw_filled_polygon(
        t,
        [(cx, cy), (cx - size * 0.7, cy + size * 0.8), (cx - size * 0.3, cy + size * 1.3), (cx, cy + size * 0.7)],
        fill_color=color_main,
        border_color=color_light,
        border_width=1.5
    )
    # Right petal
    draw_filled_polygon(
        t,
        [(cx, cy), (cx + size * 0.7, cy + size * 0.8), (cx + size * 0.3, cy + size * 1.3), (cx, cy + size * 0.7)],
        fill_color=color_main,
        border_color=color_light,
        border_width=1.5
    )
    # Center upright petal
    draw_filled_polygon(
        t,
        [(cx - size * 0.35, cy + size * 0.2), (cx + size * 0.35, cy + size * 0.2), (cx, cy + size * 1.4)],
        fill_color=color_light,
        border_color="#ffffff",
        border_width=1.2
    )

def draw_full_bouquet(t):
    """Assembles the complete lush flower bouquet."""
    # Stems coming down
    t.pensize(4)
    t.pencolor("#2e5932")
    stem_pairs = [
        ((-100, -50), (-15, -230)),
        ((-60, -40), (-5, -230)),
        ((0, -30), (0, -230)),
        ((60, -40), (5, -230)),
        ((100, -50), (15, -230)),
    ]
    for start, end in stem_pairs:
        t.penup()
        t.goto(start)
        t.pendown()
        t.goto(end)
        t.penup()

    # Leaves and greenery background
    draw_eucalyptus_branch(t, -120, -60, 130, length=140)
    draw_eucalyptus_branch(t, 120, -60, 50, length=140)
    draw_eucalyptus_branch(t, -80, 40, 115, length=110)
    draw_eucalyptus_branch(t, 80, 40, 65, length=110)

    draw_leaf(t, -150, -30, 75, 145, "#1b5e20")
    draw_leaf(t, 150, -30, 75, 35, "#2e7d32")
    draw_leaf(t, -100, 60, 65, 120, "#388e3c")
    draw_leaf(t, 100, 60, 65, 60, "#43a047")
    draw_leaf(t, -40, 120, 55, 95, "#4caf50")
    draw_leaf(t, 40, 120, 55, 85, "#66bb6a")

    # Baby's breath clusters
    draw_babys_breath(t, -140, 20, 10)
    draw_babys_breath(t, 140, 20, 10)
    draw_babys_breath(t, -80, 120, 12)
    draw_babys_breath(t, 80, 120, 12)
    draw_babys_breath(t, 0, 140, 14)

    # Flower arrangements:
    # 1. Burgundy & Crimson Passion Roses
    draw_blooming_rose(t, 0, -20, radius=48, primary_color="#e5093a", highlight_color="#ff4d6d", dark_shade="#800020")
    draw_blooming_rose(t, -90, -30, radius=42, primary_color="#c2185b", highlight_color="#f06292", dark_shade="#5c0022")
    draw_blooming_rose(t, 90, -30, radius=42, primary_color="#ad1457", highlight_color="#f48fb1", dark_shade="#4a001a")

    # 2. Soft Pink & Rose Gold Bloomers
    draw_blooming_rose(t, -55, 45, radius=40, primary_color="#ff6584", highlight_color="#ffccd5", dark_shade="#b01f4c")
    draw_blooming_rose(t, 55, 45, radius=40, primary_color="#ff758c", highlight_color="#ffe0e6", dark_shade="#b3244d")

    # 3. Sunshine Golden / Lavender Accents
    draw_blooming_tulip(t, -115, 50, size=30, color_main="#ffd166", color_light="#fff3b0")
    draw_blooming_tulip(t, 115, 50, size=30, color_main="#9b5de5", color_light="#d8bbff")
    draw_blooming_tulip(t, -40, 120, size=28, color_main="#f15bb5", color_light="#ffb5e8")
    draw_blooming_tulip(t, 40, 120, size=28, color_main="#fee440", color_light="#ffffd0")

    # 4. Top Crown Blossom
    draw_blooming_rose(t, 0, 85, radius=38, primary_color="#ff1744", highlight_color="#ff80ab", dark_shade="#880e4f")

    # Front paper wrapper & satin bow
    draw_wrapper_and_ribbon(t)

# ----------------- LOVE HEART & TEXT DISPLAY -----------------

def draw_top_glowing_heart(t):
    """Draws the glowing heart crown atop the bouquet."""
    center_x = 0
    center_y = 230

    # Shimmering aura rings
    auras = [
        (4.2, "#3b001a"),
        (3.7, "#6b002f"),
        (3.2, "#a30045"),
        (2.7, "#d60057"),
        (2.2, "#ff1a75"),
        (1.7, "#ff599c"),
        (1.2, "#ff99c2"),
    ]
    for scale, col in auras:
        draw_heart_shape(t, center_x, center_y, scale, fill_color=col)

    # Core bright heart
    draw_heart_shape(t, center_x, center_y, 0.9, fill_color="#ffffff")

def create_ui_pens():
    title_pen = create_turtle()
    card_pen = create_turtle()
    text_pen = create_turtle()
    particle_pen = create_turtle()
    return title_pen, card_pen, text_pen, particle_pen

def draw_title(title_pen):
    title_pen.clear()
    title_pen.penup()
    title_pen.goto(0, 335)
    title_pen.color("#ffd700")
    title_pen.write("FLOWER BOUQUET OF LOVE", align="center", font=("Georgia", 18, "bold"))
    title_pen.goto(0, 310)
    title_pen.color("#ff9ebb")
    title_pen.write("100 Languages of Infinite Devotion", align="center", font=("Arial", 12, "italic"))

def draw_language_card(card_pen, text_pen, lang_data, index):
    card_pen.clear()
    text_pen.clear()

    # Draw bottom showcase banner
    card_y = -350
    card_width = 760
    card_height = 80

    draw_filled_polygon(
        card_pen,
        [
            (-card_width // 2, card_y + card_height // 2),
            (card_width // 2, card_y + card_height // 2),
            (card_width // 2, card_y - card_height // 2),
            (-card_width // 2, card_y - card_height // 2),
        ],
        fill_color="#180b29",
        border_color="#ff4081",
        border_width=2
    )

    # Text writing
    # Native script
    text_pen.goto(0, card_y + 6)
    text_pen.color("#ffffff")
    native_text = lang_data["native"]
    # Truncate if exceptionally long
    if len(native_text) > 35:
        native_text = native_text[:32] + "..."
    text_pen.write(f"\"{native_text}\"", align="center", font=("Segoe UI", 17, "bold"))

    # Language name, romanization & region
    text_pen.goto(0, card_y - 24)
    text_pen.color("#ffccd5")
    subtext = f"#{index + 1}/100 • {lang_data['language']} — [{lang_data['romanized']}] • {lang_data['region']}"
    if len(subtext) > 75:
        subtext = subtext[:72] + "..."
    text_pen.write(subtext, align="center", font=("Segoe UI", 10, "normal"))

def draw_random_floating_heart(p_pen, x=None, y=None):
    if x is None:
        x = random.randint(-300, 300)
    if y is None:
        y = random.randint(-100, 250)
    colors = ["#ff4081", "#ff79b0", "#ff1744", "#ff80ab", "#ea80fc", "#ffd700"]
    scale = random.uniform(0.3, 0.8)
    draw_heart_shape(p_pen, x, y, scale, fill_color=random.choice(colors))

# ----------------- MAIN APP & SLIDESHOW LOOP -----------------

def main():
    global CURRENT_LANG_INDEX, IS_PAUSED

    screen = init_screen()

    # Static scenery turtle
    bg_turtle = create_turtle()
    print("✨ Drawing romantic starry backdrop...")
    draw_background_stars(bg_turtle, count=55)

    print("💐 Drawing blooming flower bouquet (roses, tulips, wrapper & ribbon)...")
    draw_full_bouquet(bg_turtle)

    print("❤️ Drawing glowing love heart...")
    draw_top_glowing_heart(bg_turtle)

    screen.update()

    # UI pens
    title_pen, card_pen, text_pen, particle_pen = create_ui_pens()
    draw_title(title_pen)

    # Key and click bindings
    def next_language():
        global CURRENT_LANG_INDEX
        CURRENT_LANG_INDEX = (CURRENT_LANG_INDEX + 1) % len(LANGUAGES)
        update_display()

    def prev_language():
        global CURRENT_LANG_INDEX
        CURRENT_LANG_INDEX = (CURRENT_LANG_INDEX - 1) % len(LANGUAGES)
        update_display()

    def toggle_pause():
        global IS_PAUSED
        IS_PAUSED = not IS_PAUSED
        status = "Paused" if IS_PAUSED else "Playing"
        print(f"Slideshow {status}")

    def on_click(x, y):
        draw_random_floating_heart(particle_pen, x, y)
        screen.update()

    screen.listen()
    screen.onkey(next_language, "space")
    screen.onkey(next_language, "Right")
    screen.onkey(prev_language, "Left")
    screen.onkey(toggle_pause, "p")
    screen.onkey(toggle_pause, "P")
    screen.onkey(turtle.bye, "q")
    screen.onkey(turtle.bye, "Escape")
    screen.onclick(on_click)

    def update_display():
        lang_item = LANGUAGES[CURRENT_LANG_INDEX]
        draw_language_card(card_pen, text_pen, lang_item, CURRENT_LANG_INDEX)
        # Sprinkle occasional floating heart
        if random.random() < 0.4:
            draw_random_floating_heart(particle_pen)
        screen.update()

    update_display()
    print("💖 Bouquet & 100 Languages loaded successfully!")
    print("👉 Press SPACE to change language, 'P' to pause/play, CLICK to spawn hearts, 'Q' to quit.")

    def auto_slide():
        global CURRENT_LANG_INDEX, IS_PAUSED
        if not IS_PAUSED:
            CURRENT_LANG_INDEX = (CURRENT_LANG_INDEX + 1) % len(LANGUAGES)
            update_display()
        # Trigger next slide in 2200 ms (2.2 seconds)
        screen.ontimer(auto_slide, 2200)

    screen.ontimer(auto_slide, 2200)
    screen.mainloop()

if __name__ == "__main__":
    main()
