import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators import OrderFeedLocators
from data import FEED_URL


class OrderFeedPage(BasePage):

    @allure.step("Открытие страницы 'Лента заказов'")
    def open(self):
        self.open_url(FEED_URL)

    @allure.step("Получение значения 'Выполнено за всё время'")
    def get_all_time_orders_count(self):
        element = self.wait.until(EC.visibility_of_element_located(OrderFeedLocators.TOTAL_ALL_TIME_COUNTER))
        self.wait.until(lambda d: element.text.strip() != "")
        return int(element.text.replace(" ", "").replace("\xa0", ""))

    @allure.step("Получение значения 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        element = self.wait.until(EC.visibility_of_element_located(OrderFeedLocators.TOTAL_TODAY_COUNTER))
        self.wait.until(lambda d: element.text.strip() != "")
        return int(element.text.replace(" ", "").replace("\xa0", ""))

    @allure.step("Получение списка номеров заказов в разделе 'В работе'")
    def get_in_progress_order_numbers(self):
        self.wait.until(EC.presence_of_element_located(OrderFeedLocators.ORDER_IN_WORK))
        elements = self.find_elements(OrderFeedLocators.ORDER_IN_WORK)
        return [element.text.strip() for element in elements]