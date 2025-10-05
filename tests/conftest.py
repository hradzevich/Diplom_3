import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import random as r

from urls import *
from generators import generate_user_data
from data import Ingredients


# Фикстура для запуска браузера
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
        driver.get(UIUrls.MAIN)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
        driver.get(UIUrls.MAIN)
    yield driver
    driver.quit()


# Фикстура для выбора случайного ингредиента
@pytest.fixture
def random_ingredient():
    name = r.choice(Ingredients.INGREDIENTS)
    return name


# Фикстура создаёт нового пользователя через API, авторизует его, добавляет токен в cookies
# и возвращает access_token. После теста — удаляет пользователя
@pytest.fixture
def authorized_user(driver):
    headers = {"Content-Type": "application/json"}

    register_payload = generate_user_data()
    requests.post(APIUrls.REGISTER, json=register_payload, headers=headers)

    login_payload = {
        "email": register_payload["email"],
        "password": register_payload["password"],
    }
    login_response = requests.post(APIUrls.LOGIN, json=login_payload)
    access_token = login_response.json().get("accessToken")

    driver.get(UIUrls.MAIN)
    driver.add_cookie(
        {
            "name": "accessToken",
            "value": access_token,
            "path": "/",
            "domain": "stellarburgers.nomoreparties.site",
        }
    )
    driver.refresh()

    yield access_token

    headers = {"Authorization": access_token}
    requests.delete(APIUrls.DELETE, headers=headers)


# Фикстура для создания нового заказа через API Stellar Burgers
@pytest.fixture
def created_order(authorized_user):
    headers = {"Authorization": authorized_user}

    get_ingredients_response = requests.get(APIUrls.INGREDIENTS)
    list_of_ingredients = get_ingredients_response.json()["data"]
    ingredients = []
    for ingr in list_of_ingredients:
        ingredients.append(ingr["_id"])

    payload = {"ingredients": ingredients[:2]}
    create_order_response = requests.post(APIUrls.ORDER, json=payload, headers=headers)
    return create_order_response.json()["order"].get("number")
