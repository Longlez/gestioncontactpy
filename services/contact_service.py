from models.contact import Contact

class ContactService:
    def __init__(self):
        self.contacts = []

    def ajouter_contact(self, nom, prenom):
        """Ajoute un nouveau contact"""
        contact = Contact(nom, prenom)
        self.contacts.append(contact)
        return contact

    def ajouter_telephone(self, contact_id: int, telephone: str) -> bool:
        """Ajoute un numéro à un contact"""
        contact = self.obtenir_contact_par_id(contact_id)
        if contact and not self.numero_existe(telephone):
            contact.ajouter_telephone(telephone)
            return True
        return False

    def numero_existe(self, telephone: str) -> bool:
        """Vérifie si le numéro existe déjà"""
        for contact in self.contacts:
            if telephone in contact.telephones.values():
                return True
        return False

    def lister_contacts(self):
        """Retourne la liste de tous les contacts"""
        return self.contacts

    def obtenir_contact_par_id(self, contact_id: int):
        """Récupère un contact par son ID"""
        for contact in self.contacts:
            if contact.id == contact_id:
                return contact
        return None

    def supprimer_contact(self, contact_id: int) -> bool:
        """Supprime un contact par son ID"""
        initial_length = len(self.contacts)
        self.contacts = [c for c in self.contacts if c.id != contact_id]
        return len(self.contacts) < initial_length

    def supprimer_telephone(self, contact_id: int, tel_id: int) -> bool:
        """Supprime un numéro d'un contact par son ID"""
        contact = self.obtenir_contact_par_id(contact_id)
        if contact:
            return contact.supprimer_telephone(tel_id)
        return False

    def compter_contacts(self) -> int:
        """Retourne le nombre total de contacts"""
        return len(self.contacts)

    def afficher_contacts_detail(self):
        """Affiche tous les contacts avec détails"""
        if not self.contacts:
            return "Aucun contact"
        return "\n".join([str(contact) for contact in self.contacts])

    def modifier_contact(self, contact_id: int, nom: str = None, prenom: str = None) -> bool:
        """Modifie le nom et/ou le prénom d'un contact existant."""
        contact = self.obtenir_contact_par_id(contact_id)
        if not contact:
            return False
        modified = False
        if nom is not None:
            contact.nom = nom
            modified = True
        if prenom is not None:
            contact.prenom = prenom
            modified = True
        return modified

    def modifier_telephone(self, contact_id: int, tel_id: int, nouveau_num: str) -> bool:
        """Modifie un numéro d'un contact. Empêche les doublons."""
        contact = self.obtenir_contact_par_id(contact_id)
        if not contact:
            return False

        actuel = contact.obtenir_telephone(tel_id)
        if actuel is None:
            return False

        # Si le nouveau numéro est différent et existe déjà ailleurs -> refuse
        if nouveau_num != actuel and self.numero_existe(nouveau_num):
            return False

        return contact.modifier_telephone(tel_id, nouveau_num)