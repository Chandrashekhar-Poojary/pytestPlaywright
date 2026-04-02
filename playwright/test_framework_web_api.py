import json
import os

# pytest --browser_name chrome -m smoke -n 3 --tracing on --html=report.html

import pytest
from playwright.sync_api import Playwright, expect

from pageObjects.loginPage import LoginPage
from utils.apiBaseFramework import APIUtils

file_path = os.path.join(os.path.dirname(__file__), "data", "credentials.json")
# JSON File -> Util -> access into test
with open(file_path) as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

#@pytest.mark.smoke
@pytest.mark.parametrize("user_credentials", user_credentials_list) # iterating automatically if more than one value
def test_e2e_framework_web_api(playwright: Playwright, browserInstance, user_credentials): # here mentioned user_credentials is a fixture from the conftest.py as custom fixtures

    userEmail = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]

    # Create Order - > order ID+
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    # Login Page
    loginPage = LoginPage(browserInstance) # browserInstance has the page object, that method returns the page
    loginPage.navigate_to_login_page()
    dashboardPage = loginPage.login_page(userEmail, userPassword)

    # Dashboard Page
    orderHistoryPage = dashboardPage.selectOrdersNavLink()

    orderDetailsPage = orderHistoryPage.selectOrder(orderId)
    orderDetailsPage.verifyOrderMessage()
