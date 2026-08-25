from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    INGREDIENT_CARD = (By.XPATH, "(//a[contains(@class,'BurgerIngredient_ingredient')])[1]")
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]")
    INGREDIENT_COUNTER = (By.XPATH, "(//p[contains(@class,'counter_counter__num')])[1]")
    BUN_BASKET = (By.XPATH, "//section[contains(@class,'BurgerConstructor_basket')]")


class OrderFeedLocators:
    TOTAL_ALL_TIME_COUNTER = (By.XPATH, "//p[contains(text(),'время')]/following-sibling::p")
    TOTAL_TODAY_COUNTER = (By.XPATH, "//p[contains(text(),'сегодня')]/following-sibling::p")
    ORDER_IN_WORK = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul[contains(@class,'OrderFeed_orderList')]//li")