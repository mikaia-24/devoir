class Formation:
    def __init__(self, intitule, duree):
        self.initule = intitule
        self.duree = duree
        
class Etudiant:
    def __init__(self, nom, age, formation):
        self.nom = nom
        self.age = age
        self.formation = formation
    def afficher_info(self):
        print(f"NOM:{self.nom}")
        print(f"Age: {self.age}")
        print(f"Formation: {self.formation}")
        
formation_python = Formation("PROG_python", 3)

etudiant1 = Etudiant("Maya", 24, "Programation_python.")
etudiant2 = Etudiant("Sitraka", 20, "Programaton_python.")

etudiant1.afficher_info()
etudiant2.afficher_info()
