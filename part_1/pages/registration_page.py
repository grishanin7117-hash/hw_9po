import os
from selene import browser, have, by, be
from selene.support.conditions import be as sbe


class RegistrationPage:
    __FIRST_NAME = '#firstName'
    __LAST_NAME = '#lastName'
    __EMAIL = '#userEmail'
    __GENDER_RADIO = 'label[for="gender-radio-{}"]'  # параметр: 1,2,3
    __PHONE = '#userNumber'
    __DATE_INPUT = '#dateOfBirthInput'
    __YEAR_SELECT = '.react-datepicker__year-select'
    __MONTH_SELECT = '.react-datepicker__month-select'
    __DAY = '.react-datepicker__day--{:0>3}'
    __SUBJECTS = '#subjectsInput'
    __HOBBIES_CHECKBOX = 'label[for="hobbies-checkbox-{}"]'  # параметр: 1,2,3
    __PICTURE = '#uploadPicture'
    __CURRENT_ADDRESS = '#currentAddress'
    __STATE = '#state'
    __CITY = '#city'
    __SUBMIT = '#submit'

    # Модальное окно результатов
    __MODAL_DIALOG = '.modal-dialog'
    __MODAL_BODY = '.modal-body'

    def open(self):
        browser.open('https://demoqa.com/automation-practice-form')
        self._remove_ads()
        return self

    def _remove_ads(self):
        """Удаляет баннеры и футер — точь-в-точь как в вашем коде."""
        browser.driver.execute_script("$('#fixedban').remove()")
        browser.driver.execute_script("$('footer').remove()")

    # ---------- Fluent-методы (возвращают self) ----------
    def fill_first_name(self, value: str):
        browser.element(self.__FIRST_NAME).type(value)
        return self

    def fill_last_name(self, value: str):
        browser.element(self.__LAST_NAME).type(value)
        return self

    def fill_email(self, value: str):
        browser.element(self.__EMAIL).type(value)
        return self

    def select_gender(self, radio_number: str):
        """radio_number: '1' — Male, '2' — Female, '3' — Other"""
        browser.element(self.__GENDER_RADIO.format(radio_number)).click()
        return self

    def fill_phone(self, value: str):
        browser.element(self.__PHONE).type(value)
        return self

    def fill_birth_date(self, year: str, month: str, day: str):
        """
        year: '1944'
        month: 'July'
        day: '04'  (с ведущим нулём, как в вашем коде)
        """
        browser.element(self.__DATE_INPUT).click()

        # Выбор года
        browser.element(self.__YEAR_SELECT).click()
        browser.element(self.__YEAR_SELECT).element(by.text(year)).click()

        # Выбор месяца
        browser.element(self.__MONTH_SELECT).click()
        browser.element(self.__MONTH_SELECT).element(by.text(month)).click()

        # Выбор дня (формат --004, --014 и т.д.)
        browser.element(self.__DAY.format(day)).click()
        return self

    def fill_subject(self, subject_name: str):
        browser.element(self.__SUBJECTS).type(subject_name).press_enter()
        return self

    def choose_hobby(self, checkbox_number: str):
        """checkbox_number: '1' — Sports, '2' — Reading, '3' — Music"""
        browser.element(self.__HOBBIES_CHECKBOX.format(checkbox_number)).click()
        return self

    def upload_picture(self, filename: str):
        """filename — имя файла в папке Part_1/resources/images/"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)  # поднимаемся из pages в Part_1
        file_path = os.path.join(project_root, 'resources', 'images', filename)
        browser.element(self.__PICTURE).send_keys(file_path)
        return self

    def fill_address(self, address: str):
        browser.element(self.__CURRENT_ADDRESS).type(address)
        return self

    def select_state(self, state_name: str):
        """Выбор штата: клик по #state, затем по option с текстом"""
        browser.element(self.__STATE).click()
        browser.element(self.__STATE).element(by.text(state_name)).click()
        return self

    def select_city(self, city_name: str):
        """Выбор города: клик по #city, затем по option с текстом"""
        browser.element(self.__CITY).click()
        browser.element(self.__CITY).element(by.text(city_name)).click()
        return self

    def submit(self):
        browser.element(self.__SUBMIT).click()
        return self

    # ---------- Проверка (полностью как в вашем коде) ----------
    def should_have_registered(self, **expected_texts):
        """
        Проверяет, что модальное окно содержит все переданные тексты.
        Пример вызова:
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
            )
        """
        browser.element(self.__MODAL_DIALOG).should(sbe.visible)
        modal_body = browser.element(self.__MODAL_BODY)
        for key, value in expected_texts.items():
            modal_body.should(have.text(str(value)))
        return self