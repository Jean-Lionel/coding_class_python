
x = 3 


def carre(x): 
    return x * x   

def multiplication(a,b):
    return a * b

def nombresEntre(x,y):
    if x>y:
        tmp = x
        x=y
        y=tmp
        
    i=x
    while i <= y:
        print(i)
        i += 1

nombresEntre(20,3)

