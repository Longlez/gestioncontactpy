from services.contact_service import ContactService

def test_ajouter_contact():
    service = ContactService()
    service.ajouter_contact("Doe", "John", "123456")

    contacts = service.lister_contacts()
    assert len(contacts) == 1
    assert contacts[0].nom == "Doe"
    assert contacts[0].prenom == "John"
    assert contacts[0].telephone == "123456"