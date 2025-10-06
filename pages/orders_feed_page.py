import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.base_locators import BaseLocators
from urls import *


class OrdersFeedPage(BasePage):

    @allure.step("Открыть страницу с лентой заказов и дождаться загрузки")
    def open_and_wait_orders_feed_page(self):
        self.open_url(UIUrls.ORDERS_FEED)
        self.wait_for_element_hide(BaseLocators.OVERLAY)

    @allure.step("Проверить, что выбран раздел 'Лента заказов' (aria-current='page')")
    def is_selected_section_orders_feed(self):
        return (
            self.get_attribute_value(
                BaseLocators.ORDERS_FEED_HEADER_SECTION, "aria-current"
            )
            == "page"
        )

    @allure.step("Проверить, что текущий url соответствует странице ленты заказов")
    def is_current_url_orders_feed_page(self):
        return self.get_current_url() == UIUrls.ORDERS_FEED
