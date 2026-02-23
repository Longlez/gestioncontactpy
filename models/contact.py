class Contact:
    def __init__(self, nom: str, prenom: str, telephone: str):
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.telephone}"