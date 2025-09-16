import math as m  # on importe toute la bibliotheque math et on la nome m pour pouvoir utiliser toutes les fonctions présente en utilisant m. + nom de la fonction

def tri_insertion(L):  # fonction classique pour trier dans l'ordre croissant une liste
    n=len(L)
    for i in range(1,n):
        cle=L[i]
        j=i-1
        while j>=0 and L[j] > cle:
            L[j+1] = L[j]
            j = j-1
        L[j+1] = cle
    return L

def distance_robuste(a,b,c):      # on vient trier la liste composé de 3 elements et on definit la mediane comme étant le deuxieme élément de la liste
    distance=[a,b,c]
    tri_insertion(distance)
    mediane=distance[1]
    s=0
    distance_filtre=[]
    for i in range(len(distance)):     # on fait une boucle for pour verifier si les éléments de la liste sont trop eloignés de la mediane pour les prendre en compte
        if (distance[i]>=(mediane/2) and distance[i]<=(mediane*1.5)):
            distance_filtre.append(distance[i]) # on ajoute dans une nouvelle liste les mesures correctes
    n=len(distance_filtre)
    if n==1:
        return -1
    for j in range(n): # boucle pour calculer la somme des mesures restant dans la liste
        s+=distance_filtre[j]
    return s/n # on retourne la moyenne des mesures
    
def distance_simple(x1,y1,x2,y2): # fonction pour calculer la distance euclidenne qui sera utilisée à plusieurs reprise dans ce TP
    x=x2-x1
    y=y2-y1
    return m.sqrt(x**2 + y**2)


def cout_deplacement(a,b,c,d,e):
    chemin=distance_simple(a,b,c,d) # on calcule la distance
    terrain=0
    if e == "R":
        terrain=1
    elif e == "H":
        terrain=1.5
    elif e == "S":
        terrain=2
    elif e == "O":
        terrain=3
    else :
        return "error"
    return chemin*terrain # on multiplie la distance par le type de terrain
    
def temps_trajet(a,b,c,d,e):
    if e == "R":
        vitesse=2
    elif e == "H":
        vitesse=1.5
    elif e == "S":
        vitesse=1
    elif e == "O":
        vitesse=0.5
    else :
        return "error"
    trajet=distance_simple(a,b,c,d)
    return trajet/vitesse  # on divise la distance par la vitesse correspondant aux types de terrain pour pouvoir obtenir le temps du trajet
    
    
# Cas normal : les 3 capteurs sont cohérents
#assert abs(distance_robuste(2.0, 2.1, 1.9) - 2.0) < 0.1
# Cas avec un capteur défaillant
assert abs(distance_robuste(2.0, 2.1, 15.0) - 2.05) < 0.1
# Cas limite : deux capteurs défaillants
assert abs(distance_robuste(1.0, 15.0, 20.0) - 17.5) < 0.1
# Cas extreme : tous les capteurs donnent des valeurs incohérentes
assert distance_robuste(1.0, 15.0, 30.0) == -1 # Signale une erreur

assert cout_deplacement(0, 0, 5, 0, "R") == 5.0 # Route horizontale
assert cout_deplacement(0, 0, 3, 4, "H") == 7.5 # Herbe, distance=5, cout=5*1.5
assert cout_deplacement(0, 0, 0, 2, "S") == 4.0 # Sable vertical
assert cout_deplacement(1, 1, 1, 1, "O") == 0.0 # Pas de mouvement

assert temps_trajet(0, 0, 6, 8, "R") == 5.0 # 10m à 2m/s = 5s
assert temps_trajet(0, 0, 3, 4, "S") == 5.0 # 5m à 1m/s = 5s
assert temps_trajet(0, 0, 0, 1, "O") == 2.0 # 1m à 0.5m/s = 2s
