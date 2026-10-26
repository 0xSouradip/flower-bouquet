"""
Flower Bouquet & Love in 100 Languages - Master Launcher
=======================================================
Run this file to launch any of the visualizations or apps:
1. Turtle Flower Bouquet & Love Animation
2. Turtle Glowing Love Heart & Languages Orbit
3. Interactive Tkinter Desktop Application
4. Terminal ASCII Art & Slideshow
"""

import sys
import argparse
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent

def launch_turtle_bouquet():
    print("💐 Launching Turtle Flower Bouquet & Love Animation...")
    import flower_bouquet_turtle
    flower_bouquet_turtle.main()

def launch_turtle_heart():
    print("❤️ Launching Turtle Glowing Heart & Languages Orbit...")
    import love_heart_turtle
    love_heart_turtle.main()

def launch_gui():
    print("🖥️ Launching Modern Interactive GUI App...")
    import interactive_gui
    interactive_gui.main()

def launch_terminal():
    print("📟 Launching Terminal Console Animation...")
    import terminal_love
    terminal_love.main()

def main():
    parser = argparse.ArgumentParser(description="Flower Bouquet & Love in 100 Languages")
    parser.add_argument("--bouquet", action="store_true", help="Launch Turtle Flower Bouquet")
    parser.add_argument("--heart", action="store_true", help="Launch Turtle Glowing Heart")
    parser.add_argument("--gui", action="store_true", help="Launch Interactive Tkinter GUI")
    parser.add_argument("--cli", action="store_true", help="Launch Terminal Animation")

    args = parser.parse_args()

    if args.bouquet:
        launch_turtle_bouquet()
        return
    if args.heart:
        launch_turtle_heart()
        return
    if args.gui:
        launch_gui()
        return
    if args.cli:
        launch_terminal()
        return

    # Interactive Menu
    print("=" * 64)
    print("   💐 FLOWER BOUQUET & LOVE IN 100 LANGUAGES 💐")
    print("=" * 64)
    print("Please select an experience to launch:")
    print("  1) 💐 Blooming Flower Bouquet & Love Animation (Turtle Graphics)")
    print("  2) ❤️ Glowing Heart & 100 Languages Orbit (Turtle Graphics)")
    print("  3) 🖥️ Modern Interactive Desktop App (Tkinter GUI)")
    print("  4) 📟 Rich Terminal ASCII Bouquet & Love Slideshow (Console)")
    print("  5) 🚪 Exit")
    print("-" * 64)

    choice = input("Enter your choice (1-5): ").strip()
    if choice == "1":
        launch_turtle_bouquet()
    elif choice == "2":
        launch_turtle_heart()
    elif choice == "3":
        launch_gui()
    elif choice == "4":
        launch_terminal()
    elif choice == "5":
        print("Goodbye! 💖")
    else:
        print("Invalid choice. Launching default Flower Bouquet...")
        launch_turtle_bouquet()

if __name__ == "__main__":
    main()
