import os
import pytest
import requests
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from data import CREATE_USER_URL, USER_DATA_URL

os.environ["WDM_LOCAL"] = "1"


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    driver_instance = None

    if request.param == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        service = ChromeService(ChromeDriverManager().install())
        driver_instance = webdriver.Chrome(service=service, options=options)

    elif request.param == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver_instance = webdriver.Firefox(service=service, options=options)

    yield driver_instance
    
    if driver_instance:
        driver_instance.quit()


@pytest.fixture
def user_data():
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return {
        "email": f"test_user_{random_str}@yandex.ru",
        "password": f"pass_{random_str}",
        "name": f"User_{random_str}"
    }


@pytest.fixture
def create_and_delete_user(user_data):
    response = requests.post(CREATE_USER_URL, json=user_data)
    token = response.json().get('accessToken')
    
    yield response, user_data
    
    if token:
        requests.delete(USER_DATA_URL, headers={"Authorization": token})