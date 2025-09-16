# Exercice 3 TP1

import math as m

class Position: # on reprend en partie la classe de l'exercice 2
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
        
    def __repr__(self):    # Dans l'exercice 2 on avait utiliser une méthode pour afficher la position mais en utilisant la fonction special __repr__ cela permet d'afficher la chaine de caractere de la position du robot
        return f"Position(x={self.x},y={self.y})"

class Robot:
    def __init__(self,position=None):
        if position is None:
            position=Position(0,0)  # on crée une position par defaut lorsqu'aucun argumant n'est fourni
        self.position=Position(position.x,position.y)
    
    def afficher(self):
        print (f"Robot à position {self.position}")
        
    def avancer_droite(self,n): #on ajoute (ou enleve quand n est negatif ) la valeur n à la premiere coordonée
        self.position.x +=n
        
    def avancer_haut(self,n): #on ajoute (ou enleve quand n est negatif ) la valeur n à la premiere coordonée
        self.position.y +=n
    
    def distance_vers_robot(self,autre_robot): # on determine la distance euclidienne entre deux positions
        dx=autre_robot.position.x-self.position.x
        dy=autre_robot.position.y -self.position.y
        return m.sqrt(dx**2 + dy**2)
        
    def aller_vers(self,position_cible): # on determine la distance horizontal et la distance vertical entre la position du robot et la position ccible puis on utilise les deux fonctions precedente pour se deplacer
        dx=position_cible.x -self.position.x
        self.avancer_droite(dx)
        dy=position_cible.y -self.position.y
        self.avancer_haut(dy)
        

robot = Robot()
robot.afficher() # Robot à position Position(x=0, y=0)
robot.avancer_droite(3)
robot.avancer_haut(4)
robot.afficher() # Robot à position Position(x=3, y=4)

robot1 = Robot(Position(0, 0))
robot2 = Robot(Position(3, 4))
assert robot1.distance_vers_robot(robot2) == 5.0
robot1.aller_vers(Position(2, 3))
assert robot1.position.x == 2
assert robot1.position.y == 3
