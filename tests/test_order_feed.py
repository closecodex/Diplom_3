import allure
from data import CREATE_ORDER_URL, VALID_INGREDIENTS
import requests
from pages.order_feed_page import OrderFeedPage


class TestOrderFeed:

    @allure.title("Проверка увеличения счётчиков заказов 'За всё время' и 'За сегодня'")
    def test_counters_increase_on_new_order(self, driver, create_and_delete_user):
        feed_page = OrderFeedPage(driver)
        feed_page.open()
        
        all_time_before = feed_page.get_all_time_orders_count()
        today_before = feed_page.get_today_orders_count()

        user_response, _ = create_and_delete_user
        token = user_response.json().get("accessToken")
        requests.post(
            CREATE_ORDER_URL, 
            json={"ingredients": VALID_INGREDIENTS}, 
            headers={"Authorization": token}
        )

        feed_page.open()
        all_time_after = feed_page.get_all_time_orders_count()
        today_after = feed_page.get_today_orders_count()

        assert all_time_after > all_time_before
        assert today_after > today_before

    @allure.title("Проверка появления номера созданного заказа в разделе 'В работе'")
    def test_order_number_in_in_progress_section(self, driver, create_and_delete_user):
        user_response, _ = create_and_delete_user
        token = user_response.json().get("accessToken")

        response = requests.post(
            CREATE_ORDER_URL,
            json={"ingredients": VALID_INGREDIENTS},
            headers={"Authorization": token}
        )
        order_number = response.json().get("order", {}).get("number")

        feed_page = OrderFeedPage(driver)
        feed_page.open()

        in_progress_orders = feed_page.get_in_progress_order_numbers()

        formatted_order_number = f"0{order_number}"
        
        assert formatted_order_number in in_progress_orders or str(order_number) in in_progress_orders