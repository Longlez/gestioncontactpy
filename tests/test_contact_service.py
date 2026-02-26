from services.contact_service import ContactService


def test_ajouter_contact():
    service = ContactService()
    contact = service.ajouter_contact("Doe", "John")

    contacts = service.lister_contacts()
    assert len(contacts) == 1
    assert contacts[0].nom == "Doe"
    assert contacts[0].prenom == "John"


def test_modifier_contact():
    service = ContactService()
    contact = service.ajouter_contact("Doe", "John")
    updated = service.modifier_contact(contact.id, nom="Roe", prenom="Jane")
    assert updated is True
    c = service.obtenir_contact_par_id(contact.id)
    assert c.nom == "Roe"
    assert c.prenom == "Jane"