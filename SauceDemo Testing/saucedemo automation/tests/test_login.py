from pages.login_page import LoginPage


def test_valid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert "inventory" in driver.current_url  # modify again after taking screenshot


def test_invalid_login(setup):
    driver = setup
    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("wrong_pass")
    login.click_login()

    assert "Epic sadface" in login.get_error_message()
