# boucles 
# function 
# listes 
listes_tasks = ["Kurya", " Kunywa " , "Faire les devoirs ", "Lisez un livre ", "Faire du sport ", "Ranger la chambre " ]




def displayListe(listes_tasks):
    print("||","VOICI LA LISTE DES TACHES QUE VOUS DEVEZ FAIRE AUJOURDHUI" , "||||")
    print("----------------------------------------------------------------")
    for indice, tache in enumerate(listes_tasks, start=1):
        print(f"| {indice}. {tache} |")

def addTask():
    print("Quelle est la tache que vous voulez ajouter ? : ")
    tache = input("")
    listes_tasks.append(tache)

def removeTask():
    print("Quelle est la tache que vous voulez supprimer ? : ")
    index = int(input(""))
    # index
    listes_tasks.pop(index-1)
    print(f"La tache {index} a été supprimée")

def menu():
    print("||","MENU","||||")
    print("----------------------------------------------------------------")
    print("1. Afficher la liste")
    print("2. Ajouter une tache")
    print("3. Supprimer une tache")
    print("4. Quitter")
    choix = input("Choisissez une option : ")
    if choix == "1":
        displayListe(listes_tasks)
    elif choix == "2":
        addTask()
    elif choix == "3":
        removeTask()
    elif choix == "4":
        print("Au revoir")
    else:
        print("Option invalide")

while True:
    menu()