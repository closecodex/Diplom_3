import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие URL: {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Поиск элемента: {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Поиск списка элементов: {locator}")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Клик по элементу: {locator}")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получение текста элемента: {locator}")
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step("Проверка отображения элемента: {locator}")
    def is_element_displayed(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    @allure.step("Ожидание исчезновения элемента: {locator}")
    def wait_until_element_disappears(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Выполнение JS-скрипта")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)