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

class Apprenant:
    def __init__(self, nom):
        self.nom = nom
        self.formations = [] 
        
    def s_inscrire(self, formation):
        if formation not in self.formations:
            self.formations.append(formation)
            print(f"{self.nom} s'est inscrit(e) à la formation :  {formation.intitule} .")
        else:
            print(f"{self.nom} est déjà inscrit(e) à  {formation.intitule}.")
            
    def afficher_parcours(self):
        print(f"\nParcours de {self.nom} :")
        
        if not self.formations:
            print("  Aucune formation suivie.")
            return
        
        for formation in self.formations:
            print(f"\n  Formation : {formation.intitule}")
            
            for module in formation.modules:
                print(f" - {module.titre} ({module.duree} h)")

python = Formation("Programmation Python")
web = Formation("Développement web")

python.ajouter_module(Module("Héritage",  3))
python.ajouter_module(Module("Conditions et boucles", 4))
python.ajouter_module(Module("Variable privées", 6))

web.ajouter_module(Module("HTML 5", 3))
web.ajouter_module(Module("CSS", 4))
web.ajouter_module(Module("JavaScript", 6))

Mafaly = Apprenant("Mafaly")
Lova = Apprenant("Lova")

Mafaly.s_inscrire(python)
Mafaly.s_inscrire(web)
Lova.s_inscrire(web)

Mafaly.afficher_parcours()
Lova.afficher_parcours()
