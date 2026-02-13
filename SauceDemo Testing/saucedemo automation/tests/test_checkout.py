from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_end_to_end_checkout(setup):
    driver = setup

    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    # Login
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    # Add Product
    inventory.add_first_product_to_cart()
    inventory.click_cart()

    # Checkout
    cart.click_checkout()
    checkout.enter_checkout_details("Ashish", "Nikam", "400001")
    checkout.click_continue()
    print("Current URL after continue:", driver.current_url)

    checkout.click_finish()

    assert "Thank you" in checkout.get_confirmation_message()
