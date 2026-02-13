from part_2.pages.registration_page import RegistrationPage
from part_2.models.users import IGOR


def test_registration_form_high_level():
    page = RegistrationPage()
    page.open()
    page.register(IGOR)
    page.should_have_registered(IGOR)