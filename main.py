from etudiant import (
    ajouter_etudiant,
    afficher_etudiants,
    afficher_statistiques,
    charger_etudiants,
    modifier_etudiant,
    sauvegarder_etudiants,
    supprimer_etudiant,
    trouver_etudiant,
)


def saisir_entier(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Valeur invalide. Veuillez entrer un nombre entier.")


def saisir_float(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Valeur invalide. Veuillez entrer un nombre.")


def main():
    etudiants = charger_etudiants()

    while True:
        print("\n===== GESTION DES ÉTUDIANTS =====")
        print("1. Ajouter un étudiant")
        print("2. Afficher les étudiants")
        print("3. Modifier un étudiant")
        print("4. Supprimer un étudiant")
        print("5. Voir les statistiques")
        print("6. Rechercher un étudiant par matricule")
        print("7. Quitter")

        choix = input("Choisissez une option : ")

        if choix == "1":
            matricule = input("Matricule : ").strip()
            nom = input("Nom : ").strip()
            prenom = input("Prénom : ").strip()
            age = saisir_entier("Âge : ")
            classe = input("Classe : ").strip()
            moyenne = saisir_float("Moyenne : ")

            if ajouter_etudiant(etudiants, matricule, nom, prenom, age, classe, moyenne):
                sauvegarder_etudiants(etudiants)
                print("Étudiant ajouté avec succès.")
            else:
                print("Ce matricule existe déjà.")

        elif choix == "2":
            afficher_etudiants(etudiants)

        elif choix == "3":
            matricule = input("Entrez le matricule de l'étudiant à modifier : ").strip()
            nom = input("Nouveau nom : ").strip()
            prenom = input("Nouveau prénom : ").strip()
            age = saisir_entier("Nouvel âge : ")
            classe = input("Nouvelle classe : ").strip()
            moyenne = saisir_float("Nouvelle moyenne : ")

            if modifier_etudiant(etudiants, matricule, nom, prenom, age, classe, moyenne):
                sauvegarder_etudiants(etudiants)
                print("Étudiant modifié avec succès.")
            else:
                print("Aucun étudiant trouvé avec ce matricule.")

        elif choix == "4":
            matricule = input("Entrez le matricule de l'étudiant à supprimer : ").strip()
            if supprimer_etudiant(etudiants, matricule):
                sauvegarder_etudiants(etudiants)
                print("Étudiant supprimé avec succès.")
            else:
                print("Aucun étudiant trouvé avec ce matricule.")

        elif choix == "5":
            afficher_statistiques(etudiants)

        elif choix == "6":
            matricule = input("Entrez le matricule de l'étudiant à rechercher : ").strip()
            etudiant = trouver_etudiant(etudiants, matricule)
            if etudiant:
                print(f"Étudiant trouvé : {etudiant['Prénom']} {etudiant['Nom']}")
            else:
                print("Aucun étudiant trouvé avec ce matricule.")

        elif choix == "7":
            sauvegarder_etudiants(etudiants)
            print("À bientôt !")
            break

        else:
            print("Option invalide. Veuillez choisir entre 1 et 7.")


if __name__ == "__main__":
    main()
