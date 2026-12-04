class Formation:
    def __init__(self, intitule, duree):
        self.intitule = intitule
        self.duree = duree
    def afficher_info(self):
        print(f"Formation: {self.intitule}")
        print(f"Durée: {self.duree} mois")
class Etudiant:
    def __init__(self, nom, age, intitule, duree):
        self.nom = nom
        self.age = age
        self.formation = Formation(intitule, duree)
            
    def afficher_info(self):
        print(f"NOM:{self.nom}")
        print(f"Age: {self.age}")
        self.formation.afficher_info()

etudiant1 = Etudiant("Maya", 24, "Programation python", 4)

etudiant2 = Etudiant("Sitraka", 20, "Programaton python", 4)

etudiant1.afficher_info()
etudiant2.afficher_info()
