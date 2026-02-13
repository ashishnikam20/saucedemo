from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_product_to_cart(setup):
    driver = setup

    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    inventory.add_first_product_to_cart()

    assert inventory.get_cart_count() == "1"
