import numpy as np
import time
import random

RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

def clear_screen():
    print("\033[2J\033[H", end="", flush=True)


def show_final_corruption(size):
    """
      Animation visuelle de 'crash' du système.
      """
    chars = ['@', '#', '$', '0', '1', 'X', '&', '!']
    for _ in range(25):
        clear_screen()
        print(f"{RED}[ALERTE] INTRUSION TERMINÉE : CONTRÔLE PERDU{RESET}\n")
        for _ in range(size + 3):
            line = "".join(random.choice(chars) for _ in range(size * 3))
            print(line)
        time.sleep(0.05)

    clear_screen()
    print(f"\n{RED}{'='*40}")
    print("   ☠  SYSTEM COMPROMISED  ☠")
    print(f"{'='*40}{RESET}\n")
    time.sleep(1)


def print_ui(grid, row_hints, col_hints, time_left, total_time, diff_name):
    """
      Affiche la grille de jeu et les indices.
      """
    clear_screen()

    time_color = RED if time_left < 15 else (YELLOW if time_left < 30 else CYAN)

    print(f"{CYAN}ZONE : {diff_name}{RESET}")
    print(
        f"SÉCURITÉ DU NOYAU : {time_color}{time_left}s{RESET}/"
        f"{total_time}s AVANT BRÈCHE\n"
    )

    print("SOMMES COL -> ", end="")
    for c in col_hints:
        print(f"{int(c)} ", end="")
    print("\n" + " " * 14 + "-" * (grid.shape[1] * 3))

    for i in range(grid.shape[0]):
        current_sum = int(np.sum(grid[i]))
        print(f"L{i + 1} ({int(row_hints[i])}) | ", end="")
        for j in range(grid.shape[1]):
            print("■ " if grid[i, j] == 1 else "· ", end="")
        print(f"| [{current_sum}]")