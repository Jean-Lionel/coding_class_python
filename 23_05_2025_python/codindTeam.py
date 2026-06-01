

class Team:
    def __init__(self, name):
        self.name = name
        self.members = [
            "Jean Lionel",
            "Jean Paul",
            "Sagesse",
            "Jean Marie",
            "Parfait", 
            "Walter", 
            "Sosten",
        ]
        
    def add_member(self, member_name):
        self.members.append(member_name)

    def get_members(self):
        return self.members

    
