import time
import numpy as np

from ui import print_ui, show_final_corruption
from solver import solve_with_numpy_step_by_step

LEVELS = {
    "1": (5, 0.35, 90, "Périmètre Réseau"),
    "2": (6, 0.40, 75, "Proxy Défensif"),
    "3": (7, 0.45, 60, "Noeud Central"),
    "4": (8, 0.50, 50, "Noyau Chiffré"),
    "5": (9, 0.55, 40, "Zone Critique"),
}

def parse_move(user_input, size):
    """
    Analyse la saisie utilisateur et retourne (row, col) en index 0-based.
    Formats acceptés:
      - "2,3" (format officiel)
      - "2 3" ou "2;3" (tolérance)
      - "23" pour une grille <= 9x9 (tolérance)
    """
    cleaned = user_input.strip()

    for separator in (",", ";", " "):
        if separator in cleaned:
            parts = [p for p in cleaned.split(separator) if p]
            if len(parts) != 2:
                raise ValueError("Format invalide")
            row, col = map(int, parts)
            break
    else:
        if cleaned.isdigit() and len(cleaned) == 2 and size <= 9:
            row, col = int(cleaned[0]), int(cleaned[1])
        else:
            raise ValueError("Format invalide")

    row -= 1
    col -= 1

    if not (0 <= row < size and 0 <= col < size):
        raise IndexError("Coordonnées hors grille")

    return row, col
def get_difficulty():

   #Menu interactif pour configurer la partie.
   #Retourne : (taille, densité, temps, nom_zone, is_bot_mode)




    while True:
        print("-------------------------------------------------------")
        print("ID   | ZONE CRITIQUE             | TAILLE   | DÉLAI")
        print("-------------------------------------------------------")
        print("[1]  | Périmètre Réseau          | 5x5      | 90s")
        print("[2]  | Proxy Défensif            | 6x6      | 75s")
        print("[3]  | Noeud Central             | 7x7      | 60s")
        print("[4]  | Noyau Chiffré             | 8x8      | 50s")
        print("[5]  | Zone Critique             | 9x9      | 40s")
        print("-------------------------------------------------------")

        choice = input("Choisissez un niveau (1-5) : ").strip()
        if choice in LEVELS:
            break
        print("Choix invalide. Veuillez entrer un nombre entre 1 et 5.\n")

    while True:
        mode = input("Mode de jeu [1] Manuel [2] IA : ").strip()
        if mode in ("1", "2"):
            break
        print("Choix invalide. Veuillez entrer 1 ou 2.\n")

    size, density, total_time, zone_name = LEVELS[choice]
    is_bot_mode = mode == "2"

    return size, density, total_time, zone_name, is_bot_mode


def play():
    #Boucle principale de l'application.

    size, density, total_time, diff_name, is_bot_mode = get_difficulty()

    # Solution binaire et indices cibles
    solution = (np.random.rand(size, size) < density).astype(int)
    row_hints = solution.sum(axis=1)
    col_hints = solution.sum(axis=0)

    player_grid = np.zeros((size, size), dtype=int)
    start_time = time.time()

    status_message = ""

    if is_bot_mode:
        bot_grid = solve_with_numpy_step_by_step(size, row_hints, col_hints)
        print_ui(bot_grid, row_hints, col_hints, total_time, total_time, diff_name)
        print("\n[IA] Solution proposée calculée par résolution matricielle")
        return

    while True:
        elapsed = int(time.time() - start_time)
        time_left = total_time - elapsed

        if time_left <= 0:
            show_final_corruption(size)
            print("\nÉchec : le système a été corrompu.")
            break
        remaining_targets = int(np.sum((solution == 1) & (player_grid == 0)))

        print_ui(player_grid, row_hints, col_hints, time_left, total_time, diff_name)
        print(f"\nCIBLES RESTANTES À TROUVER : {remaining_targets}")
        if status_message:
            print(status_message)
        status_message = ""

        if np.array_equal(player_grid, solution):
            print("\nSuccès : menace neutralisée.")
            break

        user_input = input("\nEntrer ligne,colonne (ex: 2,3) ou q pour quitter : ").strip()

        if user_input.lower() == "q":
            print("Session terminée.")
            break

        before_parse = time.time()
        try:
            row, col = parse_move(user_input, size)
            # Inversion 0 --> 1 ou 1 --> 0
            player_grid[row, col] = 1 - player_grid[row, col]

            if player_grid[row, col] == 1 and solution[row, col] == 0:
                status_message = "⚠️ Mauvaise sélection : cette case ne fait pas partie de la solution."
            elif player_grid[row, col] == 0 and solution[row, col] == 0:
                status_message = "ℹ️ Case incorrecte retirée."
            else:
                status_message = "✅ Sélection mise à jour."


        except (ValueError, IndexError) as e:
            if isinstance(e, ValueError):
                print("Entrée invalide. Formats acceptés: 2,3 | 2 3 | 23")
            else:
                print("Coordonnées hors grille.")
            # Ne pas pénaliser le joueur pour un mauvais format
            start_time += time.time() - before_parse
            time.sleep(0.8)
