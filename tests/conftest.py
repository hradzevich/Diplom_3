import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from urls import *
from data import *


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

# Фикстура для авторизации пользователя в приложении Stellar Burgers
@pytest.fixture
def authorized_user(driver):
    payload = Credentials.registered_user_credentials
    login_response = requests.post(APIUrls.LOGIN, json=payload)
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
    return access_token

# Функция для создания нового заказа через API Stellar Burgers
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
