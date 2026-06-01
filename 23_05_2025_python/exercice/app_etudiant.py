import exercice.Etudiant as Etudiant 
with open("etudiant.txt", "r") as file:
    liste_etudiants = []
    db_contents = file.readlines()
    
    for line in db_contents:
        e = line.strip().split(".")
        e = Etudiant.Etudiant(e[0], e[1], " ".join(e[2:]).strip())
        e.afficher()
        liste_etudiants.append(e)

    