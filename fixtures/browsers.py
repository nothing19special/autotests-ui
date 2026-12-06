import pytest
from playwright.sync_api import sync_playwright, Page, Playwright
from pages.authentication.registration_page import RegistrationPage


#Открытие страницы. Без дополнительных параметров
@pytest.fixture(scope='session')
def chromium_page(playwright: Playwright) -> Page:
    browser = playwright.chromium.launch(headless=False)
    yield browser.new_page()
    browser.close()


#Создание пользака для получения данных авторизации
@pytest.fixture(scope='session')
def initialize_browser_state(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    registration_page = RegistrationPage(page=page)


    # Переход на страницу регистрации
    registration_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration')

    registration_page.registration_form.fill(email='user.name@gmail.com', username='username', password='password')
    registration_page.click_registration_button()
    # Сохранения состояния клиента
    context.storage_state(path='browser-state.json')
    browser.close()


#Создание страницы с новым контекстом
@pytest.fixture(scope='function')
def chromium_page_with_state(initialize_browser_state, playwright: Playwright) -> Page:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state='browser-state.json')
    page = context.new_page()

    #Возвращение страницы
    yield page
    #Закрытие браузера (опционально)
    browser.close()




