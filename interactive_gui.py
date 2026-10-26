"""
Interactive Flower Bouquet & 100 Languages Desktop App
=====================================================
A modern Tkinter GUI application featuring an animated flower bouquet canvas,
floating love particles, a searchable catalog of 'I Love You' in 100 languages,
slideshow player, and romantic card generator.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import random
from languages import LANGUAGES, search_languages

ROMANTIC_QUOTES = [
    "\"In all the world, there is no heart for me like yours. In all the world, there is no love for you like mine.\" — Maya Angelou",
    "\"I love you not only for what you are, but for what I am when I am with you.\" — Roy Croft",
    "\"Whatever our souls are made of, his and mine are the same.\" — Emily Brontë",
    "\"If I had a flower for every time I thought of you... I could walk through my garden forever.\" — Alfred Tennyson",
    "\"To love and be loved is to feel the sun from both sides.\" — David Viscott",
    "\"You are my heart, my life, my one and only thought.\" — Arthur Conan Doyle",
]

class FlowerBouquetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💐 Flower Bouquet & 100 Languages of Love ❤️")
        self.root.geometry("1100x720")
        self.root.minsize(980, 640)
        self.root.configure(bg="#0f0717")

        self.current_index = 0
        self.is_playing = True
        self.slide_delay_ms = 2200
        self.particles = []
        self.heart_pulse_scale = 1.0
        self.heart_pulse_dir = 1

        self.setup_styles()
        self.build_ui()
        self.draw_bouquet()
        self.display_language(0)
        self.animate_particles()
        self.schedule_slideshow()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#0f0717")
        style.configure("Card.TFrame", background="#1a0c28", relief="flat")
        style.configure("TLabel", background="#0f0717", foreground="#ffffff")
        style.configure("Card.TLabel", background="#1a0c28", foreground="#ffffff")
        style.configure("Accent.TButton",
                        background="#e91e63",
                        foreground="#ffffff",
                        font=("Segoe UI", 10, "bold"),
                        borderwidth=0,
                        padding=6)
        style.map("Accent.TButton",
                  background=[("active", "#c2185b"), ("pressed", "#880e4f")])

        style.configure("Secondary.TButton",
                        background="#2c1445",
                        foreground="#ffccd5",
                        font=("Segoe UI", 9),
                        borderwidth=0,
                        padding=5)
        style.map("Secondary.TButton",
                  background=[("active", "#4a1c6d")])

    def build_ui(self):
        # Main split container
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        # ---------------- LEFT: BOUQUET & CANVAS ----------------
        left_frame = ttk.Frame(main_paned, style="TFrame")
        main_paned.add(left_frame, weight=3)

        # Canvas for Flower Bouquet drawing
        self.canvas = tk.Canvas(
            left_frame,
            bg="#0d0614",
            highlightthickness=1,
            highlightbackground="#33144d"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        # Bottom current language showcase on canvas
        self.showcase_frame = ttk.Frame(left_frame, style="Card.TFrame")
        self.showcase_frame.pack(fill=tk.X, pady=(8, 0))

        self.lbl_native = tk.Label(
            self.showcase_frame,
            text="I love you",
            font=("Georgia", 24, "bold"),
            fg="#ffffff",
            bg="#1a0c28"
        )
        self.lbl_native.pack(pady=(8, 2))

        self.lbl_pronounce = tk.Label(
            self.showcase_frame,
            text="Pronunciation: I love you",
            font=("Segoe UI", 11, "italic"),
            fg="#ff80ab",
            bg="#1a0c28"
        )
        self.lbl_pronounce.pack(pady=2)

        self.lbl_meta = tk.Label(
            self.showcase_frame,
            text="Language: English • Region: Global",
            font=("Segoe UI", 10),
            fg="#ffd54f",
            bg="#1a0c28"
        )
        self.lbl_meta.pack(pady=(2, 8))

        # ---------------- RIGHT: CONTROLS & BROWSER ----------------
        right_frame = ttk.Frame(main_paned, style="Card.TFrame", padding=12)
        main_paned.add(right_frame, weight=2)

        # Header title
        title_box = tk.Frame(right_frame, bg="#1a0c28")
        title_box.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            title_box,
            text="100 Languages of Love",
            font=("Georgia", 16, "bold"),
            fg="#ff4081",
            bg="#1a0c28"
        ).pack(anchor="w")

        tk.Label(
            title_box,
            text="Explore translations around the globe 🌍",
            font=("Segoe UI", 9),
            fg="#b39ddb",
            bg="#1a0c28"
        ).pack(anchor="w")

        # Search bar
        search_frame = tk.Frame(right_frame, bg="#1a0c28")
        search_frame.pack(fill=tk.X, pady=(0, 8))

        tk.Label(search_frame, text="🔍 Search:", fg="#ffccd5", bg="#1a0c28", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self.on_search_change)
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            bg="#2c1445",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10)
        )
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6, 0))

        # Language Listbox
        list_container = tk.Frame(right_frame, bg="#1a0c28")
        list_container.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.lang_listbox = tk.Listbox(
            list_container,
            yscrollcommand=scrollbar.set,
            bg="#12071f",
            fg="#ffffff",
            selectbackground="#e91e63",
            selectforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10),
            highlightthickness=1,
            highlightbackground="#33144d"
        )
        self.lang_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.lang_listbox.yview)
        self.lang_listbox.bind("<<ListboxSelect>>", self.on_select_language)

        self.populate_listbox(LANGUAGES)

        # Slideshow / Action Controls
        ctrl_frame = tk.Frame(right_frame, bg="#1a0c28")
        ctrl_frame.pack(fill=tk.X, pady=6)

        btn_prev = ttk.Button(ctrl_frame, text="⏮ Prev", style="Secondary.TButton", command=self.prev_slide)
        btn_prev.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        self.btn_play = ttk.Button(ctrl_frame, text="⏸ Pause", style="Accent.TButton", command=self.toggle_play)
        self.btn_play.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        btn_next = ttk.Button(ctrl_frame, text="Next ⏭", style="Secondary.TButton", command=self.next_slide)
        btn_next.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        btn_rand = ttk.Button(ctrl_frame, text="🎲 Random", style="Secondary.TButton", command=self.random_slide)
        btn_rand.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        # Extra utility buttons
        util_frame = tk.Frame(right_frame, bg="#1a0c28")
        util_frame.pack(fill=tk.X, pady=(4, 0))

        btn_quote = ttk.Button(util_frame, text="💌 Romantic Quote", style="Secondary.TButton", command=self.show_quote)
        btn_quote.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

        btn_copy = ttk.Button(util_frame, text="📋 Copy Text", style="Secondary.TButton", command=self.copy_current)
        btn_copy.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)

    def populate_listbox(self, items):
        self.displayed_items = items
        self.lang_listbox.delete(0, tk.END)
        for it in items:
            self.lang_listbox.insert(tk.END, f"{it['id']:2d}. {it['language']} — {it['native']}")

    def on_search_change(self, *args):
        query = self.search_var.get()
        if not query.strip():
            self.populate_listbox(LANGUAGES)
        else:
            filtered = search_languages(query)
            self.populate_listbox(filtered)

    def on_select_language(self, event):
        sel = self.lang_listbox.curselection()
        if sel:
            idx = sel[0]
            item = self.displayed_items[idx]
            self.current_index = item["id"] - 1
            self.display_language(self.current_index)

    def display_language(self, index):
        item = LANGUAGES[index]
        self.lbl_native.config(text=f"\"{item['native']}\"")
        self.lbl_pronounce.config(text=f"Pronunciation: {item['romanized']}")
        self.lbl_meta.config(text=f"#{item['id']}/100 • {item['language']} • Region: {item['region']}")

        # Highlight in listbox if currently in view
        for i, disp in enumerate(self.displayed_items):
            if disp["id"] == item["id"]:
                self.lang_listbox.selection_clear(0, tk.END)
                self.lang_listbox.selection_set(i)
                self.lang_listbox.see(i)
                break

    def prev_slide(self):
        self.current_index = (self.current_index - 1) % len(LANGUAGES)
        self.display_language(self.current_index)

    def next_slide(self):
        self.current_index = (self.current_index + 1) % len(LANGUAGES)
        self.display_language(self.current_index)

    def random_slide(self):
        self.current_index = random.randint(0, len(LANGUAGES) - 1)
        self.display_language(self.current_index)

    def toggle_play(self):
        self.is_playing = not self.is_playing
        self.btn_play.config(text="▶ Play" if not self.is_playing else "⏸ Pause")

    def schedule_slideshow(self):
        if self.is_playing:
            self.next_slide()
        self.root.after(self.slide_delay_ms, self.schedule_slideshow)

    def show_quote(self):
        quote = random.choice(ROMANTIC_QUOTES)
        messagebox.showinfo("💌 Words of Love", quote)

    def copy_current(self):
        item = LANGUAGES[self.current_index]
        text_to_copy = f"{item['language']}: {item['native']} ({item['romanized']})"
        self.root.clipboard_clear()
        self.root.clipboard_append(text_to_copy)
        messagebox.showinfo("Copied! 💖", f"Copied to clipboard:\n\n{text_to_copy}")

    def on_canvas_click(self, event):
        # Spawn burst of heart particles
        for _ in range(6):
            self.particles.append({
                "x": event.x + random.uniform(-15, 15),
                "y": event.y + random.uniform(-15, 15),
                "size": random.uniform(8, 20),
                "speed_y": random.uniform(-2, -4),
                "speed_x": random.uniform(-1, 1),
                "color": random.choice(["#ff4081", "#ff80ab", "#ff1744", "#ffd700", "#ea80fc"]),
                "alpha": 1.0,
            })

    # ----------------- CANVAS ARTWORK -----------------

    def draw_heart(self, cx, cy, size, color, fill=True, tag="heart"):
        points = []
        for deg in range(0, 360, 10):
            rad = math.radians(deg)
            x = cx + size * (16 * (math.sin(rad) ** 3))
            y = cy - size * (13 * math.cos(rad) - 5 * math.cos(2 * rad) - 2 * math.cos(3 * rad) - math.cos(4 * rad))
            points.append((x, y))
        flat = [coord for pt in points for coord in pt]
        if fill:
            return self.canvas.create_polygon(flat, fill=color, outline=color, tags=tag)
        else:
            return self.canvas.create_polygon(flat, fill="", outline=color, width=2, tags=tag)

    def draw_rose(self, cx, cy, radius, primary_color, light_color, dark_color):
        # Multiple layered petals
        for r_factor, color in [(1.0, dark_color), (0.8, primary_color), (0.6, light_color), (0.4, primary_color), (0.2, light_color)]:
            r = radius * r_factor
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill=color, outline=dark_color, width=1.5)
        # Inner swirl
        self.canvas.create_oval(cx - radius * 0.1, cy - radius * 0.1, cx + radius * 0.1, cy + radius * 0.1, fill="#ffffff", outline="")

    def draw_tulip(self, cx, cy, size, color, light_color):
        # Left petal
        self.canvas.create_oval(cx - size * 0.8, cy - size * 1.1, cx + size * 0.1, cy + size * 0.5, fill=color, outline=light_color)
        # Right petal
        self.canvas.create_oval(cx - size * 0.1, cy - size * 1.1, cx + size * 0.8, cy + size * 0.5, fill=color, outline=light_color)
        # Center petal
        self.canvas.create_oval(cx - size * 0.45, cy - size * 1.3, cx + size * 0.45, cy + size * 0.3, fill=light_color, outline="#ffffff")

    def draw_bouquet(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width() or 600
        h = self.canvas.winfo_height() or 500

        center_x = w // 2
        base_y = h - 90

        # Background Stars
        random.seed(99)
        for _ in range(40):
            sx = random.randint(20, w - 20)
            sy = random.randint(20, h - 120)
            scol = random.choice(["#ffb3ba", "#ffd1dc", "#e8dff5", "#ffffba", "#ffffff"])
            self.canvas.create_oval(sx, sy, sx + 3, sy + 3, fill=scol, outline="")

        # Greenery & Stems
        for ox in [-70, -40, -10, 20, 50, 80]:
            self.canvas.create_line(center_x + ox, base_y - 140, center_x + ox * 0.25, base_y, fill="#2e7d32", width=3)

        # Foliage Leaves
        leaves = [
            (center_x - 110, base_y - 120, center_x - 60, base_y - 150, "#1b5e20"),
            (center_x + 110, base_y - 120, center_x + 60, base_y - 150, "#2e7d32"),
            (center_x - 90, base_y - 180, center_x - 30, base_y - 200, "#388e3c"),
            (center_x + 90, base_y - 180, center_x + 30, base_y - 200, "#43a047"),
        ]
        for x1, y1, x2, y2, col in leaves:
            self.canvas.create_oval(x1, y1, x2, y2, fill=col, outline="#66bb6a", width=1.5)

        # Wrapping Paper Cone
        paper_points = [
            center_x - 120, base_y - 130,
            center_x + 120, base_y - 130,
            center_x + 35, base_y + 10,
            center_x - 35, base_y + 10
        ]
        self.canvas.create_polygon(paper_points, fill="#e91e63", outline="#f48fb1", width=2)

        # Wrapping paper diagonal folds
        self.canvas.create_line(center_x - 120, base_y - 130, center_x, base_y + 10, fill="#ad1457", width=2)
        self.canvas.create_line(center_x + 120, base_y - 130, center_x, base_y + 10, fill="#ff80ab", width=2)

        # Silk Ribbon & Bow
        rib_y = base_y - 40
        self.canvas.create_line(center_x - 10, rib_y, center_x - 45, rib_y + 40, fill="#ffd700", width=5)
        self.canvas.create_line(center_x + 10, rib_y, center_x + 45, rib_y + 40, fill="#ffd700", width=5)
        # Bow loops
        self.canvas.create_oval(center_x - 45, rib_y - 15, center_x, rib_y + 15, fill="#ffd700", outline="#fff")
        self.canvas.create_oval(center_x, rib_y - 15, center_x + 45, rib_y + 15, fill="#ffd700", outline="#fff")
        self.canvas.create_oval(center_x - 12, rib_y - 12, center_x + 12, rib_y + 12, fill="#fff3b0", outline="#d4af37", width=2)

        # Flower Arrangements
        # Roses
        self.draw_rose(center_x, base_y - 140, 36, "#e91e63", "#ff80ab", "#880e4f")
        self.draw_rose(center_x - 65, base_y - 145, 30, "#d81b60", "#ff4081", "#5c0022")
        self.draw_rose(center_x + 65, base_y - 145, 30, "#c2185b", "#f06292", "#4a001a")
        self.draw_rose(center_x - 35, base_y - 195, 28, "#ff5252", "#ff8a80", "#b71c1c")
        self.draw_rose(center_x + 35, base_y - 195, 28, "#ff4081", "#ff80ab", "#880e4f")

        # Tulips / Accents
        self.draw_tulip(center_x - 85, base_y - 190, 18, "#ffd166", "#fff3b0")
        self.draw_tulip(center_x + 85, base_y - 190, 18, "#9b5de5", "#e2b6ff")
        self.draw_tulip(center_x, base_y - 235, 22, "#ff1744", "#ff8da1")

        # Top Floating Love Heart (Will be animated)
        self.heart_center_x = center_x
        self.heart_center_y = base_y - 305

    def animate_particles(self):
        # Update bouncing/pulsing heart
        self.canvas.delete("animated_heart")
        self.heart_pulse_scale += 0.03 * self.heart_pulse_dir
        if self.heart_pulse_scale > 1.25:
            self.heart_pulse_dir = -1
        elif self.heart_pulse_scale < 0.95:
            self.heart_pulse_dir = 1

        # Glowing aura
        self.draw_heart(self.heart_center_x, self.heart_center_y, 2.0 * self.heart_pulse_scale, "#4a0022", fill=True, tag="animated_heart")
        self.draw_heart(self.heart_center_x, self.heart_center_y, 1.5 * self.heart_pulse_scale, "#990044", fill=True, tag="animated_heart")
        self.draw_heart(self.heart_center_x, self.heart_center_y, 1.1 * self.heart_pulse_scale, "#ff1744", fill=True, tag="animated_heart")
        self.draw_heart(self.heart_center_x, self.heart_center_y, 0.7 * self.heart_pulse_scale, "#ffffff", fill=True, tag="animated_heart")

        # Spontaneous floating particle spawn
        if random.random() < 0.25:
            self.particles.append({
                "x": self.heart_center_x + random.uniform(-60, 60),
                "y": self.heart_center_y + 40,
                "size": random.uniform(4, 10),
                "speed_y": random.uniform(-1.5, -3.5),
                "speed_x": random.uniform(-0.8, 0.8),
                "color": random.choice(["#ff4081", "#ff80ab", "#ffd700", "#ffffff", "#ea80fc"]),
                "alpha": 1.0,
            })

        # Render and move particles
        self.canvas.delete("particle")
        active_particles = []
        for p in self.particles:
            p["x"] += p["speed_x"]
            p["y"] += p["speed_y"]
            p["alpha"] -= 0.015
            if p["alpha"] > 0 and p["y"] > 10:
                rad = p["size"]
                self.canvas.create_oval(
                    p["x"] - rad, p["y"] - rad, p["x"] + rad, p["y"] + rad,
                    fill=p["color"], outline="", tags="particle"
                )
                active_particles.append(p)
        self.particles = active_particles

        self.root.after(40, self.animate_particles)

def main():
    root = tk.Tk()
    app = FlowerBouquetApp(root)
    # Re-draw bouquet on resize
    root.bind("<Configure>", lambda e: None)
    root.mainloop()

if __name__ == "__main__":
    main()
