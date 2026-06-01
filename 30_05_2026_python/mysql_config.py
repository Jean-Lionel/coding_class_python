# Configuration de Mysql
from mysql.connector import connect

class RemoteEngine: 

    def __init__(self,host = '127.0.0.1', port=3306, username = 'jean', password = 'lion', database="coding_class"):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.database = database

    def connect(self):
        try:
            connexion = connect(host=self.host, username=self.username, password=self.password, port=self.port, database=self.database)
            print("Connecter")
            return connexion
            
        except Exception as e:
            print(f'erreur de connexion{e}')

    def inserer(self,req,data):
        self.connexion = self.connect()
        curseur = self.connexion.cursor()
        curseur.executemany(req,data)
        self.connexion.commit()
        print("Enregistrement reussi")

    def select(self,req):
        self.connexion = self.connect()
        curseur = self.connexion.cursor()
        curseur.execute(req)
        return curseur.fetchall()

    def delete(self,req,data):
        self.connexion = self.connect()
        curseur = self.connexion.cursor()
        curseur.execute(req,data)
        self.connexion.commit()
        print("Suppression reussie")

    def update(self,req,data):
        self.connexion = self.connect()
        curseur = self.connexion.cursor()
        curseur.execute(req,data)
        self.connexion.commit()
        print("Mise a jour reussie")
    

