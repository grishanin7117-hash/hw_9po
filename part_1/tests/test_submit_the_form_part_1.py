from part_1.pages.registration_page import RegistrationPage


def test_registration_form():
    page = RegistrationPage()

    (page
     .open()
     .fill_first_name('Игорь')
     .fill_last_name('Киров')
     .fill_email('qwerty@mail.com')
     .select_gender('1')                     # мужской пол
     .fill_phone('8167873187')
     .fill_birth_date('1944', 'July', '04')
     .fill_subject('commerce')
     .choose_hobby('1')                     # Sports
     .upload_picture('qa11.jpg.jpg')
     .fill_address('red polyna')
     .select_state('Rajasthan')
     .select_city('Jaipur')
     .submit()
     .should_have_registered(
         first_name='Игорь',
         last_name='Киров',
         email='qwerty@mail.com',
         phone='8167873187',
         birth_date='04 July,1944',
         subject='Commerce',
         hobby='Sports',
         picture='qa11.jpg',
         address='red polyna',
         state='Rajasthan',
         city='Jaipur'
     ))
