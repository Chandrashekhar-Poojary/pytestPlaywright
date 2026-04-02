import pytest
from playwright.sync_api import Playwright

# registering --browser_name key value pair for perform or accessing through command prompt
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="Browser Selection"
    )
    parser.addoption(
        "--url_name", action="store", default="https://rahulshettyacademy.com/client", help="Server Selection"
    )

@pytest.fixture(scope="session")
def user_credentials(request): # request is a global python fixtures, with the help of request can access local variable and global variable
    return request.param # it's a local test variable can access through request

@pytest.fixture#(scope="session")
def browserInstance(playwright: Playwright, request):

    browser_name = request.config.getoption("browser_name") # accessing values from the command prompt when running the command
    url_name = request.config.getoption("url_name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)

    context = browser.new_context()
    page = context.new_page()
    #page.goto(url_name)
    yield page # pause

    context.close()
    browser.close()
