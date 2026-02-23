from services.contact_service import ContactService

def main():
    service = ContactService()

    while True:
        print("\n1. Ajouter un contact")
        print("2. Afficher les contacts")
        print("3. Quitter")

        choix = input("Choisissez une option : ")

        if choix == "1":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            telephone = input("Téléphone : ")
            service.ajouter_contact(nom, prenom, telephone)
            print("Le contact est ajouté avec succès")

        elif choix == "2":
            contacts = service.lister_contacts()
            if not contacts:
                print("Aucun contact")
            else:
                for c in contacts:
                    print(c)

        elif choix == "3":
            print("Bye")
            break

        else:
            print("Choix invalide")

if __name__ == "__main__":
    main()