from models.contact import Contact

class ContactService:
    def __init__(self):
        self.contacts = []

    def ajouter_contact(self, nom, prenom, telephone):
        contact = Contact(nom, prenom, telephone)
        self.contacts.append(contact)

    def lister_contacts(self):
        return self.contacts