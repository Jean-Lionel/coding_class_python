
from models.students import Student
def menu(): 
    print(""" 
        1. Enregistrer un etudiant 
        2. Afficher les etudiants 
        3. Modifier un etudiant 
        4. Supprimer un etudiant 
        5. Quitter 
    """)
    choix = input("Votre choix : ")
    return choix


if __name__ == "__main__":
    while True: 
        choix = menu() 

        print("CHOIX EST ", choix)

        if choix == "1" :
            nom = input("Entrez le nom : ")
            age = int(input("Entrez l'age : "))
            adresse = input("Entrez l'adresse : ")
            student = Student(nom,age,adresse)
            student.enregistrer()

        elif choix == "2" : 
            student = Student()
            student.get_all_students()
    