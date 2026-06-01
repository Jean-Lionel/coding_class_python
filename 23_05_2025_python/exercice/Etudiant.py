
class Etudiant : 
    def __init__(self, matricule, nom, prenom) :
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
    def __str__(self) :
        return f"Matricule : {self.matricule} \nNom : {self.nom} \nPrenom : {self.prenom}"
    
    def afficher(self) :
        print(f"Bonjour {self.prenom} {self.nom}, votre matricule est {self.matricule}")
        print("_"*50)
    def modifier(self, nom, prenom) :
        self.nom = nom
        self.prenom = prenom