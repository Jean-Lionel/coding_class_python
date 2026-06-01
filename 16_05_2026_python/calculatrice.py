

class Calculatrice:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def add(self):
        return self.x + self.y
    def sub(self):
        return self.x - self.y
    def mul(self):
        return self.x * self.y
    def div(self):
        return self.x / self.y

def lireClavier(mesg):
    nombre = int(input(mesg))
    return nombre


def Menu():
    print("======MENU======")
    print("1. Add")
    print("2. Sub")
    print("3. Mul")
    print("4. Div")
    print("5. Exit")

    choix = lireClavier(" Entre Votre Choix : ")
    x = lireClavier(" Entrer le premier nombre : ")
    y = lireClavier(" Entrer le deuxieme nombre : ")

    cal = Calculatrice(x,y)
    if choix == 1:
        print(" Addition ", cal.add())
    elif choix == 2:
        print(" Soustraction ", cal.sub())
    elif choix == 3:
        print(" Multiplication ", cal.mul())
    elif choix == 4:
        print(" Division ", cal.div())
    elif choix == 5:
        print("Au revoir")
        exit()
    else:
        print("Choix invalide")
    

if __name__ == "__main__":

    while True:
        Menu()
        
    
