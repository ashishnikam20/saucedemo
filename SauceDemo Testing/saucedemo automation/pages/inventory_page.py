from selenium.webdriver.common.by import By
from utils.base_page import BasePage


class InventoryPage(BasePage):

    ADD_TO_CART_BUTTON = (By.XPATH, "//button[text()='Add to cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def add_first_product_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    def click_cart(self):
        self.click(self.CART_ICON)
