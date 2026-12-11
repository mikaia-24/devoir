class Module:
    def __init__(self, titre, nombre_heures):
        self.titre = titre        
        self.nombre_heures = nombre_heures
class Apprenti:
    def __init__(self, nom, identifiant):
        self.nom = nom        
        self.identifiant = identifiant        
        self.modules = []    
    def inscrire(self, module):        
        self.modules.append(module) 
    
    def afficher_modules(self):   
        print(f"Apprenti : {self.nom} ID : {self.identifiant}")
        for module in self.modules:
            print(f"- {module.titre} ({module.nombre_heures}h)")
            
module1 = Module("Python", 6)
module2 = Module("Base de donnée", 4)
module3 = Module("Html/css", 5)

a1 = Apprenti("Domoina", 10)
a2 = Apprenti("Maya", 12)

a1.inscrire(module1)
a1.inscrire(module2)
a2.inscrire(module2)
a2.inscrire(module3)

a1.afficher_modules()
print("======================")
a2.afficher_modules()
