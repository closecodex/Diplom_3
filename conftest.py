import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

os.environ["WDM_LOCAL"] = "1"


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    driver_instance = None

    if request.param == "chrome":
        service = ChromeService(ChromeDriverManager().install())
        driver_instance = webdriver.Chrome(service=service)

    elif request.param == "firefox":
        service = FirefoxService(GeckoDriverManager(version="v0.34.0").install())
        driver_instance = webdriver.Firefox(service=service)

    driver_instance.maximize_window()
    yield driver_instance
    driver_instance.quit()