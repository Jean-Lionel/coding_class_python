import datetime

class Task : 
    
    def __init__(self,id,name,done,date):
        self.id = id
        self.name = name
        self.done = done
        self.date = date
    
    def __str__(self):
        return f"ID: {self.id}, Name: {self.name}, Done: {self.done}, Date: {self.date}"

class Employe: 

    def __init__(self,id,name,phone):
        self.id = id
        self.name = name
        self.phone = phone
        self.taches = []


    def addTask(self,tache: Task):
        self.taches.append(tache)

    def __str__(self):
        listTaches = ""
        for tache in self.taches:
            listTaches += tache.__str__() + "\n"
            
        return f"ID: {self.id}, Name: {self.name}, Phone: {self.phone}, Taches: \n[{listTaches}]\n"

tache1 = Task(id =1 , name ="Tache n1" , date =datetime.datetime.now(), done =True)
tache2 = Task(id =2 , name ="Tache n2" , date =datetime.datetime.now(), done =False)
employe1 = Employe(id =1 , name ="Employe n1" , phone ="79614036")
employe2 = Employe(id =2 , name ="Employe n2" , phone ="61444953")
employe1.addTask(tache1)
employe1.addTask(tache2)
employe2.addTask(tache2)


print(employe1)