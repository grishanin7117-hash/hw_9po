from part_2.models.user import User
from part_2.models.enums import Gender, Hobby, State


IGOR = User(
    first_name='Игорь',
    last_name='Киров',
    email='qwerty@mail.com',
    gender=Gender.MALE,
    phone='8167873187',
    birth_day='04',
    birth_month='July',
    birth_year='1944',
    subject='commerce',
    hobby=Hobby.SPORTS,
    picture='qa11.jpg.jpg',
    address='red polyna',
    state=State.RAJASTHAN,
    city='Jaipur'
)