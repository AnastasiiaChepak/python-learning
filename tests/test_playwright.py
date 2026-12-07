def test_open_website(page):
    page.goto("https://example.com")

    assert page.title() == "Example Domain"

def test_login(page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")

    page.get_by_role("button", name="Login").click()

    assert page.get_by_text(
        "You logged into a secure area!"
    ).is_visible()

def test_login_with_wrong_password(page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("WrongPassword123")

    page.get_by_role("button", name="Login").click()

    assert page.get_by_text(
        "Your password is invalid!"
    ).is_visible()