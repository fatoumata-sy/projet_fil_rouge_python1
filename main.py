matricules=[]

print("_____ GESTION DES ETUDIANTS _____")
matricule=input("Entrez le matricule : ")
nom=input("Entrez le nom : ")
prenom=input("Entrez le prénom : ")
age=int(input("Entrez l'âge : "))
filiere=input("Entrez la filière : ")

if age<16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")

elif matricule in matricules:
    print("Erreur : ce matricule existe déjà.")

else:
    matricules.append(matricule) 

    print("Etudiant enregistré avec succès !")       


    print("\n_____ RESUME DE L'ETUDIANT _____")
    print("Matricule :", matricule)
    print("Nom :", nom)
    print("Prénom :", prenom)
    print("Age :", age)
    print("Filière :", filiere)