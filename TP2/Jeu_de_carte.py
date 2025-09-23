from abc import ABC, abstractmethod  # Imortation ABC pour faire des classes abstraites
import random  # Bibliothéque pour faire des choix aléatoire


class Joueur:
    def __init__(self,nom,score=0):  # on initialise le score à 0
        self.nom=nom
        self.score=score
        
    def jouerCarte(self,carte):  # on va chercher la méthode appliquer correspondant à la classe de la carte tirée
        print(f'{self.nom} tire une {carte}')
        carte.appliquer(self)
        print(f'Score actuel de {self.nom} : {self.score}')
    
    
    
class Carte(ABC): # Class abstraite Carte
 
    @abstractmethod
    def appliquer(self,joueur):  # méthode abstraite herité par les enfants de la classe Carte
        pass
    
class CarteNormal(Carte):
    def appliquer(self,joueur):   # méthode herité de la classe Carte
        p=random.randrange(1,11) # random.randrange(1,11) permet de chosir aléatoirement entre 1 à 10
        joueur.score += p  # on augmente le score du joueur par le nombre aléatoire défini précédemment
        print(f'Effet : Ajoute ',p) # on explique l'effet de la carte
        
    def __repr__(self):   # fonction spécial pour qu'on affiche une chaine de caractéres lorqu'on fait print(CarteNormal) au lieu d'avoir le code hexadecimal de l'objet
        return f"Carte Normal"

class CarteBonus(Carte):
    def appliquer(self,joueur):
        joueur.score *= 2 #on double le score en multipliant par 2
        print(f'Effet : Double le score ')
        
    def __repr__(self):
        return f"Carte Bonus"

class CarteMalus(Carte):
    def appliquer(self,joueur):
        joueur.score -= 5 # On enleve 5 points au score
        print(f'Effet : Perd 5 points')
        
    def __repr__(self):
        return f"Carte Malus"
    
class CarteChance(Carte):
    def appliquer(self,joueur):
        r=random.randrange(-5,16)
        joueur.score += r
        print(f'Effet : Ajoute ',r)
        
        
    def __repr__(self):
        return f"Carte Chance"
        
        
class Tricheur(Joueur): #  classe qui herite de la classe joueur
    def jouerCarte(self,carte): # on reprend la définition de jouer carte en rajoutant un effet
            print(f'{self.nom} tire une {carte}')
            if isinstance(carte,CarteMalus): # si la carte a pour Class CarteMalus alors on affiche le score actuel sans modification
                print(f'Annuel Effet')
                print(f'Score actuel de {self.nom} : {self.score}')
            else :
                carte.appliquer(self) # on fait comme pour la class Joueur
                print(f'Score actuel de {self.nom} : {self.score}')
        
        
def creer_deck(): # fonction pour créer un deck sous forme de liste en rajoutant petit à petit un type de carte
    d=[]
    for i in range (30):
        d.append(CarteNormal())
    for j in range (6):
        d.append(CarteBonus())
    for k in range (5):
        d.append(CarteMalus())
    for l in range (15):
        d.append(CarteChance())
    return d


def partie(n,joueur):  # fonction pour lancer une partie
    deck=creer_deck()   # créer un deck
    nb_tour=n # nombre de tour qu'on détermine, il doit être inférieur à 56
    for i in range(nb_tour):
        print(f"Tour :",i+1) # affichage du tour actuel allant de 1 à n
        pivot= random.randrange(56-i)   # on choisit un nombre entre 0 et 56-i pour pouvoir jouer la carte de la liste possedant comme indice ce nombre
        joueur.jouerCarte(deck[pivot])
        del(deck[pivot]) # on suprime la carte, donc la longeur de la liste diminue d'où le fait de faire randrange(56-i) pour pas avoir un indice en dehors de la liste
    print(f"Score finale {joueur.nom} : {joueur.score}")


Joueur1=Joueur("Harold") # création d'un joueur
Joueur2=Tricheur("Mathis") # création d'un tricheur

partie(5,Joueur1) # on lance une partie pour un joueur
partie(5,Joueur2) # on lance une partie pour un tricheur
