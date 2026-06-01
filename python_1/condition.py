# Mineur , Majeur , Adolescent 

age = input("Entre votre age : ") # Str 
age_etier = int(age)
if age_etier < 18 : 
    print("Mineur")
elif age_etier >= 18 and age_etier < 60 :
    print("Majeur")
else:
    print("Senior")