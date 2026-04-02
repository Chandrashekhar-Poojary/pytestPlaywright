from .dashboardPage import DashboardPage


class LoginPage:
    def __init__(self, page):
        self.page = page

    def navigate_to_login_page(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login_page(self, userEmail, userPassword):
        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()
        dashboardPage = DashboardPage(self.page)
        return dashboardPage