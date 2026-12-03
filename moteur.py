class Moteur:
    def __init__(self, marque, puissance):
        self.marque = marque
        self.puissance = puissance

    def demarrer(self):
        print(f"Le moteur {self.marque} de {self.puissance} cv demarrer.")


class Voiture:
    def __init__(self, marque_voiture, moteur):
        self.marque_voiture = marque_voiture
        self.moteur = moteur 

def demarrer():
    print("La voiture démarre...")
    
        
moteur1 = Moteur("GTR BRICA", 150)

voiture1 = Voiture("Toyota royal", moteur1)
print("Marque voiture :", voiture1.marque_voiture)
print("Marque moteur :", voiture1.moteur.marque)
print("Puissance :", voiture1.moteur.puissance, "CV")

moteur1.demarrer()
