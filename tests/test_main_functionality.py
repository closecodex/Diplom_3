import allure
from data import BASE_URL, FEED_URL
from pages.main_page import MainPage

class TestMainFunctionality:

    @allure.title("Переход по клику на 'Конструктор'")
    def test_navigation_to_constructor_success(self, driver):
        driver.get(FEED_URL)
        page = MainPage(driver)
        page.click_constructor()
        assert driver.current_url == f"{BASE_URL}/"

    @allure.title("Переход по клику на раздел 'Лента заказов'")
    def test_navigation_to_order_feed_success(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.click_order_feed()
        assert FEED_URL in driver.current_url

    @allure.title("Появление всплывающего окна с деталями при клике на ингредиент")
    def test_click_ingredient_opens_modal_success(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.click_ingredient()
        assert page.is_modal_displayed()

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_close_modal_success(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        page.click_ingredient()
        page.close_modal()
        assert not page.is_modal_displayed()

    @allure.title("Увеличение счетчика ингредиента при его добавлении")
    def test_ingredient_counter_increases_success(self, driver):
        driver.get(BASE_URL)
        page = MainPage(driver)
        initial_count = page.get_ingredient_counter_value()
        page.add_ingredient_to_order()
        new_count = page.get_ingredient_counter_value()
        assert int(new_count) > int(initial_count)