

class Person: 
    
    def __init__(self, name: str, surname: str, age: int):
        self.name = name
        self.surname = surname
        self.age = age

    def __str__(self):
        return f'{self.name} {self.surname}, {self.age} years old'
    
    def sedeplace(self) : 
        return f'{self.name} Se Deplace'
    
    def eat(self) :
        return f'{self.name} Mange'
    

brunella = Person('Brunella', 'Maldini', 48)
nicia = Person('Nicia', 'Carama', 20)

print(brunella)
print(nicia.eat())