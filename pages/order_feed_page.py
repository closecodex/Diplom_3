import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators import OrderFeedLocators


class OrderFeedPage(BasePage):

    @allure.step("Получение значения 'Выполнено за всё время'")
    def get_total_all_time(self):
        element = self.wait.until(EC.visibility_of_element_located(OrderFeedLocators.TOTAL_ALL_TIME_COUNTER))
        self.wait.until(lambda d: element.text.strip() != "")
        return int(element.text.replace(" ", "").replace("\xa0", ""))

    @allure.step("Получение значения 'Выполнено за сегодня'")
    def get_total_today(self):
        element = self.wait.until(EC.visibility_of_element_located(OrderFeedLocators.TOTAL_TODAY_COUNTER))
        self.wait.until(lambda d: element.text.strip() != "")
        return int(element.text.replace(" ", "").replace("\xa0", ""))