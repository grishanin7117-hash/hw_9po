import pytest
from selene import browser
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope='function', autouse=True)
def browser_management():
    options = Options()
    options.page_load_strategy = 'eager'
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option('useAutomationExtension', False)

    browser.config.driver_options = options
    browser.config.base_url = 'https://demoqa.com'
    browser.config.window_width = 1280
    browser.config.window_height = 900
    browser.config.timeout = 30.0

    yield

    browser.quit()

    # Базовые настройки Selene
    browser.config.base_url = 'https://demoqa.com'
    browser.config.window_width = 1280
    browser.config.window_height = 900
    browser.config.timeout = 30.0

    yield

    browser.quit()