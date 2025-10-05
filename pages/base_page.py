# Этот файл содержит базовый класс для работы с веб-страницами при помощи Selenium.
# Класс BasePage предоставляет основные функции для взаимодействия с элементами на странице,
# такие как открытие страницы, ожидание видимости или кликабельности элементов, ввод текста,
# и другие действия, которые могут быть использованы в тестах для сервиса Stellar Burgers

import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from seletools.actions import drag_and_drop


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Подождать пока элемент не станет невидимым")
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, timeout=10).until(
            EC.invisibility_of_element_located(locator)
        )
        return self.driver.find_element(*locator)
    
    @allure.step("Проскроллить до элемента")
    def scroll_to_element(self, locator):
        element = self.wait_for_element_is_visible(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    @allure.step("Перетащить элемент")
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)

    @allure.step("Подождать видимости элемента")
    def wait_for_element_is_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Подождать кликабельности элемента")
    def wait_for_element_is_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Найти элемент")
    def get_element(self, locator):
        return self.wait_for_element_is_visible(locator)

    @allure.step("Кликнуть на элемент")
    def click_element(self, locator):
        element = self.wait_for_element_is_clickable(locator)
        element.click()

    
    @allure.step("Ввести данные")
    def input_text(self, locator, text):
        element = self.wait_for_element_is_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Подождать загрузки страницы")
    def wait_for_url(self, url):
        return self.wait.until(EC.url_contains(url))
    

    @allure.step("Получить url текущей страницы")
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Получить значение атрибута элемента")
    def get_attribute_value(self, locator, attribute):
        element = self.wait_for_element_is_visible(locator)
        return element.get_attribute(attribute)
    
    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator):
        element = self.wait_for_element_is_visible(locator)
        return element.text