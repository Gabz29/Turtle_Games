# Turtle Games

Simulation graphique de survie entre tortues, réalisée avec le module `turtle` de Python.

## Aperçu

![Décor du jeu](ocean_2.png)

*Fond océanique utilisé pour la fenêtre de simulation.*

## Fonctionnalités

- Fait évoluer un nombre configurable de tortues de taille, couleur et position aléatoires sur une carte océanique.
- Fait grandir les tortues qui mangent de la nourriture ou des tortues plus petites qu'elles.
- Fait fuir les tortues face à une tortue plus grande, et rebondir sur les bords de l'écran.
- Déclare une gagnante et affiche un écran de victoire quand il ne reste plus qu'une tortue.

## Prérequis

- Python 3
- Le module [`pygame`](https://www.pygame.org/)

## Installation

```bash
git clone <url-du-depot>
cd Turtle_Games
pip install pygame
```

## Utilisation

```bash
python code_groupe5.py
```

Une fenêtre de simulation s'ouvre avec le fond `ocean_2.png` : les tortues se déplacent, se chassent et se nourrissent automatiquement jusqu'à ce qu'il n'en reste plus qu'une, déclarée gagnante.

## Configuration

Les paramètres de la partie se modifient à la fin du fichier [code_groupe5.py](code_groupe5.py) :

| Variable | Rôle | Défaut |
|---|---|---|
| `WIDTH, HEIGHT` | Dimensions de la fenêtre de jeu, en pixels | `1200, 675` |
| `n` | Nombre de tortues au début de la partie | `60` |
| `w` | Nombre de boules de nourriture au début de la partie | `75` |

## Structure du projet

| Fichier | Description |
|---|---|
| `code_groupe5.py` | Script principal contenant toute la logique du jeu |
| `ocean_2.png` | Image de fond utilisée pour la fenêtre de simulation |

## Technologies

Python 3, `turtle` (bibliothèque standard) et `pygame`.
