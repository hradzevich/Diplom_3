import pytest
import allure
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from urls import *
from generators import generate_user_data


# Фикстура для запуска браузера
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()


# Фикстура создаёт нового пользователя через API, авторизует его, добавляет токен в cookies
# и возвращает access_token. После теста — удаляет пользователя
@pytest.fixture
def authorized_user(driver):
    with allure.step("Авторизоваться пользователем через API"):
        headers = {"Content-Type": "application/json"}

        register_payload = generate_user_data()
        requests.post(
            APIUrls.REGISTER, json=register_payload, headers=headers, timeout=10
        )

        login_payload = {
            "email": register_payload["email"],
            "password": register_payload["password"],
        }
        login_response = requests.post(APIUrls.LOGIN, json=login_payload, timeout=10)
        access_token = login_response.json().get("accessToken")

        driver.get(UIUrls.MAIN)
        driver.add_cookie({"name": "accessToken", "value": access_token})
        driver.refresh()

    yield access_token

    headers = {"Authorization": access_token}
    requests.delete(APIUrls.DELETE, headers=headers)


# Фикстура для создания нового заказа через API Stellar Burgers
@pytest.fixture
def created_order():
    def _create_order(authorized_user):
        with allure.step("Создать новый заказ через API"):
            headers = {"Authorization": authorized_user}

            get_ingredients_response = requests.get(APIUrls.INGREDIENTS, timeout=10)
            list_of_ingredients = get_ingredients_response.json()["data"]
            ingredients = []
            for ingr in list_of_ingredients:
                ingredients.append(ingr["_id"])

            payload = {"ingredients": ingredients[:2]}
            create_order_response = requests.post(
                APIUrls.ORDER, json=payload, headers=headers, timeout=10
            )

        with allure.step("Получить номер созданного заказа"):
            return create_order_response.json()["order"].get("number")

    return _create_order
