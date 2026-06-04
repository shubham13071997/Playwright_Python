from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.login_register_btn = page.get_by_role(
            "button",
            name="Login/Register"
        )

        self.username_input = page.get_by_role(
            "textbox",
            name="Your Email id or Phone no"
        )

        self.continue_btn = page.get_by_role(
            "button", name="Continue",
             exact = True

        )

        self.password_input = page.get_by_label(
            "Enter Password"
        )

    def login(self, username, password):

        self.login_register_btn.click()

        self.username_input.fill(username)

        self.continue_btn.click()

        self.password_input.fill(password)

        self.continue_btn.click()