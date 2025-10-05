import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from urls import *


class MainPage(BasePage):

    @allure.step("Открыть главную страницу и дождаться загрузки")
    def open_and_wait_main_page(self):
        self.open_url(UIUrls.MAIN)
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step("Кликнуть на заголовок раздела 'Конструктор'")
    def click_on_constructor_section(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_HEADER_SECTION)

    @allure.step("Проверить, что текущий url соответствует главной странице")
    def is_current_url_main_page(self):
        return self.get_current_url(UIUrls.MAIN) == UIUrls.MAIN

    @allure.step("Проверить, что выбран раздел 'Конструктор' (aria-current='page')")
    def is_selected_section_constructor(self):
        return (
            self.get_attribute_value(
                MainPageLocators.CONSTRUCTOR_HEADER_SECTION, "aria-current"
            )
            == "page"
        )

    @allure.step("Кликнуть на заголовок раздела 'Лента заказов")
    def click_on_orders_feed_section(self):
        self.click_element(MainPageLocators.ORDERS_FEED_HEADER_SECTION)

    @allure.step("Проверить, что выбран раздел 'Лента заказов' (aria-current='page')")
    def is_selected_section_orders_feed(self):
        return (
            self.get_attribute_value(
                MainPageLocators.ORDERS_FEED_HEADER_SECTION, "aria-current"
            )
            == "page"
        )

    @allure.step("Проверить, что текущий url соответствует странице ленты заказов")
    def is_current_url_orders_feed_page(self):
        return self.get_current_url(UIUrls.ORDERS_FEED) == UIUrls.ORDERS_FEED

    @allure.step("Кликнуть на ингредиент '{name}'")
    def click_on_ingredient(self, name):
        self.scroll_to_element(MainPageLocators.ingredient_by_name(name))
        self.click_element(MainPageLocators.ingredient_by_name(name))

    @allure.step("Дождаться появления всплывающего окна 'Детали ингредиента'")
    def wait_for_ingredient_popup(self):
        self.wait_for_element_is_visible(MainPageLocators.INGREDIENT_POPUP)

    @allure.step("Проверить, что название ингредиента в попапе соответствует '{name}'")
    def is_ingredient_name_correct(self, name):
        return self.get_text_on_element(MainPageLocators.INGREDIENT_NAME_POPUP) == name

    @allure.step("Кликнуть крестик всплывающего окна 'Детали ингредиента'")
    def click_to_close_popup(self):
        self.click_element(MainPageLocators.CLOSE_POPUP_BTN)

    @allure.step(
        "Проверить, что всплывающее окно 'Детали ингредиента' не отображается после закрытия"
    )
    def is_popup_closed(self):
        return self.wait_for_element_hide(MainPageLocators.INGREDIENT_POPUP)

    @allure.step("Добавить игредиент {name} в заказ")
    def add_ingredient_to_basket(self, name):
        self.drag_and_drop_element(
            MainPageLocators.ingredient_by_name(name), MainPageLocators.BASKET
        )

    @allure.step("Получить значение в счетчике ингредиента {name}")
    def get_counter_value_for_ingredient(self, name):
        counter_value = self.get_text_on_element(
            MainPageLocators.ingredient_counter_by_name(name)
        )
        # Булки добавляются парой (верх+низ), поэтому делим значение на 2
        if "булка" in name.lower():
            counter_value //= 2
        return counter_value
