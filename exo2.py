
# EXO2 POSITION ROBOT

import math as m
from exo1 import distance_simple   # la fonction distance_simple est créée dans l'exo1 on l'importe ici.


# définition de la classe
class Position:
    def __init__(self, x=0, y=0):   # Position initialisé a (0,0))
        self.x = x
        self.y = y

    def __add__(self, autre):
        return Position(self.x + autre.x, self.y + autre.y) #surcharge de +  pour pouvoir additionné deux objets de types Position

    def afficher(self):
        print(f"Position : ({self.x}, {self.y})")
           
    def distance_vers(self, autre):
    	return distance_simple(self.x, self.y, autre.x, autre.y)  # calculer la distance avec une autre position de type Position aussi 	



pos1 = Position()
pos1.afficher()

pos2 = Position(3,4)
pos2.afficher()

pos3 = Position(1,6)
pos3.afficher()

pos4 = pos3 + pos2
pos4.afficher()


assert pos1.distance_vers(pos2) == 5.0

