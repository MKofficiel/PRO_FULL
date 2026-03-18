# PRO1027 – Travail Pratique #1
## Système de neutralisation de noeuds de corruption

> **Cours** : PRO1027 – Programmation scientifique en C | **Session** : Hiver 2026 | **Pondération** : 15 %

---

## Membres de l'équipe

| Membre | Rôle |
|--------|------|
| Jacob Lee Badende | Interface console (`print_ui`, `show_final_corruption`) |
| Christ Dahoud Ryann Gorée | Logique de jeu (`play`, `get_difficulty`) |
| Yimin Guo | Solveur matriciel (`solve_with_numpy_step_by_step`) |
| Mohamed Kondombo | Intégration finale, tests et rapport |

---

## Description

Application console en **Python 3 + NumPy** sur le thème de la cybersécurité.

Le programme génère une grille binaire secrète, calcule les sommes cibles par ligne et par colonne, puis propose deux modes de résolution :

- **Mode manuel** — le joueur active/désactive des cases sous contrainte de temps
- **Mode IA** — résolution automatique par système linéaire `AX = B` via `np.linalg.lstsq()`

L'interface utilise des couleurs ANSI et un univers visuel de type *système corrompu*.

---

## Objectifs pédagogiques

- Manipulation de matrices avec **NumPy** (`np.random.rand`, `np.zeros`, `sum`, `array_equal`)
- Résolution de systèmes linéaires sous la forme **AX = B**
- Structures de données multidimensionnelles
- Conception d'une application modulaire en Python

---

## Structure du projet

```text
PRO1027/
├── main.py          # Point d'entrée
├── play.py          # Logique de jeu, menu, boucle principale
├── ui.py            # Affichage grille, animation d'échec
├── solver.py        # Solveur matriciel (lstsq)
├── README.md
└── rapport.pdf
```

| Fichier | Fonctions principales | Description |
|---------|----------------------|-------------|
| `main.py` | `main` | Lance `play()` avec gestion du `KeyboardInterrupt` |
| `play.py` | `get_difficulty()`, `play()`, `parse_move()` | Menu 5 niveaux, boucle de jeu, validation des entrées |
| `ui.py` | `print_ui()`, `show_final_corruption()` | Rendu console avec couleurs ANSI, animation de crash |
| `solver.py` | `solve_with_numpy_step_by_step()` | Construction de A et B, résolution par moindres carrés |

---

## Fonctionnalités

### Menu interactif (`get_difficulty`)
- 5 niveaux de difficulté (5x5 à 9x9, densité et temps variables)
- Choix du mode : manuel ou IA
- Validation des entrées utilisateur

### Jeu en mode manuel (`play`)
- Grille secrète générée avec `np.random.rand() < densité`
- Toggle des cases (0 → 1 et 1 → 0) par coordonnées `ligne,colonne`
- Chronomètre avec alerte visuelle (rouge sous 15s)
- Détection de victoire par `np.array_equal()`
- Gestion des entrées invalides sans pénalité de temps

### Solveur IA (`solve_with_numpy_step_by_step`)
- Formulation du puzzle en système linéaire `AX = B`
- Matrice `A` de taille `(2n, n²)` : contraintes lignes + colonnes
- Résolution par `np.linalg.lstsq(A, B, rcond=None)`
- Post-traitement : `clip(0,1)` → `round()` → `astype(int)`

### Animation d'échec (`show_final_corruption`)
- 25 frames de caractères aléatoires (`@`, `#`, `$`, `0`, `1`, `X`)
- Message final : **SYSTEM COMPROMISED**

---

## Installation et exécution

```bash
# Prérequis
pip install numpy

# Lancement
python main.py
```

---

## Contraintes techniques

| Contrainte | Détail |
|-----------|--------|
| Langage | Python 3 uniquement |
| Bibliothèque | NumPy uniquement |
| Remise | Fichier `.zip` contenant les `.py` + le rapport |

---

## Avancement

- [x] Choix du thème visuel
- [x] Menu interactif
- [x] Génération de la solution secrète
- [x] Calcul des indices
- [x] Affichage console
- [x] Gestion du mode manuel
- [x] Gestion du mode IA
- [x] Animation d'échec
- [x] Tests complets
- [x] Rapport final
- [x] Compression `.zip` pour la remise
