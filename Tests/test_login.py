from pages.Login import LoginPage
from utils.config_reader import ReadConfig


class TestLogin:

    def test_login(self, page):

        login_page = LoginPage(page)

        print("Opening TimesPro URL...")

        login_page.navigate(
            ReadConfig.getApplicationUrl()
        )

        print("URL Opened Successfully")

        print("Starting Login Process...")

        login_page.login(
            ReadConfig.getusername(),
            ReadConfig.getpassword()
        )

        print("Login Completed Successfully")

        page.wait_for_timeout(10000)

        print("Page Title:", page.title())
        print("Current URL:", page.url)

        # Assertions
        assert page.title() == "TimesPro Dashboard", \
            f"Expected title 'TimesPro Dashboard' but got '{page.title()}'"

        assert page.url == "https://learner.timespro.com/dashboard", \
            f"Expected URL 'https://learner.timespro.com/dashboard' but got '{page.url}'"

        print("Login Successful")
        print("Test Case Passed")