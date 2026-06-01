entreClavier = input("Enter a number: ")
age = int(entreClavier)
print("ooooh Je connais ton age : ")
print("Puis-je vous le dire ?")
reponse = input("Entrez 'oui' ou 'non': ")

if reponse.lower() == 'oui':
    print("Votre age est: ", age , " ans.")
else:
    print("D'accord, je ne vous le dirai pas.")
