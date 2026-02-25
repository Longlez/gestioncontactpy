class Contact:
    compteur_id = 1
    
    def __init__(self, nom: str, prenom: str):
        self.id = Contact.compteur_id
        Contact.compteur_id += 1
        self.nom = nom
        self.prenom = prenom
        self.telephones = {}  # {id_telephone: numero}
        self.compteur_tel_id = 1

    def ajouter_telephone(self, telephone: str) -> int:
        """Ajoute un numéro et retourne son ID"""
        tel_id = self.compteur_tel_id
        self.telephones[tel_id] = telephone
        self.compteur_tel_id += 1
        return tel_id

    def supprimer_telephone(self, tel_id: int) -> bool:
        """Supprime un numéro par son ID"""
        if tel_id in self.telephones:
            del self.telephones[tel_id]
            return True
        return False

    def obtenir_telephone(self, tel_id: int) -> str:
        """Récupère un numéro par son ID"""
        return self.telephones.get(tel_id)

    def modifier_telephone(self, tel_id: int, nouveau_num: str) -> bool:
        """Modifie un numéro existant par son ID"""
        if tel_id in self.telephones:
            self.telephones[tel_id] = nouveau_num
            return True
        return False

    def __str__(self):
        tel_str = ", ".join([f"ID:{tid}:{tel}" for tid, tel in self.telephones.items()])
        return f"ID Contact: {self.id} | {self.prenom} {self.nom} | Téléphones: {tel_str if tel_str else 'Aucun'}"