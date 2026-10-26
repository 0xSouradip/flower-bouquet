"""
Terminal Flower Bouquet & Love in 100 Languages
===============================================
A rich console animation featuring an ASCII Art Flower Bouquet,
pulsating ASCII hearts, interactive language quiz, and a cascading
love slideshow.
"""

import sys
import os
import time
import random
from languages import LANGUAGES, search_languages

# Enable VT100 escape sequences on Windows
if os.name == "nt":
    os.system("")

# ANSI Color Codes
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

RED = "\033[38;5;196m"
PINK = "\033[38;5;205m"
HOT_PINK = "\033[38;5;198m"
ROSE = "\033[38;5;211m"
GOLD = "\033[38;5;220m"
YELLOW = "\033[38;5;226m"
GREEN = "\033[38;5;40m"
DARK_GREEN = "\033[38;5;28m"
LIME = "\033[38;5;119m"
CYAN = "\033[38;5;51m"
PURPLE = "\033[38;5;141m"
WHITE = "\033[38;5;231m"

ASCII_BOUQUET = f"""
{HOT_PINK}               .-''''-.        .-''''-.
             .'  _.._  '.    .'  _.._  '.
            /  .'    '.  \\  /  .'    '.  \\
           |  /   {RED}@  @{HOT_PINK}   \\  ||  /   {RED}@  @{HOT_PINK}   \\  |
           | |     {GOLD}*{HOT_PINK}     | || |     {GOLD}*{HOT_PINK}     | |
            \\ \\  {ROSE}`.__.`{HOT_PINK}  / /  \\ \\  {ROSE}`.__.`{HOT_PINK}  / /
             '.'-.____.-'.'    '.'-.____.-'.'
               `'------'`   {RED}.-''''-.{HOT_PINK} `'------'`
                          .'  _.._  '.
                         /  .'    '.  \\
                        |  /   {RED}@  @{HOT_PINK}   \\  |
                        | |     {GOLD}*{HOT_PINK}     | |
                         \\ \\  {ROSE}`.__.`{HOT_PINK}  / /
                          '.'-.____.-'.'
                            `'------'`
{GREEN}                 \\   |   /   /   |   /
                  \\  |  /   /    |  /
             {LIME}.-.{GREEN}   \\ | /   /  {LIME}.-.{GREEN} | /
            {LIME}( {DARK_GREEN}@ {LIME}){GREEN}   \\|/   /  {LIME}( {DARK_GREEN}@ {LIME}){GREEN}|/
             {LIME}'-'{GREEN}    \\|   /    {LIME}'-'{GREEN} /
                     \\|  /
{HOT_PINK}                   .---''''---.
                  /   {PINK}LOVE{HOT_PINK}     \\
                 /     {WHITE}&&{HOT_PINK}       \\
                /     {ROSE}FOREVER{HOT_PINK}    \\
               /   {GOLD}===.====.==={HOT_PINK}   \\
              /   /    \\  /    \\   \\
             /   |  {GOLD}🎀{HOT_PINK}  ||  {GOLD}🎀{HOT_PINK}  |   \\
            /     \\____/  \\____/     \\
           '--------------------------'
                     |  |  |
                     |  |  |
{RESET}"""

ASCII_HEART = f"""
{RED}     ♥♥♥♥♥♥♥♥               ♥♥♥♥♥♥♥♥
   ♥♥♥♥♥♥♥♥♥♥♥♥           ♥♥♥♥♥♥♥♥♥♥♥♥
 ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥       ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥     ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥   ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
 ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
  ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
    ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
      ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
        ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
          ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
            ♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥♥
              ♥♥♥♥♥♥♥♥♥♥♥♥♥
                ♥♥♥♥♥♥♥♥♥
                  ♥♥♥♥♥
                    ♥{RESET}
"""

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    clear_screen()
    print(f"{GOLD}{BOLD}╔════════════════════════════════════════════════════════════════════════════╗{RESET}")
    print(f"{GOLD}{BOLD}║         💐 FLOWER BOUQUET & 100 LANGUAGES OF LOVE ❤️                       ║{RESET}")
    print(f"{GOLD}{BOLD}║         Expressing Eternal Love Across Every Corner of Earth               ║{RESET}")
    print(f"{GOLD}{BOLD}╚════════════════════════════════════════════════════════════════════════════╝{RESET}\n")

def run_slideshow(delay=1.8):
    print_banner()
    print(ASCII_BOUQUET)
    print(f"{CYAN}Starting automatic slideshow of all 100 languages...{RESET}")
    print(f"{DIM}Press Ctrl+C at any time to return to menu.{RESET}\n")
    time.sleep(1.5)

    try:
        for idx, item in enumerate(LANGUAGES, 1):
            clear_screen()
            print_banner()
            # Mini bouquet header
            print(f"{ROSE}             💐  BOUQUET OF 100 LOVE LANGUAGES  💐{RESET}\n")
            print(f"{WHITE}Language #{idx} of 100:{RESET} {GOLD}{BOLD}{item['language']}{RESET} ({item['region']})")
            print(f"{PINK}{BOLD}┌─────────────────────────────────────────────────────────────┐{RESET}")
            print(f"{PINK}{BOLD}│{RESET}                                                             {PINK}{BOLD}│{RESET}")
            # Center native text
            native_str = f"\"{item['native']}\""
            padding = max(0, (59 - len(native_str)) // 2)
            print(f"{PINK}{BOLD}│{RESET}{' ' * padding}{WHITE}{BOLD}{native_str}{RESET}{' ' * (59 - padding - len(native_str))}{PINK}{BOLD}│{RESET}")
            print(f"{PINK}{BOLD}│{RESET}                                                             {PINK}{BOLD}│{RESET}")
            # Romanization
            roman_str = f"Pronunciation: {item['romanized']}"
            r_pad = max(0, (59 - len(roman_str)) // 2)
            print(f"{PINK}{BOLD}│{RESET}{' ' * r_pad}{YELLOW}{ITALIC}{roman_str}{RESET}{' ' * (59 - r_pad - len(roman_str))}{PINK}{BOLD}│{RESET}")
            print(f"{PINK}{BOLD}│{RESET}                                                             {PINK}{BOLD}│{RESET}")
            print(f"{PINK}{BOLD}└─────────────────────────────────────────────────────────────┘{RESET}")

            # Mini decorative heart indicator
            hearts_line = " ".join([f"{RED}♥{RESET}" if (i % 5 == 0) else f"{PINK}♡{RESET}" for i in range(15)])
            print(f"          {hearts_line}\n")
            time.sleep(delay)

        print(f"\n{GOLD}✨ Completed cycling through all 100 languages of love! ✨{RESET}")
        input(f"\n{CYAN}Press Enter to return to menu...{RESET}")
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Slideshow paused.{RESET}")
        time.sleep(0.5)

def run_search():
    while True:
        print_banner()
        print(f"{HOT_PINK}🔍 Search Languages of Love{RESET}")
        print(f"{DIM}Search by language name, country, script, or romanization (or press Enter to exit):{RESET}")
        query = input(f"\n{WHITE}Enter search term: {RESET}").strip()
        if not query:
            break

        results = search_languages(query)
        if not results:
            print(f"\n{RED}No matching languages found for '{query}'. Try another search!{RESET}")
        else:
            print(f"\n{GOLD}Found {len(results)} matches:{RESET}\n")
            for item in results:
                print(f"  {PINK}• [{item['id']:2d}] {BOLD}{item['language']}{RESET} ({item['region']}):")
                print(f"      Native:       {WHITE}{BOLD}{item['native']}{RESET}")
                print(f"      Pronounce:    {YELLOW}{item['romanized']}{RESET}\n")

        input(f"{CYAN}Press Enter to search again or continue...{RESET}")

def run_quiz():
    score = 0
    total = 5
    print_banner()
    print(f"{PURPLE}{BOLD}💘 THE LOVE LANGUAGE QUIZ 💘{RESET}")
    print(f"Test your romantic knowledge! Can you guess which language is saying 'I Love You'?\n")
    time.sleep(1)

    for round_num in range(1, total + 1):
        target = random.choice(LANGUAGES)
        # 3 wrong choices
        wrong_candidates = [l for l in LANGUAGES if l["id"] != target["id"]]
        distractors = random.sample(wrong_candidates, 3)
        options = distractors + [target]
        random.shuffle(options)

        correct_choice = options.index(target) + 1

        print(f"{GOLD}Question {round_num}/{total}:{RESET}")
        print(f"{WHITE}Which language expresses love as:{RESET} {HOT_PINK}{BOLD}\"{target['native']}\"{RESET} ({target['romanized']})?\n")

        for idx, opt in enumerate(options, 1):
            print(f"   {CYAN}{idx}){RESET} {opt['language']} ({opt['region']})")

        choice = input(f"\n{WHITE}Your answer (1-4): {RESET}").strip()
        if choice == str(correct_choice):
            print(f"{GREEN}{BOLD}✓ Correct! You are a true romantic! ❤️{RESET}\n")
            score += 1
        else:
            print(f"{RED}✗ Oops! The correct answer was: {target['language']} ({target['region']}){RESET}\n")
        time.sleep(1.2)

    print(f"{GOLD}════════════════════════════════════════════════{RESET}")
    print(f"Final Score: {score}/{total} points! 💖")
    if score == total:
        print(f"{HOT_PINK}Perfection! Cupid himself salutes you! 🏹💕{RESET}")
    elif score >= 3:
        print(f"{YELLOW}Well done! Your heart speaks across cultures! 💐{RESET}")
    else:
        print(f"{ROSE}Every journey of love begins with a single step! Keep learning! ✨{RESET}")
    input(f"\n{CYAN}Press Enter to return to menu...{RESET}")

def display_full_bouquet():
    print_banner()
    print(ASCII_BOUQUET)
    print(ASCII_HEART)
    print(f"\n{GOLD}💐 100 Languages • Infinite Love 💐{RESET}")
    input(f"\n{CYAN}Press Enter to return to menu...{RESET}")

def main():
    while True:
        print_banner()
        print(f"{WHITE}Choose an option:{RESET}")
        print(f"  {PINK}1){RESET} 💐 Display ASCII Flower Bouquet & Heart Art")
        print(f"  {PINK}2){RESET} 🎞️  Run Animated 100 Languages Slideshow")
        print(f"  {PINK}3){RESET} 🔍 Search 100 Languages of Love")
        print(f"  {PINK}4){RESET} 💘 Play Love Language Quiz")
        print(f"  {PINK}5){RESET} 📋 List All 100 Languages")
        print(f"  {PINK}6){RESET} 🚪 Exit")

        choice = input(f"\n{WHITE}Enter choice (1-6): {RESET}").strip()
        if choice == "1":
            display_full_bouquet()
        elif choice == "2":
            run_slideshow()
        elif choice == "3":
            run_search()
        elif choice == "4":
            run_quiz()
        elif choice == "5":
            print_banner()
            for item in LANGUAGES:
                print(f"{PINK}{item['id']:3d}.{RESET} {WHITE}{BOLD}{item['language']:22s}{RESET} | {HOT_PINK}{item['native']:30s}{RESET} | {YELLOW}{item['romanized']}{RESET}")
            input(f"\n{CYAN}Press Enter to return to menu...{RESET}")
        elif choice == "6":
            print(f"\n{HOT_PINK}With all our love, thank you! 💐❤️{RESET}\n")
            break

if __name__ == "__main__":
    main()
