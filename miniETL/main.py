from pathlib import Path

from minietl.io import extract_notes_from_json
from minietl.note import Note
from minietl.stats import Stats
from minietl.user import User
import sys


def display_user_list() -> None:
    print("liste de nom")
    while True:
        print("Que voulez vous faire sur la liste ?")
        print("acceder a un éleve en particulier ? (1)")
        print("Retour au menue principal (r)")
        print("quitter (q) ")  # jsp
        choice = input(" choix : ")

        match choice.lower():
            case "1":
                print("Hugo Morais")
                print("rentrer le nom de le nom de l'etudiant")
                user = ask_for_user()
                display_action_user(user)
            case "r":
                break
            case "q":
                sys.exit()


def display_best_student() -> None:
    print("best student")


def display_action_user(user: User):
    while True:
        print(f"Que voulez vous faire avec {user.name}")
        print("Sa moyenne générale (1)")
        print("Note max(2)")
        print("Note min(3)")
        print("note unique (4) ")
        print("nombre de note (5)")
        print("expoter json(6)")
        print("Menue Principal(m)")
        print("quitter (q)")
        choice = input("Choix : ")

        match choice.lower():
            case "1":
                print(
                    f"la moyenne générale de {user.name} est {user.stats.get_mean_note()} :"
                )
            case "2":
                print(
                    f"la note max qu'a obtenu {user.name} est {user.stats.get_max_note()}"
                )
            case "3":
                print(
                    f"la note min qu'a obtenu {user.name} est {user.stats.get_min_note()}"
                )
            case "4":
                print(
                    f"notes uniques de {user.name} : {user.stats.get_number_of_notes()}"
                )
            case "5":
                print(f"{user.name} a {user.stats.get_unique_notes()} notes")
            case "6":
                export_path = Path("export_notes.json")
                user.stats.export_report_to_json(export_path)
                print(f"les notes ont bien été exporté vers {export_path}")
            case "m":
                break
            case "q":
                sys.exit()


def ask_for_user() -> User:
    name = input(" Nom de l'étudiant : ")
    name = name.strip()
    return User(name)


if __name__ == "__main__":

    while True:

        print("Que voulez vous faire ?")
        print("Afficher la liste (1)")
        print("Afficher les noms des trois meilleures moyennes(2)")
        print("Quitter(q)")
        choice = input("choix : ")

        match choice.lower():
            case "1":
                display_user_list()
            case "2":
                display_best_student()
            case "q":
                break
            case _:
                print("choix inconnu")

    # stats = Stats()

    # while True:
    #     try:
    #         note = Note.from_user_input()
    #         stats.add_note(note)
    #     except ValueError as e:
    #         print(e)
    #     except RuntimeError:
    #         break

    # print(stats)

    # stats.save_to_json(Path("data") / "notes.json")

    # resultat_json = extract_notes_from_json()
    # print(resultat_json)
