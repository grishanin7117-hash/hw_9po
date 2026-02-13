import os
from selene import browser, have, by, be
from selene.support.conditions import be as sbe
from part_2.models.user import User
from part_2.models.enums import Gender, Hobby, State


class RegistrationPage:
    # Локаторы — такие же, как в Part_1
    __FIRST_NAME = '#firstName'
    __LAST_NAME = '#lastName'
    __EMAIL = '#userEmail'
    __GENDER_RADIO = 'label[for="gender-radio-{}"]'
    __PHONE = '#userNumber'
    __DATE_INPUT = '#dateOfBirthInput'
    __YEAR_SELECT = '.react-datepicker__year-select'
    __MONTH_SELECT = '.react-datepicker__month-select'
    __DAY = '.react-datepicker__day--{:0>3}'
    __SUBJECTS = '#subjectsInput'
    __HOBBIES_CHECKBOX = 'label[for="hobbies-checkbox-{}"]'
    __PICTURE = '#uploadPicture'
    __CURRENT_ADDRESS = '#currentAddress'
    __STATE = '#state'
    __CITY = '#city'
    __SUBMIT = '#submit'

    __MODAL_DIALOG = '.modal-dialog'
    __MODAL_BODY = '.modal-body'

    def open(self):
        browser.open('https://demoqa.com/automation-practice-form')
        self._remove_ads()
        return self

    def _remove_ads(self):
        browser.driver.execute_script("$('#fixedban').remove()")
        browser.driver.execute_script("$('footer').remove()")

    # ---------- Высокоуровневый метод регистрации ----------
    def register(self, user: User):
        # Имя, фамилия, email
        browser.element(self.__FIRST_NAME).type(user.first_name)
        browser.element(self.__LAST_NAME).type(user.last_name)
        browser.element(self.__EMAIL).type(user.email)

        # Пол — конвертируем Gender в номер радио-кнопки
        gender_map = {
            Gender.MALE: '1',
            Gender.FEMALE: '2',
            Gender.OTHER: '3'
        }
        browser.element(self.__GENDER_RADIO.format(gender_map[user.gender])).click()

        # Телефон
        browser.element(self.__PHONE).type(user.phone)

        # Дата рождения
        browser.element(self.__DATE_INPUT).click()
        browser.element(self.__YEAR_SELECT).click()
        browser.element(self.__YEAR_SELECT).element(by.text(user.birth_year)).click()
        browser.element(self.__MONTH_SELECT).click()
        browser.element(self.__MONTH_SELECT).element(by.text(user.birth_month)).click()
        browser.element(self.__DAY.format(user.birth_day)).click()

        # Предмет
        browser.element(self.__SUBJECTS).type(user.subject).press_enter()

        # Хобби
        hobby_map = {
            Hobby.SPORTS: '1',
            Hobby.READING: '2',
            Hobby.MUSIC: '3'
        }
        browser.element(self.__HOBBIES_CHECKBOX.format(hobby_map[user.hobby])).click()

        # Картинка
        if user.picture:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            project_root = os.path.dirname(current_dir)  # поднимаемся из pages в Part_2
            file_path = os.path.join(project_root, 'resources', 'images', user.picture)
            browser.element(self.__PICTURE).send_keys(file_path)

        # Адрес
        browser.element(self.__CURRENT_ADDRESS).type(user.address)

        # Штат
        browser.element(self.__STATE).click()
        browser.element(self.__STATE).element(by.text(user.state.value)).click()

        # Город
        browser.element(self.__CITY).click()
        browser.element(self.__CITY).element(by.text(user.city)).click()

        # Отправка
        browser.element(self.__SUBMIT).click()
        return self

    # ---------- Проверка ----------
    def should_have_registered(self, user: User):
        browser.element(self.__MODAL_DIALOG).should(sbe.visible)
        modal_body = browser.element(self.__MODAL_BODY)

        modal_body.should(have.text(user.first_name))
        modal_body.should(have.text(user.last_name))
        modal_body.should(have.text(user.email))
        modal_body.should(have.text(user.phone))
        modal_body.should(have.text(f'{int(user.birth_day)} {user.birth_month},{user.birth_year}'))
        modal_body.should(have.text(user.subject.capitalize()))  # 'commerce' → 'Commerce'
        modal_body.should(have.text(user.hobby.value))
        if user.picture:
            modal_body.should(have.text(user.picture))
        modal_body.should(have.text(user.address))
        modal_body.should(have.text(user.state.value))
        modal_body.should(have.text(user.city))
        return self