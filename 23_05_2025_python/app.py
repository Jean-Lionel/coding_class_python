from codindTeam import Team

if __name__ == "__main__":
    team = Team("KINANIRA COURSES")
    team.add_member("Brunella")
    team.add_member("Donnel")
    members = team.get_members()
    
    
    print(members)