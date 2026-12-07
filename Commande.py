class Produit:
    def __init__(self, nom, prix):
        self.nom = nom
        self.prix = prix
        
class Commande:
    def __init__(self, produit, quantite):
        self.produit = produit 
        self.quantite = quantite
        
    def calculer_total(self):
        return self.produit.prix * self.quantite  
    
    def afficher_commande(self):
        print("Produit:", self.produit.nom)  
        print("Quantite:", self.quantite)
        print("Total:", self.calculer_total(), "AR")    
        
produit1 = Produit("Ciment", 34500)
produit2 = Produit("fer 6", 14000)

commande1 = Commande(produit1, 1)
commande2 = Commande(produit2, 6)


commande1.afficher_commande()
commande2.afficher_commande()