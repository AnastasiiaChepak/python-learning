from playwright.sync_api import expect

class LoginPage:
    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto("https://the-internet.herokuapp.com/login")

    def enter_username(self, username):
        self.page.get_by_label("Username").fill(username)

    def enter_password(self, password):
        self.page.get_by_label("Password").fill(password)

    def click_login(self):
        self.page.locator(".radius").click()

    def is_login_successful(self):
        return self.page.get_by_text(
            "You logged into a secure area!"
        ).is_visible()

    def is_login_error_visible(self):
        return self.page.get_by_text(
            "Your password is invalid!"
        ).is_visible()
    
    def get_page_title(self):
        return self.page.title()

    def is_login_heading_visible(self):
        expect(
            self.page.get_by_role("heading", name="Login Page")
            ).to_be_visible()
    
    def is_username_field_visible(self):
        return self.page.locator("#username").is_visible()

    def is_password_field_visible(self):
        return self.page.locator("#password").is_visible()

    def assert_login_successful(self):
        expect(
            self.page.get_by_text(
                "You logged into a secure area!"
                )
                ).to_be_visible()
        
    def assert_login_error_visible(self):
        expect(
            self.page.get_by_text("Your password is invalid!")
            ).to_be_visible()
        
    def assert_secure_area_heading(self):
        expect(
            self.page.get_by_role(
                "heading",
                name="Secure Area",
                exact=True
                )
                ).to_have_text("Secure Area")


