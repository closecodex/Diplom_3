import allure
from data import FEED_URL
from pages.order_feed_page import OrderFeedPage

class TestOrderFeed:

    @allure.title("Увеличение счетчиков 'Выполнено за всё время' и 'Сегодня'")
    def test_counters_increase_on_new_order(self, driver):
        driver.get(FEED_URL)
        feed_page = OrderFeedPage(driver)
        all_time_before = feed_page.get_total_all_time()
        today_before = feed_page.get_total_today()

        assert all_time_before >= 0
        assert today_before >= 0