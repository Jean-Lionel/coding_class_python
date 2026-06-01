import mysql_config

class Student:

    def __init__(self,nom:str="",age:int =0,adresse:str=""):
        self.nom = nom
        self.age = age
        self.adresse = adresse

    def __str__(self):
        return f"Nom : {self.nom} | Age : {self.age} | Adresse : {self.adresse}"

    def enregistrer(self):
        mysql = mysql_config.RemoteEngine()
        req = "INSERT INTO `students`(`nom`, `age`, `adresse`) VALUES (%s,%s,%s)"
        data = [(self.nom,self.age,self.adresse)]
        mysql.inserer(req,data)
    
    def get_all_students(self):
        mysql = mysql_config.RemoteEngine()
        req = "SELECT * FROM students"

        students = []
        for student in mysql.select(req):
            students.append(Student(student[1],student[2],student[3]))

        for student in students:
            print(student.__str__())


    def delete_student(self,id):
        mysql = mysql_config.RemoteEngine()
        req = "DELETE FROM students WHERE id = %s"
        data = [(id,)]
        mysql.delete(req,data)
    
    def update_student(self,id,nom,age,adresse):
        mysql = mysql_config.RemoteEngine()
        req = "UPDATE students SET nom = %s, age = %s, adresse = %s WHERE id = %s"
        data = [(nom,age,adresse,id)]
        mysql.update(req,data)
    
        
        
        