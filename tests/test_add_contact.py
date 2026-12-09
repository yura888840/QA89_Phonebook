import random
from faker import Faker

from models.contact import Contact
from pages.add_contact_page import ContactPage

# а не надо тут классами ?
fake = Faker()
def test_add_contact_success_all_fields(authentificated_driver):
    contact_page = ContactPage(authentificated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        name= fake.name(),
        last_name= fake.last_name(),
        phone=fake.phone_number(),
        email= fake.email(),
        address=fake.address(),
        description=fake.sentence(nb_words=5),
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)


def test_add_contact_success_req_fields(authentificated_driver):
    contact_page = ContactPage(authentificated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        "Anna",
        "Aa",
        f"0123{random_suffix}",
        f"test_anna_{random_suffix}@gmail.com",
        "TelAviv",
        ""
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)


# ToDo - add negative scenarios
# Как комментарии добавлять ? Или - как описание ?


