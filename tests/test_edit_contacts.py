from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from faker import Faker

fake = Faker()
def test_edit_contact_name_update(authentificated_driver):
    contact_page = ContactPage(authentificated_driver)
    contacts_page = ContactsPage(authentificated_driver)

    contact = Contact(
        name=fake.name(),
        last_name=fake.last_name(),
        phone=fake.phone_number(),
        email=fake.unique.email(),
        address=fake.address(),
        description=fake.sentence(nb_words=5)
    )

    contact_page.create_contact(contact)
    new_name = fake.first_name()

    contacts_page.open_contact_details(contact.phone)
    contacts_page.open_edit_mode()
    contacts_page.set_edit_fill(contacts_page.EDIT_NAME_INPUT, new_name)
    contacts_page.submit_edit_mode()

    assert contacts_page.contact_name_for_phone(contact.phone) == new_name
