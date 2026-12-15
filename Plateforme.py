class Module:
    def __init__(self, titre, duree):
        self.titre = titre
        self.duree = duree
        
class Formation:
    def __init__(self, intitule):
        self.intitule = intitule
        self.modules = []
    
    def ajouter_module(self, module):
        self.modules.append(module)
    
    def duree_total(self):
        return sum(module.duree for module in self.modules)

class Apprenti:
    def __init__(self, nom):
        self.nom = nom
        self.formation = []
        
    def s_inscrire(self, formation):
        if formation not in self.formations:
            self.formations.append(formation)
            print(f"{self.nom} s'est inscrit( à {formation.intitule}.")
        else:
        
            print(f"{self.nom} s'inscrit a {formation.intitule}.")
            
    def afficher_parcours(self):
        print(f"\n Parcours de {self.nom}:")
        if not self.formation:
            print("Aucun formation suivie.")
            return
        for formation in self.formation:
            print(f"- {formation.intitule} ({formation.duree_totale()}h)")
        for module in formation.modules:
            print(f" -{module.titre} {module.duree}h")
        