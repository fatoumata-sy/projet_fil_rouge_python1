matricules=[]
etudiants=[]

filieres = ("GELO", "SRT", "DevWeb")

print("Filières :", filieres)
print("Nombre de filières :", len(filieres))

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

elif filiere not in filieres:
    print("Erreur : cette filière n'existe pas.")
    
else:
    matricules.append(matricule) 

    etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }

    print("Etudiant enregistré avec succès !")       


    print("\n_____ RESUME DE L'ETUDIANT _____")
    print("Matricule :", matricule)
    print("Nom :", nom) 
    print("Prénom :", prenom)
    print("Age :", age)
    print("Filière :", filiere)

choix = 0
while choix != 7:
    print("=" * 40)
    print("        GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = int(input("Votre choix : "))

    if choix==1:
        matricule=input("Entrez le matricule : ")
        nom=input("Entrez le nom : ")
        prenom=input("Entrez le prénom : ")
        age=int(input("Entrez l'âge : "))
        filiere=input("Entrez la filière : ")

        if age < 16:
            print("\nErreur : l'âge doit être supérieur ou égal à 16 ans.")
        elif matricule in matricules:
            print("\nErreur : ce matricule existe déjà.")
        elif filiere not in filieres:
            print("\nErreur : cette filière n'existe pas.")
        else:
            matricules.append(matricule)
            etudiant = {
                "matricule": matricule,
                "nom": nom,
                "prenom": prenom,
                "age": age,
                "filiere": filiere
            }
            etudiants.append(etudiant)

            print("Etudiant enregistré avec succès !")
            print("Matricule : ", matricule)
            print("Nom : ", nom)
            print("Prénom :", prenom)
            print("Age : ", age)
            print("Filière : ", filiere)
    
