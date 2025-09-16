# exo6.py
from exo3 import Robot, Position
from exo4 import Cible
from exo5 import Parcours

class Terrain:
    def __init__(self):
        self.robots = []          # liste des robots présents sur le terrain
        self.parcours = None      # parcours à suivre (initialement aucun)
    
    def ajouter_robot(self, robot: Robot):
        self.robots.append(robot)  # on ajoute un robot à la liste
    
    def definir_parcours(self, parcours: Parcours):
        self.parcours = parcours   # on associe un parcours au terrain
    
    def lancer_mission(self):
        if self.parcours is None:
            print("Aucun parcours défini !")
            return
        for robot in self.robots:
            # chaque robot recommence le parcours depuis la 1ère cible
            self.parcours.index_cible = 0   
            self.parcours.executer_parcours(robot)
    
    def afficher_etat(self):
        for i, robot in enumerate(self.robots, start=1):
            print(f"Robot {i} à la position {robot.position}")


# Fonction pour la démonstration complète


def demonstration_complete():
    # Création d’un terrain
    terrain = Terrain()

    # Création de 2 robots à des positions différentes
    robot1 = Robot(Position(0, 0))
    robot2 = Robot(Position(1, 1))

    # Ajout des robots au terrain
    terrain.ajouter_robot(robot1)
    terrain.ajouter_robot(robot2)

    # Création d'un parcours avec 3 cibles
    parcours = Parcours()
    parcours.ajouter_cible(Cible(Position(3, 3), "Objectif 1"))
    parcours.ajouter_cible(Cible(Position(5, 2), "Objectif 2"))
    parcours.ajouter_cible(Cible(Position(2, 4), "Sortie"))

    # Association du parcours au terrain
    terrain.definir_parcours(parcours)

    # Lancer la mission
    terrain.lancer_mission()

    # Affichage de l’état final
    terrain.afficher_etat()


# Lancement auto uniquement si exo6.py est exécuté directement

if __name__ == "__main__":
    demonstration_complete()

