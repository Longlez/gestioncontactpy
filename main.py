from services.contact_service import ContactService

def main():
    service = ContactService()

    while True:
        print("\n========== GESTION DE CONTACTS ==========")
        print("1. Ajouter un contact")
        print("2. Ajouter un numéro à un contact")
        print("3. Afficher tous les contacts")
        print("4. Supprimer un contact")
        print("5. Supprimer un numéro d'un contact")
        print("6. Vérifier si un numéro existe")
        print("7. Compter les contacts")
        print("8. Modifier un contact")
        print("9. Modifier un numéro d'un contact")
        print("10. Quitter")

        choix = input("Choisissez une option : ")

        if choix == "1":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            contact = service.ajouter_contact(nom, prenom)
            print(f"Contact ajouté avec succès (ID: {contact.id})")

        elif choix == "2":
            contact_id = int(input("ID du contact : "))
            contact = service.obtenir_contact_par_id(contact_id)
            if not contact:
                print("Contact non trouvé")
                continue
            
            telephone = input("Numéro de téléphone : ")
            
            if service.numero_existe(telephone):
                print("Ce numéro existe déjà!")
            else:
                service.ajouter_telephone(contact_id, telephone)
                tel_id = max(contact.telephones.keys())
                print(f"Numéro ajouté avec succès (ID: {tel_id})")

        elif choix == "3":
            contacts = service.lister_contacts()
            if not contacts:
                print("Aucun contact")
            else:
                for c in contacts:
                    print(c)
        
        elif choix == "4":
            contact_id = int(input("ID du contact à supprimer : "))
            if service.supprimer_contact(contact_id):
                print("Contact supprimé avec succès")
            else:
                print("Contact non trouvé")

        elif choix == "5":
            contact_id = int(input("ID du contact : "))
            contact = service.obtenir_contact_par_id(contact_id)
            if not contact:
                print("Contact non trouvé")
                continue
            
            print(f"Numéros du contact {contact.prenom} {contact.nom}:")
            for tid, tel in contact.telephones.items():
                print(f"  ID: {tid} - {tel}")
            
            if not contact.telephones:
                print("Aucun numéro à supprimer")
                continue
            
            tel_id = int(input("ID du numéro à supprimer : "))
            if service.supprimer_telephone(contact_id, tel_id):
                print("Numéro supprimé avec succès")
            else:
                print("Numéro non trouvé")

        elif choix == "6":
            telephone = input("Numéro à vérifier : ")
            if service.numero_existe(telephone):
                print(f"Le numéro {telephone} existe déjà")
            else:
                print(f"Le numéro {telephone} n'existe pas")

        elif choix == "7":
            count = service.compter_contacts()
            print(f"Nombre total de contacts: {count}")

        elif choix == "8":
            contact_id = int(input("ID du contact à modifier : "))
            contact = service.obtenir_contact_par_id(contact_id)
            if not contact:
                print("Contact non trouvé")
                continue

            nom = input(f"Nom ({contact.nom}) : ")
            prenom = input(f"Prénom ({contact.prenom}) : ")
            nom = nom.strip() or None
            prenom = prenom.strip() or None

            if service.modifier_contact(contact_id, nom=nom, prenom=prenom):
                print("Contact modifié avec succès")
            else:
                print("Aucune modification effectuée")

        elif choix == "9":
            contact_id = int(input("ID du contact : "))
            contact = service.obtenir_contact_par_id(contact_id)
            if not contact:
                print("Contact non trouvé")
                continue

            if not contact.telephones:
                print("Aucun numéro à modifier")
                continue

            print(f"Numéros du contact {contact.prenom} {contact.nom}:")
            for tid, tel in contact.telephones.items():
                print(f"  ID: {tid} - {tel}")

            tel_id = int(input("ID du numéro à modifier : "))
            nouveau = input("Nouveau numéro : ")
            if service.modifier_telephone(contact_id, tel_id, nouveau):
                print("Numéro modifié avec succès")
            else:
                print("Échec de la modification (numéro existant ou non trouvé)")

        elif choix == "10":
            print("Au revoir!")
            break

        else:
            print("Choix invalide")

if __name__ == "__main__":
    main()