import numpy as np
import time

from ui import YELLOW, RESET

BLUE = "\033[94m"
GREEN = "\033[92m"

#SYS = Système
def solve_with_numpy_step_by_step(size, row_hints, col_hints):
    """
    Résout le puzzle en formulant les contraintes sous AX = B.
    """
    print(f"{BLUE}[SYS] Initialisation du solveur matriciel...{RESET}")
    time.sleep(0.3)

    num_equations = 2 * size
    num_variables = size * size

    print(
        f"{BLUE}[SYS] Construction de A ({num_equations} équations, "
        f"{num_variables} variables)...{RESET}"
    )
    A = np.zeros((num_equations, num_variables), dtype=int)

    # Contraintes des lignes
    for i in range(size):
        for j in range(size):
            A[i, i * size + j] = 1
    print(f"{BLUE}[SYS] Construction du vecteur B (indices lignes + colonnes)...{RESET}")

    # Contraintes des colonnes
    for j in range(size):
        for i in range(size):
            A[size + j, i * size + j] = 1

    B = np.concatenate((row_hints, col_hints))

    print(f"{YELLOW}[SYS] Résolution avec np.linalg.lstsq()...{RESET}")
    time.sleep(0.3)

    x, residuals, rank, s = np.linalg.lstsq(A, B, rcond=None)
    print(f"{YELLOW}[SYS] Rang de A : {rank} | Résidus : {residuals}{RESET}")

    result = np.round(np.clip(x.reshape((size, size)), 0, 1)).astype(int)

    print(f"{GREEN}[OK] Solution générée.{RESET}")
    time.sleep(0.5)

    return result
