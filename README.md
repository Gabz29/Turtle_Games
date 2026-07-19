# Turtle Games — Simulation de survie de tortues 🐢

Simulation graphique réalisée avec le module `turtle` de Python : des tortues de tailles et couleurs aléatoires évoluent dans un environnement océanique, se nourrissent, se chassent et s'entre-dévorent jusqu'à ce qu'il n'en reste qu'une seule.

![Fond de l'océan](ocean_2.png)

## Principe du jeu

- `n` tortues sont placées aléatoirement sur la carte, avec une taille, une position et un angle de déplacement aléatoires.
- `w` boules de nourriture sont disséminées sur la carte.
- À chaque tour de boucle :
  - chaque tortue avance (la vitesse diminue avec sa taille) ;
  - elle rebondit sur les bords de l'écran ;
  - elle attaque et mange les tortues plus petites qui se trouve à sa portée (grandissant à chaque proie) et fuit les tortues plus grandes ;
- La partie s'arrête lorsqu'il ne reste plus qu'une seule tortue, déclarée gagnante, et un écran de victoire s'affiche.

## Prérequis

- Python 3
- Le module [`pygame`](https://www.pygame.org/) :

  ```bash
  pip install pygame
  ```

- Le module `turtle` (inclus dans la bibliothèque standard de Python)

## Lancer le jeu

Depuis le dossier du projet :

```bash
python code_groupe5.py
```

Une fenêtre de simulation s'ouvre avec le fond `ocean_2.png` et les tortues commencent à évoluer automatiquement.

## Configuration

Les paramètres de la partie se modifient à la fin du fichier [code_groupe5.py](code_groupe5.py) :

```python
WIDTH, HEIGHT = 1200, 675  # Dimensions de la fenêtre
n = 60                     # Nombre de tortues au début du jeu
w = 75                     # Nombre de nourriture au début du jeu
```

## Structure du projet

| Fichier | Description |
|---|---|
| `code_groupe5.py` | Script principal contenant toute la logique du jeu |
| `ocean_2.png` | Image de fond utilisée pour la fenêtre de simulation |

## Fonctions principales

- `move` : déplace une tortue en fonction de sa vitesse (dépendante de sa taille).
- `distance` : calcule la distance euclidienne entre deux tortues.
- `turtle_to_radius` / `size_to_scale` : conversions entre l'échelle `turtle` et un rayon en pixels.
- `bounce` : gère le rebond des tortues sur les bords de l'écran.
- `eat` : gère la loi du plus fort entre deux tortues qui se croisent.
- `eat_food` : gère la consommation de nourriture par les tortues.
- `chasse_fuite` : fait chasser ou fuir une tortue selon la taille des tortues environnantes.
- `message_fin` : affiche l'écran de fin avec la tortue gagnante.
- `main` : initialise la fenêtre, crée les tortues/nourriture et lance la boucle de jeu.
