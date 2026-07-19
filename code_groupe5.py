import random, turtle, time, math, pygame # Importation de la bibliothèque pour les fonctions aléatoires, pour les tortues, pour le temps, pour les fonctions mathématiques et le son

# Fonction pour faire avancer une tortue avec une certaine vitesse
def move(tortue, pas, speed):
    rayon = turtle_to_radius(tortue) # Conversion de la taille de la tortue en rayon
    
    # Vitesse de déplacement en fonction de la taille de la tortue
    if 0 < rayon < 10:
        vitesse = speed
    elif 10 <= rayon < 20:
        vitesse = speed - 1
    else:
        vitesse = speed - 2
    
    # Déplacer la tortue en fonction de la vitesse réelle calculée
    tortue.forward(pas*vitesse/speed)

# Fonction pour calculer la distance entre deux tortues
def distance(tortue1, tortue2):
        x1, y1 = tortue1.pos() # Obtention de la position de la première tortue
        x2, y2 = tortue2.pos() # Obtention de la position de la deuxième tortue
        return math.sqrt((x2-x1)**2 + (y2-y1)**2) # Calcul de la distance entre les deux positions

# Fonction pour renvoyer le rayon de la tortue en pixels
def turtle_to_radius(tortue):
    long_tortue = tortue.shapesize()[0] # récupère uniquement la longueur de la cellule
    rayon_pixel=20*(long_tortue/2) # obtention du rayon en pixel
    return rayon_pixel


# Fonction pour convertir une taille en pixels, avec l'échelle
def size_to_scale(nb_pixels):
    taille=nb_pixels/20 # obtention de la taille avec echelle
    return taille

# Fonction pour faire rebondir les tortues lorsqu'elles touchent les bords de l'écran
def bounce(tortue, width, height):
    x, y = tortue.pos() # Récupère la position actuelle de la tortue
    rayon = turtle_to_radius(tortue) # Calcul du rayon de la tortue
    angle_actuel=tortue.heading() # Récupère l'angle actuel de la tortue
    
    # condition sur x, changement d'angle en cas de collision avec les bords verticaux
    if x >= width/2-rayon:
        tortue.setx(width/2-rayon)
        tortue.setheading(180-angle_actuel)
    elif x <= -width/2+rayon:
        tortue.setx(-width/2+rayon)
        tortue.setheading(180-angle_actuel)
    
    # condition sur y, changement d'angle en cas de collision avec les bords horizontaux
    if y >= height/2-rayon:
        tortue.sety(height/2-rayon)
        tortue.setheading(-angle_actuel)
    elif y <= -height/2+rayon:
        tortue.sety(-height/2+rayon)
        tortue.setheading(-angle_actuel)

# Fonction pour gérer les collisions et la 'loi du plus fort' entre les tortues
def eat(tortue, tortues):
    suppr_tort=[] # Liste pour stocker les tortues à supprimer
    for autre_tort in tortues:
        if autre_tort != tortue: # Vérification que les deux tortues soient différentes
            dist=distance(tortue, autre_tort) # Appel de la fonction distance pour la calculer entre deux tortues
            if dist<=turtle_to_radius(tortue) + turtle_to_radius(autre_tort): # Vérification de la collision
                taille1 = tortue.shapesize()[0] # Taille de la première tortue
                taille2 = autre_tort.shapesize()[0] # Taille de la deuxième tortue
                if taille1>taille2:
                    new_taille = taille1+taille2*0.1 # Augmentation de la taille de la tortue gagnante
                    tortue.shapesize(size_to_scale(new_taille*20))
                    autre_tort.hideturtle() # Masquer l'autre tortue
                    suppr_tort.append(autre_tort) # Ajouter l'autre tortue à la liste des tortues à supprimer
                else:
                    new_taille = taille1*0.1+taille2 # Augmentation de la taille de la tortue gagnante
                    autre_tort.shapesize(size_to_scale(new_taille*20))
                    tortue.hideturtle() # Masquer la première tortue
                    suppr_tort.append(tortue) # Ajouter la première tortue à la liste des tortues à supprimer
                break # Si une tortue est mangée, la boucle s'arrête
    for tortu in suppr_tort: # Boucle pour supprimer les tortues de la liste
        if tortu in tortues: # Vérification que la tortue y est toujours
            tortues.remove(tortu) # Suppression de la tortue

# Fonction pour gérer les tortues qui mangent les boules de nourriture
def eat_food(tortues, foods):
    for tortue in tortues:
        for food in foods:
            dist=distance(tortue, food) # Appel de la fonction distance pour la calculer entre une tortue et une nourriture
            if dist <= turtle_to_radius(tortue): #Vérification que la tortue atteint la nourriture
                food.hideturtle() # Masquer la nourriture
                foods.remove(food) # Supprimer la nourriture de la liste
                taille_tortue = tortue.shapesize()[0] # Taille de la tortue
                taille_food = size_to_scale(8) # Taille de la nourriture
                new_taille = taille_tortue + taille_food*0.3 # Augmentation de la taille de la tortue
                tortue.shapesize(size_to_scale(new_taille*20))

# Fonction pour les comportements de chasse et de fuite entre les tortues
def chasse_fuite(tortue, tortues):
    for autre_tort in tortues:
        if autre_tort != tortue:
            dist=distance(tortue, autre_tort) # Appel de la fonction distance pour calculer la distance entre deux tortues
            rayon_tortue=turtle_to_radius(tortue) # Rayon de la tortue actuelle
            if dist < rayon_tortue*3:
                taille_tortue=tortue.shapesize()[0] # Taille de la tortue actuelle
                taille_autre_tort=autre_tort.shapesize()[0] # Taille de l'autre tortue
                if taille_tortue > taille_autre_tort: # La tortue actuelle est plus grande, donc elle chasse l'autre tortue
                    tortue.setheading(tortue.towards(autre_tort.pos()))
                    move(tortue, 6, 6)  # Déplace la tortue actuelle vers l'autre tortue
                else: # La tortue actuelle est plus petite, donc elle fuit l'autre tortue
                    tortue.setheading(tortue.towards(autre_tort.pos()) + 180)  # Fuir dans la direction opposée
                    move(tortue, 6, 6)  # Déplace la tortue actuelle loin de l'autre tortue


# Fonction pour afficher le message de fin de jeu
def message_fin(couleur_gagnant, contour_gagnant):
    # Création de la fenêtre pour afficher le message de fin
    window = turtle.Screen() # Créer l'écran
    window.clear() # Netoyer l'écran
    window.bgcolor("white") # Écran blanc

    # Création de la tortue gagnante
    victoire = turtle.Turtle()
    victoire.penup()  # Empêche la tortue de dessiner lorsqu'elle se déplace
    victoire.shape('turtle')  # Forme de la tortue
    victoire.fillcolor(couleur_gagnant)  # Couleur de remplissage de la tortue gagnante
    victoire.pencolor(contour_gagnant)  # Couleur du contour de la tortue gagnante
    victoire.shapesize(10)  # Ajuster la taille de la tortue gagnante
    victoire.goto(0, -50)  # Position de la tortue gagnante au centre de l'écran de fin
    

    # Affichage du message de fin pour le gagnant
    message = turtle.Turtle()
    message.penup()  # Empêche la tortue de dessiner lorsqu'elle se déplace
    message.goto(0, 75)
    message.write(f"La tortue gagnante du jeu est : {couleur_gagnant}", align="center", font=("Arial", 25, "bold"))


    # Maintient la fenêtre de fin ouverte
    turtle.mainloop()


# Fonction pour créer le jeu et les tortues
def main(width, height, n, w):
    # Configuration de la fenêtre du jeu
    window = turtle.Screen() # Création de la fenêtre de jeu
    window.title("Projet A1 2024") # Titre de la fenêtre
    window.setup(width=width, height=height) # Configuration de la taille de la fenêtre
    window.tracer(0) # Animation désactivée
    
    window.bgpic("ocean_2.png") # Ajout d'un image de fond
    window.update()


    couleurs=["red","green","yellow","purple","orange","cyan","blue","pink","aliceblue","antiquewhite","aqua","aquamarine","azure","bisque","blue","blueviolet","brown","burlywood","cadetblue","chartreuse","chocolate","coral","cornflowerblue","cornsilk","crimson","cyan","darkblue","darkcyan","darkgoldenrod","darkgreen","darkkhaki","darkmagenta","darkolivegreen","darkorange"] # Liste des couleurs possibles

    tortues=[] # liste qui recupère les tortues créées

    for _ in range(n): # Boucle pour créer 'n' tortues
        tortue = turtle.Turtle() # Création d'une nouvelle tortue

        # affichage de la tortue
        c1=random.choice(couleurs)
        c2=random.choice(couleurs)
        tortue.shape('turtle') # Définir la forme de la tortue
        tortue.pencolor(c1) # Définir la couleur de bordure
        tortue.fillcolor(c2) # Définir la couleur de remplissage
        tortue.up() # Pas de tracer des mouvements des tortues

        # position aléatoire
        x = random.randint(-width//2+50,width//2-50)
        y = random.randint(-height//2+50,height//2-50)
        tortue.goto(x, y)  

        # angle aléatoire
        angle = random.randint(0, 360)
        tortue.setheading(angle)

        # taille alétoire
        tortue.turtlesize(size_to_scale(random.randint(20, 40))) # la taille de la tortue est déterminée de manière aléatoire
        radius = turtle_to_radius(tortue) # récupére la taille en pixels
        print(f"La taille du rayon est: {radius} pixels") # renvoi la taille en pixels
        tortues.append(tortue)

    foods=[] # liste qui recupère la nourriture créée

    for _ in range(w): # Boucle pour créer pour 'x' nourriture
        food = turtle.Turtle() # Création de nourriture
        # affichage de la tortue
        food.shape('circle') # Définir la forme de la tortue
        food.fillcolor('red') # Définir la couleur de remplissage
        food.up() # Pas de tracer des mouvements des tortues

        # position aléatoire
        x = random.randint(-width//2+50,width//2-50)
        y = random.randint(-height//2+50,height//2-50)
        food.goto(x, y)

        # taille prédéfini
        food.turtlesize(size_to_scale(5)) # la taille de la nourriture est de 10 pixels
        foods.append(food) # Ajout de la nourriture créée à la liste

    # Boucle principale du jeu
    while True:
        window.update() # Rafraîchir l'affichage
        for tortue in tortues: # Itérer sur une copie de la liste
            move(tortue, 6,6) # La tortue avance de 6 unités, la vitesse initiale est 6
            bounce(tortue, width, height) # Calcul de l'angle après rebond
            tortue.setheading(tortue.heading() + random.randint(-5, 5)) #Ajout d'une variation aléatoire pour donner un effet de tortue qui nage
            eat(tortue, tortues) # Appel de la fonction eat pour que les tortues se mangent entre-elles
            eat_food(tortues, foods) # Appel de la fonction eat_food pour que les tortues se nourissent
            chasse_fuite(tortue, tortues) # Appel de la fonction chasse_fuite pour adapter le comportement
        time.sleep(0.05,) # Pause pour contrôler la vitesse de la boucle

        if len(tortues) == 1: # Vérification qu'il ne reste qu'une tortue
            couleur_gagnant = tortues[0].fillcolor() # Associer la couleur de fond de la dernière tortue de la liste à la variable
            contour_gagnant = tortues[0].pencolor() # Associer la couleur de contour de la dernière tortue de la liste à la variable
            message_fin(couleur_gagnant, contour_gagnant) # Appel de la fonction pour faire apparaitre le message de fin 
            tortues[0].hideturtle() # Afficher le message de fin

# Exécution du programme principal
if __name__ == "__main__":
    WIDTH, HEIGHT = 1200, 675 # Dimensions de la fenêtre
    n = 60 # nombre de tortues au début du jeu
    w = 75 # nombre de nourriture au début du jeu
    main(WIDTH, HEIGHT, n, w) # Lancer le jeu avec les paramètres définis