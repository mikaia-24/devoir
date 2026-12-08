class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        
    def afficher_details(self):
        print(f"Titre: {self.titre} Auteur: {self.auteur} Année: {self.annee}")
        
class Bibliotheque:
    def __init__(self):
        self.livre = []
        
    def ajouter_livre(self, livre):
        self.livre.append(livre)
        
    def afficher_catalogue(self):
        print("====Catalogue de la bibliotheque====")
        
        for livre in self.livre:
            livre.afficher_details()

livre1 = Livre("Le petit congo", "Maria low", 1856)
livre2 = Livre("Perre john", "marcoss Annah", 1946)
livre3 = Livre("PRIME 2", "LIANAH BS", 1894)

bibliotheque = Bibliotheque()
bibliotheque.ajouter_livre(livre1)
bibliotheque.ajouter_livre(livre2)
bibliotheque.ajouter_livre(livre3)
bibliotheque.afficher_catalogue()