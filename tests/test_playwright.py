from pages.login_page import LoginPage

def test_open_website(page):
    page.goto("https://example.com")

    assert page.title() == "Example Domain"

def test_login(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.enter_username("tomsmith")
    login_page.enter_password("SuperSecretPassword!")
    login_page.click_login()

    login_page.assert_login_successful()
    login_page.assert_secure_area_heading()

def test_login_with_wrong_password(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.enter_username("tomsmith")
    login_page.enter_password("WrongPassword123")
    login_page.click_login()

    login_page.assert_login_error_visible()

def test_login_page_title(page):
    login_page = LoginPage(page)

    login_page.open()

    assert login_page.get_page_title() == "The Internet"

def test_username_field_is_visible(page):
    login_page = LoginPage(page)

    login_page.open()

    assert login_page.is_username_field_visible()

def test_password_field_is_visible(page):
    login_page = LoginPage(page)

    login_page.open()

    assert login_page.is_password_field_visible()

def test_login_heading_is_visible(page):
    login_page = LoginPage(page)

    login_page.open()

    login_page.is_login_heading_visible()