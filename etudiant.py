from pathlib import Path
import json

DATA_FILE = Path(__file__).parent / "data" / "etudiants.txt"


def charger_etudiants():
    """Charge la liste des étudiants depuis le fichier de données."""
    if not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0:
        return []

    with DATA_FILE.open("r", encoding="utf-8") as fichier:
        return json.load(fichier)


def sauvegarder_etudiants(etudiants):
    """Sauvegarde la liste des étudiants dans le fichier."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as fichier:
        json.dump(etudiants, fichier, indent=4, ensure_ascii=False)


def ajouter_etudiant(etudiants, matricule, nom, prenom, age, classe, moyenne):
    """Ajoute un nouvel étudiant dans la liste."""
    if any(etudiant["Matricule"] == matricule for etudiant in etudiants):
        return False

    etudiant = {
        "Matricule": matricule,
        "Nom": nom,
        "Prénom": prenom,
        "Âge": age,
        "Classe": classe,
        "Moyenne": moyenne,
    }
    etudiants.append(etudiant)
    return True


def afficher_etudiants(etudiants):
    """Affiche tous les étudiants enregistrés."""
    if not etudiants:
        print("Aucun étudiant enregistré.")
        return

    print("\nListe des étudiants :")
    for etudiant in etudiants:
        print(
            f"Matricule: {etudiant['Matricule']} | "
            f"Nom: {etudiant['Nom']} | "
            f"Prénom: {etudiant['Prénom']} | "
            f"Âge: {etudiant['Âge']} | "
            f"Classe: {etudiant['Classe']} | "
            f"Moyenne: {etudiant['Moyenne']}"
        )


def trouver_etudiant(etudiants, matricule):
    """Retourne l'étudiant correspondant au matricule."""
    for etudiant in etudiants:
        if etudiant["Matricule"] == matricule:
            return etudiant
    return None


def modifier_etudiant(etudiants, matricule, nom, prenom, age, classe, moyenne):
    """Modifie les informations d'un étudiant."""
    etudiant = trouver_etudiant(etudiants, matricule)
    if etudiant is None:
        return False

    etudiant["Nom"] = nom
    etudiant["Prénom"] = prenom
    etudiant["Âge"] = age
    etudiant["Classe"] = classe
    etudiant["Moyenne"] = moyenne
    return True


def supprimer_etudiant(etudiants, matricule):
    """Supprime un étudiant à partir de son matricule."""
    etudiant = trouver_etudiant(etudiants, matricule)
    if etudiant is None:
        return False

    etudiants.remove(etudiant)
    return True


def nombre_total_etudiants(etudiants):
    """Retourne le nombre total d'étudiants."""
    return len(etudiants)


def moyenne_generale(etudiants):
    """Calcule la moyenne générale des étudiants."""
    if not etudiants:
        return 0
    total = sum(etudiant["Moyenne"] for etudiant in etudiants)
    return round(total / len(etudiants), 2)


def meilleure_moyenne(etudiants):
    """Retourne la meilleure moyenne et l'étudiant correspondant."""
    if not etudiants:
        return None, None

    meilleur = max(etudiants, key=lambda e: e["Moyenne"])
    return meilleur["Moyenne"], meilleur


def plus_faible_moyenne(etudiants):
    """Retourne la plus faible moyenne et l'étudiant correspondant."""
    if not etudiants:
        return None, None

    faible = min(etudiants, key=lambda e: e["Moyenne"])
    return faible["Moyenne"], faible


def afficher_statistiques(etudiants):
    """Affiche les principales statistiques des étudiants."""
    if not etudiants:
        print("Aucun étudiant enregistré pour calculer des statistiques.")
        return

    moyenne_gen = moyenne_generale(etudiants)
    meilleure, etudiant_meilleur = meilleure_moyenne(etudiants)
    faible, etudiant_faible = plus_faible_moyenne(etudiants)

    print("\n=== STATISTIQUES ===")
    print(f"Nombre total d'étudiants : {nombre_total_etudiants(etudiants)}")
    print(f"Moyenne générale : {moyenne_gen}")
    print(
        f"Meilleure moyenne : {meilleure} "
        f"({etudiant_meilleur['Prénom']} {etudiant_meilleur['Nom']})"
    )
    print(
        f"Plus faible moyenne : {faible} "
        f"({etudiant_faible['Prénom']} {etudiant_faible['Nom']})"
    )
