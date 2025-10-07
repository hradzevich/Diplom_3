import pytest
import allure
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from urls import *
from generators import generate_user_data


# Фикстура для запуска браузера
@pytest.fixture(params=["chrome", "firefox"], scope="function")
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()


# Фикстура, которая создает одного пользователя на весь прогон
@pytest.fixture(scope="session")
def test_user():
    register_payload = generate_user_data()
    headers = {"Content-Type": "application/json"}
    register_response = requests.post(
        APIUrls.REGISTER, json=register_payload, headers=headers, timeout=30
    )
    register_json = register_response.json()
    # Если пользователь уже существует
    if not register_json.get("success"):
        login_payload = {
            "email": register_payload["email"],
            "password": register_payload["password"],
        }
        login_response = requests.post(APIUrls.LOGIN, json=login_payload, timeout=30)
        access_token = login_response.json().get("accessToken")
    else:
        access_token = register_json.get("accessToken")

    yield {
        "email": register_payload["email"],
        "password": register_payload["password"],
        "access_token": access_token,
    }

    headers = {"Authorization": access_token}
    requests.delete(APIUrls.DELETE, headers=headers)


# Фикстура, которая авторизует пользователя в браузере
@pytest.fixture(scope="function")
def authorized_driver(driver, test_user):
    driver.get(UIUrls.MAIN)
    driver.add_cookie({"name": "accessToken", "value": test_user["access_token"]})
    driver.refresh()
    return driver


# Фикстура для создания нового заказа через API Stellar Burgers
@pytest.fixture(scope="function")
def created_order(test_user):
    def _create_order():
        with allure.step("Создать новый заказ через API"):
            headers = {"Authorization": test_user["access_token"]}

            get_ingredients_response = requests.get(APIUrls.INGREDIENTS, timeout=30)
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
