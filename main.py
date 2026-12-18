matricules = []
etudiants = []

filieres = ("GELO", "SRT", "DevWeb")
print("Filières :", filieres)
print("Nombre de filières :", len(filieres))

moyenne3 = lambda a, b, c: (a + b + c) / 3

print("Test de la lambda : moyenne de 17, 13 et 15 =", round(moyenne3(15, 12, 16), 2))

def afficher_menu():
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


def ajouter_etudiant(matricules, etudiants, filieres):
    matricule = input("Entrez le matricule : ")
    nom = input("Entrez le nom : ")
    prenom = input("Entrez le prénom : ")
    age = int(input("Entrez l'âge : "))
    filiere = input("Entrez la filière : ")

    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif matricule in matricules:
        print("Erreur : ce matricule existe déjà.")
    elif filiere not in filieres:
        print("Erreur : cette filière n'existe pas.")
    else:
        matricules.append(matricule)
        etudiant = {"matricule": matricule, "nom": nom, "prenom": prenom,
                    "age": age, "filiere": filiere}
        etudiants.append(etudiant)
        print("Etudiant enregistré avec succès !")
        print("\n_____ RESUME DE L'ETUDIANT _____")
        print("Matricule :", matricule)
        print("Nom :", nom)
        print("Prénom :", prenom)
        print("Age :", age)
        print("Filière :", filiere)


def afficher_etudiants(matricules, etudiants):
    print("_____ LISTE DES ETUDIANTS _____")
    for etudiant in etudiants:
        print(etudiant)
    print("Nombre total d'étudiants :", len(etudiants))

    matricules.sort()
    print("_____ LISTE TRIEE PAR MATRICULE _____")
    for matricule in matricules:
        for etudiant in etudiants:
            if etudiant["matricule"] == matricule:
                print(etudiant)


def rechercher_etudiant(matricules, etudiants):
    recherche = input("Matricule recherché : ")
    if recherche in matricules:
        print("Cet étudiant appartient à la liste.")
        for etudiant in etudiants:
            if etudiant["matricule"] == recherche:
                print(etudiant)
    else:
        print("Cet étudiant n'appartient pas à la liste.")

    indice = int(input("Indice de l'étudiant (à partir de 0) : "))
    if indice >= 0 and indice < len(etudiants):
        print(etudiants[indice])
    else:
        print("Indice invalide.")


def calculer_moyenne(notes):
    moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
    return round(moyenne, 2)


def saisir_notes(matricules, etudiants):
    matricule_notes = input("Saisissez le matricule de l'étudiant : ")
    if matricule_notes in matricules:

        note_python = int(input("Saisir la note de Python : "))
        note_maths = int(input("Saisir la note de Mathématiques : "))
        note_anglais = int(input("Saisir la note d'Anglais : "))

        if note_python < 0 or note_python > 20:
            print("Erreur : la note de Python doit être comprise entre 0 et 20.")
        elif note_maths < 0 or note_maths > 20:
            print("Erreur : la note de Mathématiques doit être comprise entre 0 et 20.")
        elif note_anglais < 0 or note_anglais > 20:
            print("Erreur : la note d'Anglais doit être comprise entre 0 et 20.")
        else:
            notes = {
                "Python": note_python,
                "Mathématiques": note_maths,
                "Anglais": note_anglais
            }
            for etudiant in etudiants:
                if etudiant["matricule"] == matricule_notes:
                    etudiant["notes"] = notes

            print("Moyenne :", calculer_moyenne(notes))
    else:
        print("Erreur : ce matricule n'existe pas.")


def generer_bulletin(matricules, etudiants):
    matricule_bulletin = input("Saisissez le matricule de l'étudiant : ")
    if matricule_bulletin in matricules:
        for etudiant in etudiants:
            if etudiant["matricule"] == matricule_bulletin:
                if "notes" not in etudiant:
                    print("Erreur : les notes de cet étudiant ne sont pas encore enregistrées.")
                else:
                    notes = etudiant["notes"]
                    moyenne = calculer_moyenne(notes)

                    print("=" * 34)
                    print("        BULLETIN DE NOTES")
                    print("=" * 34)
                    print("Matricule :", etudiant["matricule"])
                    print("Nom :", etudiant["nom"])
                    print("Prénom :", etudiant["prenom"])
                    print("\nMatières \t Notes")
                    print("-" * 34)
                    print("Python \t\t", notes["Python"])
                    print("Mathématiques \t", notes["Mathématiques"])
                    print("Anglais \t", notes["Anglais"])
                    print("-" * 34)
                    print("Moyenne générale", moyenne)
                    if moyenne >= 10:
                        print("\nDécision : ADMIS")
                    else:
                        print("\nDécision : AJOURNE")
                    print("=" * 34)
    else:
        print("Erreur : ce matricule n'existe pas.")


def statistiques_classe(etudiants):
    moyennes = []
    admis = 0
    ajournes = 0
    for etudiant in etudiants:
        if "notes" in etudiant:
            moyenne = calculer_moyenne(etudiant["notes"])
            moyennes.append(moyenne)
            if moyenne >= 10:
                admis += 1
            else:
                ajournes += 1

    print("=" * 34)
    print("    STATISTIQUES DE LA CLASSE")
    print("=" * 34)
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", len(moyennes))
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)

    if len(moyennes) > 0:
        total = 0
        for m in moyennes:
            total += m
        print("\nMoyenne de la classe :", round(total / len(moyennes), 2))
        print("Meilleure moyenne :", max(moyennes))
        print("Plus faible moyenne :", min(moyennes))
        print("\nÉtudiants ayant une moyenne >= 15 :")
        for etudiant in etudiants:
            if "notes" in etudiant:
                moyenne = calculer_moyenne(etudiant["notes"])
                if moyenne >= 15:
                    print("-", etudiant["prenom"], etudiant["nom"], ":", moyenne)
    print("=" * 34)


choix = 0
while choix != 7:
    afficher_menu()
    choix = int(input("Votre choix : "))

    if choix == 1:
        ajouter_etudiant(matricules, etudiants, filieres)
    elif choix == 2:
        afficher_etudiants(matricules, etudiants)
    elif choix == 3:
        rechercher_etudiant(matricules, etudiants)
    elif choix == 4:
        saisir_notes(matricules, etudiants)
    elif choix == 5:
        generer_bulletin(matricules, etudiants)
    elif choix == 6:
        statistiques_classe(etudiants)