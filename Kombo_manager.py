import json
import os
import sys
from colorama import init, Fore, Style

init(autoreset=True)


# ================================================================
# CONSTANTS
# ================================================================

# PS buttons → number standard (MK universal)
# 1=Front Punch  2=Back Punch  3=Front Kick  4=Back Kick
PS_TO_XBOX = {
    "1": "X",
    "2": "Y",
    "3": "A",
    "4": "B",
}

PS_TO_NUM = {
    "X": "1 (FP)",
    "Y": "2 (BP)",
    "A": "3 (FK)",
    "B": "4 (BK)",
}

LAYOUT_LABELS = {
    "ps":   {"1": "□", "2": "△", "3": "✕", "4": "○"},
    "xbox": {"1": "X", "2": "Y",  "3": "A", "4": "B"},
    "num":  {"1": "1", "2": "2",  "3": "3", "4": "4"},
}

NOTATION_LEGEND = {
    "~":    "cancel / link (chain attacks)",
    "DF":   "↓→ (down-forward diagonal)",
    "DB":   "↓← (down-back diagonal)",
    "BF":   "←→ (back-to-forward motion)",
    "DU":   "↓↑ (down-up / uppercut motion)",
    "J":    "jump",
    "DASH": "quick dash forward",
    "EX":   "enhanced version of the move (costs meter)",
    "FB":   "Fatal Blow (super attack, available on low health)",
    "AIR":  "perform in the air",
    "BK":   "block button",
    "UP+K": "up + kick",
    "F+K":  "forward + kick",
}

DATA_FILE = "combos.json"


# ================================================================
# HELPERS
# ================================================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause(msg="\nPress ENTER to continue..."):
    input(Fore.CYAN + msg)


def header(title: str):
    width = 62
    print()
    print(Fore.CYAN + "╔" + "═" * width + "╗")
    print(Fore.CYAN + "║" + Fore.YELLOW + Style.BRIGHT + f" {title:<{width - 1}}" + Fore.CYAN + "║")
    print(Fore.CYAN + "╚" + "═" * width + "╝")


def subheader(text: str):
    print(Fore.CYAN + f"  ┌─ {text}")


def info(text: str):
    print(Fore.WHITE + f"  {text}")


def dim(text: str):
    print(Fore.WHITE + Style.DIM + f"  {text}")


def error(text: str):
    print(Fore.RED + f"  ✗ {text}")


def success(text: str):
    print(Fore.GREEN + f"  ✓ {text}")


def divider():
    print(Fore.CYAN + Style.DIM + "  " + "─" * 58)


def numbered_list(items: list, color=Fore.WHITE):
    for i, item in enumerate(items):
        print(color + f"  [{i}] {item}")


def get_input(prompt: str) -> str:
    try:
        raw = input(Fore.CYAN + f"\n  {prompt} " + Fore.WHITE).strip()
    except (KeyboardInterrupt, EOFError):
        return "q"
    low = raw.lower()
    if low in ("m", "menu"):
        return "MAIN"
    if low in ("b", "back", "atras", "atrás"):
        return "BACK"
    if low in ("l", "legend"):
        return "LEGEND"
    if low in ("q", "quit", "exit"):
        return "QUIT"
    if low in ("c", "layout"):
        return "LAYOUT"
    return raw


# ================================================================
# DATA LAYER
# ================================================================

def load_data(path: str) -> dict:
    if not os.path.exists(path):
        print(Fore.RED + f"Error: file '{path}' not found")
        sys.exit(1)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(Fore.RED + f"Error reading JSON: {e}")
        sys.exit(1)


def list_games(data: dict) -> list:
    return list(data.get("games", {}).keys())


def list_characters(data: dict, game: str) -> list:
    return list(data["games"][game]["characters"].keys())


def list_categories(data: dict, game: str, character: str) -> list:
    return list(data["games"][game]["characters"][character]["combo_categories"].keys())


def get_combos(data: dict, game: str, character: str, category: str) -> list:
    return data["games"][game]["characters"][character]["combo_categories"][category]["combos"]


# ================================================================
# TRANSLATION
# ================================================================

def translate_combo(combo: str, layout: str) -> str:
    """Translate button notation based on controller layout.

    In MK notation every digit 1-4 is always a button press, never a plain
    number, so replacing all of them is safe and correct.
    Layouts: 'num' (default/universal), 'ps' (□△✕○), 'xbox' (X Y A B).
    """
    import re
    mapping = LAYOUT_LABELS.get(layout, LAYOUT_LABELS["num"])
    return re.sub(r'[1-4]', lambda m: mapping.get(m.group(0), m.group(0)), combo)


def translate_combos(combos: list, layout: str) -> list:
    return [translate_combo(c, layout) for c in combos]


# ================================================================
# LEGEND
# ================================================================

def show_legend():
    clear()
    header("NOTATION LEGEND")
    print()
    for symbol, desc in NOTATION_LEGEND.items():
        print(Fore.YELLOW + f"  {symbol:<8}" + Fore.WHITE + f"→  {desc}")
    pause()


# ================================================================
# LAYOUT SELECTOR
# ================================================================

def select_layout(current: str) -> str:
    clear()
    header("SELECT CONTROLLER LAYOUT")
    print()
    options = [
        "num  → Universal / Numeric   (1 2 3 4)  ← MK standard",
        "ps   → PlayStation           (□ △ ✕ ○)",
        "xbox → Xbox / PC             (X Y A B)",
    ]
    numbered_list(options, Fore.WHITE)
    divider()
    dim("Current layout: " + current.upper())
    print()
    choice = get_input("Select [0/1/2]:")
    if choice == "0":
        success("Layout set to Numeric (universal)")
        pause()
        return "num"
    if choice == "1":
        success("Layout set to PlayStation")
        pause()
        return "ps"
    if choice == "2":
        success("Layout set to Xbox")
        pause()
        return "xbox"
    return current


# ================================================================
# MENUS
# ================================================================

def select_game(data: dict) -> str | None:
    games = list_games(data)
    while True:
        clear()
        header("MK COMBO BOOK  ─  SELECT GAME")
        print()
        numbered_list(games, Fore.YELLOW)
        divider()
        dim("L=legend  Q=quit")
        choice = get_input("Select game:")

        if choice == "LEGEND":
            show_legend()
        elif choice == "QUIT":
            return None
        elif choice.isdigit() and int(choice) < len(games):
            return games[int(choice)]
        elif choice not in ("MAIN", "BACK", "LAYOUT"):
            error("Invalid option")


def select_character(data: dict, game: str) -> str | None:
    chars = list_characters(data, game)
    while True:
        clear()
        header(f"{game}  ─  SELECT CHARACTER")
        print()
        numbered_list(chars, Fore.GREEN)
        divider()
        dim("B=back  M=menu  L=legend")
        choice = get_input("Select character:")

        if choice == "LEGEND":
            show_legend()
        elif choice in ("BACK", "MAIN", "QUIT"):
            return choice
        elif choice.isdigit() and int(choice) < len(chars):
            return chars[int(choice)]
        else:
            error("Invalid option")


def select_category(data: dict, game: str, character: str) -> str | None:
    cats = list_categories(data, game, character)
    while True:
        clear()
        header(f"{character}  ─  CATEGORIES")
        subheader(game)
        print()
        numbered_list(cats, Fore.MAGENTA)
        divider()
        dim("B=back  M=menu  L=legend")
        choice = get_input("Select category:")

        if choice == "LEGEND":
            show_legend()
        elif choice in ("BACK", "MAIN", "QUIT"):
            return choice
        elif choice.isdigit() and int(choice) < len(cats):
            return cats[int(choice)]
        else:
            error("Invalid option")


def show_combos(data: dict, game: str, character: str, category: str, layout: str) -> str:
    combos_raw = get_combos(data, game, character, category)
    combos = translate_combos(combos_raw, layout)

    while True:
        clear()
        header(f"{character}  ─  {category.upper()}")
        subheader(f"{game}  │  Layout: {layout.upper()}")
        print()

        for i, combo in enumerate(combos):
            print(Fore.YELLOW + f"  [{i}]" + Fore.WHITE + f"  {combo}")

        divider()
        dim("B=back  M=menu  L=legend  C=change layout")

        choice = get_input("→")

        if choice == "LEGEND":
            show_legend()
        elif choice in ("BACK", "MAIN", "QUIT"):
            return choice
        elif choice == "LAYOUT":
            return "LAYOUT"
        elif choice.isdigit():
            idx = int(choice)
            if idx < len(combos):
                clear()
                header(f"COMBO #{idx}")
                print()
                print(Fore.YELLOW + Style.BRIGHT + f"  {combos[idx]}")
                print()
                dim(f"PS original: {combos_raw[idx]}")
                pause()
            else:
                error("Index out of range")
        # anything else: redraw silently


# ================================================================
# MAIN LOOP
# ================================================================

def run(data: dict):
    layout = "num"   # default layout: universal numeric standard

    clear()
    print(Fore.CYAN + Style.BRIGHT + """
  ╔══════════════════════════════════════╗
  ║   MK COMBO BOOK  v2.0       @sug023  ║
  ╚══════════════════════════════════════╝
""")
    games_count = len(list_games(data))
    success(f"{games_count} game(s) loaded from '{DATA_FILE}'")
    pause()

    # Each level loops independently so BACK always goes one level up:
    #   game → character → category → combos
    # MAIN jumps back to game select from anywhere.
    # QUIT exits immediately from anywhere.

    while True:
        # ── GAME ──────────────────────────────────────────────────────
        game = select_game(data)
        if game is None:            # QUIT from game select
            break

        # ── CHARACTER ─────────────────────────────────────────────────
        while True:
            char = select_character(data, game)
            if char == "QUIT":
                _exit()
            if char in ("BACK", "MAIN"):
                break               # back to game select

            # ── CATEGORY ──────────────────────────────────────────────
            while True:
                cat = select_category(data, game, char)
                if cat == "QUIT":
                    _exit()
                if cat == "MAIN":
                    char = "MAIN"   # bubble up to character loop
                    break
                if cat == "BACK":
                    break           # back to character select

                # ── COMBOS ────────────────────────────────────────────
                while True:
                    result = show_combos(data, game, char, cat, layout)
                    if result == "QUIT":
                        _exit()
                    if result == "LAYOUT":
                        layout = select_layout(layout)
                        continue    # redraw combos with new layout
                    if result == "MAIN":
                        cat = "MAIN"    # bubble up through category loop
                        char = "MAIN"   # bubble up through character loop
                    break               # BACK or MAIN: exit combos loop

                if cat == "MAIN":
                    break           # exit category loop → back to game

            if char == "MAIN":
                break               # exit character loop → back to game

    # ── EXIT ──────────────────────────────────────────────────────────
    _exit()


def _exit():
    clear()
    print(Fore.CYAN + "\n  See you! Keep practicing those combos.\n")
    sys.exit(0)


# ================================================================
# ENTRY POINT
# ================================================================

if __name__ == "__main__":
    data = load_data(DATA_FILE)
    run(data)