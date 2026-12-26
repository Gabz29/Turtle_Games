"""
===========================================================================
code_groupe5.py -- Simulation de survie de tortues avec turtle.

Rôle    : fait évoluer des tortues sur une carte océanique (déplacement,
          rebonds, chasse/fuite, prédation entre tortues, consommation de
          nourriture) jusqu'à ce qu'il n'en reste plus qu'une, déclarée
          gagnante.
Entrée  : aucune ; les paramètres de la partie sont définis dans le bloc
          __main__ (dimensions de fenêtre, nombre de tortues et de
          nourriture).
Sortie  : fenêtre graphique turtle affichant la simulation puis l'écran
          de victoire.
Note    : pygame est importé mais n'est pas utilisé (aucun son n'est joué).
============================================================================
"""

import random, turtle, time, math, pygame

# === 1. Géométrie et échelle ===

def move(tortue, pas, speed):
    """Avance une tortue d'un pas dont la vitesse dépend de sa taille."""
    rayon = turtle_to_radius(tortue)

    # vitesse réduite avec la taille : évite que les grandes tortues dominent aussi en rapidité
    if 0 < rayon < 10:
        vitesse = speed
    elif 10 <= rayon < 20:
        vitesse = speed - 1
    else:
        vitesse = speed - 2

    tortue.forward(pas*vitesse/speed)

def distance(tortue1, tortue2):
        """Calcule la distance euclidienne entre deux tortues."""
        x1, y1 = tortue1.pos()
        x2, y2 = tortue2.pos()
        return math.sqrt((x2-x1)**2 + (y2-y1)**2)

def turtle_to_radius(tortue):
    """Convertit la taille turtle d'une tortue en rayon, en pixels."""
    long_tortue = tortue.shapesize()[0] # shapesize()[0] renvoie la longueur de la tortue, en "cellules"
    rayon_pixel=20*(long_tortue/2) # 20px : taille de base de la forme 'turtle'
    return rayon_pixel


def size_to_scale(nb_pixels):
    """Convertit une taille en pixels en facteur d'échelle turtle."""
    taille=nb_pixels/20
    return taille

def bounce(tortue, width, height):
    """Fait rebondir une tortue sur les bords de la fenêtre de jeu."""
    x, y = tortue.pos()
    rayon = turtle_to_radius(tortue)
    angle_actuel=tortue.heading()

    # rebond sur un bord vertical : symétrie de l'angle par rapport à l'axe vertical
    if x >= width/2-rayon:
        tortue.setx(width/2-rayon)
        tortue.setheading(180-angle_actuel)
    elif x <= -width/2+rayon:
        tortue.setx(-width/2+rayon)
        tortue.setheading(180-angle_actuel)

    # rebond sur un bord horizontal : symétrie de l'angle par rapport à l'axe horizontal
    if y >= height/2-rayon:
        tortue.sety(height/2-rayon)
        tortue.setheading(-angle_actuel)
    elif y <= -height/2+rayon:
        tortue.sety(-height/2+rayon)
        tortue.setheading(-angle_actuel)

# === 2. Comportements des tortues ===

def eat(tortue, tortues):
    """Fait manger la plus petite tortue lors d'une collision entre deux tortues."""
    suppr_tort=[]
    for autre_tort in tortues:
        if autre_tort != tortue:
            dist=distance(tortue, autre_tort)
            if dist<=turtle_to_radius(tortue) + turtle_to_radius(autre_tort):
                taille1 = tortue.shapesize()[0]
                taille2 = autre_tort.shapesize()[0]
                if taille1>taille2:
                    new_taille = taille1+taille2*0.1 # la proie ne transmet que 10% de sa taille à la gagnante
                    tortue.shapesize(size_to_scale(new_taille*20))
                    autre_tort.hideturtle()
                    suppr_tort.append(autre_tort)
                else:
                    new_taille = taille1*0.1+taille2
                    autre_tort.shapesize(size_to_scale(new_taille*20))
                    tortue.hideturtle()
                    suppr_tort.append(tortue)
                break # une seule prédation par appel : la liste `tortues` ne doit pas être modifiée plus avant pendant qu'on l'itère
    for tortu in suppr_tort:
        if tortu in tortues: # la tortue a pu déjà être retirée par un appel eat() précédent dans la même boucle
            tortues.remove(tortu)

def eat_food(tortues, foods):
    """Fait grandir les tortues qui atteignent une boule de nourriture."""
    for tortue in tortues:
        for food in foods:
            dist=distance(tortue, food)
            if dist <= turtle_to_radius(tortue):
                food.hideturtle()
                foods.remove(food)
                taille_tortue = tortue.shapesize()[0]
                taille_food = size_to_scale(8)
                new_taille = taille_tortue + taille_food*0.3 # une nourriture ne fait grandir la tortue que de 30% de sa propre taille
                tortue.shapesize(size_to_scale(new_taille*20))

def chasse_fuite(tortue, tortues):
    """Fait chasser ou fuir une tortue selon la taille des tortues à proximité."""
    for autre_tort in tortues:
        if autre_tort != tortue:
            dist=distance(tortue, autre_tort)
            rayon_tortue=turtle_to_radius(tortue)
            if dist < rayon_tortue*3:
                taille_tortue=tortue.shapesize()[0]
                taille_autre_tort=autre_tort.shapesize()[0]
                if taille_tortue > taille_autre_tort:
                    tortue.setheading(tortue.towards(autre_tort.pos()))
                    move(tortue, 6, 6)
                else:
                    tortue.setheading(tortue.towards(autre_tort.pos()) + 180)  # fuite : cap vers la proie + 180° = direction opposée
                    move(tortue, 6, 6)


# === 3. Fin de partie et lancement ===

def message_fin(couleur_gagnant, contour_gagnant):
    """Affiche l'écran de fin de partie avec la tortue gagnante.

    Args:
        couleur_gagnant: Couleur de remplissage de la tortue gagnante.
        contour_gagnant: Couleur de contour de la tortue gagnante.
    """
    window = turtle.Screen()
    window.clear()
    window.bgcolor("white")

    victoire = turtle.Turtle()
    victoire.penup()
    victoire.shape('turtle')
    victoire.fillcolor(couleur_gagnant)
    victoire.pencolor(contour_gagnant)
    victoire.shapesize(10)
    victoire.goto(0, -50)


    message = turtle.Turtle()
    message.penup()
    message.goto(0, 75)
    message.write(f"La tortue gagnante du jeu est : {couleur_gagnant}", align="center", font=("Arial", 25, "bold"))


    # mainloop() bloque et maintient la fenêtre de fin ouverte
    turtle.mainloop()


def main(width, height, n, w):
    """Configure la fenêtre de jeu, crée les tortues et la nourriture, puis lance la boucle de jeu.

    Args:
        width: Largeur de la fenêtre de jeu, en pixels.
        height: Hauteur de la fenêtre de jeu, en pixels.
        n: Nombre de tortues à créer au début de la partie.
        w: Nombre de boules de nourriture à créer au début de la partie.
    """
    window = turtle.Screen()
    window.title("Projet A1 2024")
    window.setup(width=width, height=height)
    window.tracer(0) # animation automatique désactivée : le rafraîchissement se fait via update() dans la boucle principale

    window.bgpic("ocean_2.png")
    window.update()


    couleurs=["red","green","yellow","purple","orange","cyan","blue","pink","aliceblue","antiquewhite","aqua","aquamarine","azure","bisque","blue","blueviolet","brown","burlywood","cadetblue","chartreuse","chocolate","coral","cornflowerblue","cornsilk","crimson","cyan","darkblue","darkcyan","darkgoldenrod","darkgreen","darkkhaki","darkmagenta","darkolivegreen","darkorange"]

    tortues=[]

    for _ in range(n):
        tortue = turtle.Turtle()

        c1=random.choice(couleurs)
        c2=random.choice(couleurs)
        tortue.shape('turtle')
        tortue.pencolor(c1)
        tortue.fillcolor(c2)
        tortue.up() # empêche de laisser une trace lors des déplacements

        x = random.randint(-width//2+50,width//2-50)
        y = random.randint(-height//2+50,height//2-50)
        tortue.goto(x, y)  

        angle = random.randint(0, 360)
        tortue.setheading(angle)

        tortue.turtlesize(size_to_scale(random.randint(20, 40)))
        radius = turtle_to_radius(tortue)
        print(f"La taille du rayon est: {radius} pixels")
        tortues.append(tortue)

    foods=[]

    for _ in range(w):
        food = turtle.Turtle()
        food.shape('circle')
        food.fillcolor('red')
        food.up()

        x = random.randint(-width//2+50,width//2-50)
        y = random.randint(-height//2+50,height//2-50)
        food.goto(x, y)

        food.turtlesize(size_to_scale(5))
        foods.append(food)

    # === Boucle principale ===
    while True:
        window.update() # nécessaire car l'animation automatique est désactivée (tracer(0))
        for tortue in tortues:
            move(tortue, 6,6)
            bounce(tortue, width, height)
            tortue.setheading(tortue.heading() + random.randint(-5, 5)) # variation aléatoire du cap : donne un effet de nage
            eat(tortue, tortues)
            eat_food(tortues, foods)
            chasse_fuite(tortue, tortues)
        time.sleep(0.05,) # pause pour contrôler la vitesse de la boucle

        if len(tortues) == 1:
            couleur_gagnant = tortues[0].fillcolor()
            contour_gagnant = tortues[0].pencolor()
            message_fin(couleur_gagnant, contour_gagnant)
            tortues[0].hideturtle() # masque la dernière tortue restante

# Exécution du programme principal
if __name__ == "__main__":
    WIDTH, HEIGHT = 1200, 675
    n = 60 # nombre de tortues au début du jeu
    w = 75 # nombre de nourriture au début du jeu
    main(WIDTH, HEIGHT, n, w)
