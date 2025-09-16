import math as m
from exo3 import Position
from exo3 import Robot                            # On import des classes déja presentes dans nosautres fichier.py
from exo1 import distance_simple
  
class Cible: 
    def __init__(self, position, nom):  # la cible a une position de type Position et un nom.
        self.nom = nom
        self.position = Position(position.x, position.y)
        
    def est_atteinte_par(self, robot: Robot):  
        return (self.position.x == robot.position.x) and (self.position.y == robot.position.y)
        
    def distance_depuis_robot(self,robot):    
    	return distance_simple(self.position.x,self.position.y, robot.position.x, robot.position.y) 

    def __repr__(self):
    	return f"Cible {self.nom} à la position {self.position}"
    
        
cible = Cible(Position(5,3), "sortie")
robot = Robot(Position(2,1))

assert cible.est_atteinte_par(robot) == False
assert cible.distance_depuis_robot(robot) == distance_simple(5,3,2,1)      # pour les assert, si le resultat est correct le programme ne sera ppas interrompu
