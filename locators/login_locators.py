# Этот файл содержит локаторы для элементов,
# с которыми происходит взаимодействие при авторизации пользователя

from selenium.webdriver.common.by import By


class LoginLocators:
    EMAIL = (By.XPATH, "//div[contains(@class,'input_type_text')]//label[text()='Email']/following-sibling::input")
    PASSWORD = (By.XPATH, "//div[contains(@class,'input_type_password')]//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")