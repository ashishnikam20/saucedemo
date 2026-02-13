from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.base_page import BasePage

class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION_MESSAGE = (By.CLASS_NAME, "complete-header")

    def enter_checkout_details(self, first, last, postal):
        self.send_keys(self.FIRST_NAME, first)
        self.send_keys(self.LAST_NAME, last)
        self.send_keys(self.POSTAL_CODE, postal)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
        self.wait.until(EC.presence_of_element_located(self.FINISH_BUTTON))

    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()

    def get_confirmation_message(self):
        return self.get_text(self.CONFIRMATION_MESSAGE)
