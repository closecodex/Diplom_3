import allure
from pages.base_page import BasePage
from locators import MainPageLocators

JS_DRAG_AND_DROP = """
var src=arguments[0], tgt=arguments[1];
var dataTransfer = new DataTransfer();
src.dispatchEvent(new DragEvent('dragstart', {dataTransfer: dataTransfer, bubbles: true}));
tgt.dispatchEvent(new DragEvent('drop', {dataTransfer: dataTransfer, bubbles: true}));
src.dispatchEvent(new DragEvent('dragend', {dataTransfer: dataTransfer, bubbles: true}));
"""


class MainPage(BasePage):

    @allure.step("Клик по кнопке 'Конструктор'")
    def click_constructor(self):
        element = self.find_element(MainPageLocators.CONSTRUCTOR_BUTTON)
        try:
            element.click()
        except Exception:
            self.execute_script("arguments[0].click();", element)

    @allure.step("Клик по кнопке 'Лента заказов'")
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по ингредиенту")
    def click_ingredient(self):
        self.click_element(MainPageLocators.INGREDIENT_CARD)

    @allure.step("Проверка отображения всплывающего окна")
    def is_modal_displayed(self):
        return self.is_element_displayed(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Закрытие всплывающего окна")
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_until_element_disappears(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Добавление ингредиента в заказ via Drag&Drop")
    def add_ingredient_to_order(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT_CARD)
        basket = self.find_element(MainPageLocators.BUN_BASKET)
        self.execute_script(JS_DRAG_AND_DROP, ingredient, basket)

    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter_value(self):
        if self.is_element_displayed(MainPageLocators.INGREDIENT_COUNTER):
            return self.get_text(MainPageLocators.INGREDIENT_COUNTER)
        return "0"