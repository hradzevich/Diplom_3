# Этот файл содержит локаторы, которые используются
# для взаимодействия с элементами на главной странице  веб-приложения

from selenium.webdriver.common.by import By


class MainPageLocators:

    CONSTRUCTOR_HEADER_SECTION = (
        By.XPATH,
        ".//p[text()='Конструктор']/parent::a[contains(@class, 'AppHeader_header')]",
    )

    OVERLAY = (
        By.XPATH,
        ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div",
    )

    ORDERS_FEED_HEADER_SECTION = (
        By.XPATH,
        ".//p[text()='Лента Заказов']/parent::a[contains(@class, 'AppHeader_header')]",
    )

    @staticmethod
    def ingredient_by_name(name):
        return (
            By.XPATH,
            f".//p[contains(@class, 'BurgerIngredient') and text()='{name}']/ancestor::a",
        )

    INGREDIENT_POPUP = (
        By.XPATH,
        ".//h2[text()='Детали ингредиента']/parent::div[contains(@class, 'Modal_modal')]",
    )

    INGREDIENT_NAME_POPUP = (
        By.XPATH,
        ".//section[contains(@class,'Modal_modal') and contains(@class,'opened')]//p[contains(@class,'text_type_main-medium')]",
    )

    CLOSE_POPUP_BTN = (
        By.XPATH,
        ".//section[contains(@class,'Modal_modal') and contains(@class,'opened')]//button[contains(@class,'Modal_modal__close')]",
    )

    BASKET = (By.XPATH, ".//section[contains(@class, 'BurgerConstructor_basket')]")

    @staticmethod
    def ingredient_counter_by_name(name):
        return (
            By.XPATH,
            f".//p[text()='{name}']/preceding-sibling::div[contains(@class,'counter_counter')]/p",
        )
