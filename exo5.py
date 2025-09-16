# Exercice 5 TP1

from exo3 import Position #on reutilise les classes des anciens exercices
from exo3 import Robot
from exo4 import Cible

class Parcours:
    def __init__(self,cibles=[]): # on creé une classe parcours qui est composé d'une liste de cibles et dans un index initialisé à 0
        self.cibles=cibles
        self.index_cible =0

    def ajouter_cible(self,cible):
        self.cibles.append(cible) # on rajoute des cibles dans la liste
    
    def nombre_cibles(self):
        return len(self.cibles) # on determine la taille de la liste pour avoir le nombre total de cible

    def cible_suivante(self):
        if self.index_cible < len(self.cibles):
            return self.cibles[self.index_cible] #on retourne la cible de l'index concerné
    
    def afficher(self):
        for cible in self.cibles:
            print(cible)
            
    def executer_parcours(self,robot):
       while self.index_cible < len(self.cibles):
        cible_actuelle=self.cible_suivante()
        robot.aller_vers(cible_actuelle.position)
        self.index_cible +=1 # on vient augmenter l'index

parcours = Parcours()
parcours.ajouter_cible(Cible(Position(2, 0), "Point A"))
parcours.ajouter_cible(Cible(Position(2, 3), "Point B"))
parcours.ajouter_cible(Cible(Position(5, 3), "Point C"))
assert parcours.nombre_cibles() == 3
parcours.afficher()

robot = Robot(Position(0,0))
parcours.executer_parcours(robot)
# Vérifier que le robot a atteint la dernière cible
derniere_cible = Cible(Position(5, 3), "Point C")
assert derniere_cible.est_atteinte_par(robot) == True
