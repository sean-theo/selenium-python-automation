from pages.login_page import LoginPage

def test_can_open_login_page(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url

def test_login_fails_with_invalid_credentials(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("bad_user", "bad_sauce")

    error = login_page.get_error_message()
    assert error.is_displayed()