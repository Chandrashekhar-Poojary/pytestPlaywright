import time

from playwright.sync_api import Page, expect, Playwright


def test_playwrightBasics(playwright): # playwright is a fixture is coming from pytest-playwright package
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context() # separate private browsing window
    page = context.new_page()

    page.goto("https://rahulshettyacademy.com")

# ShortCut
# Chromium headless mode, 1 single context
def test_playwrightShortCut(page:Page):
    page.goto("https://rahulshettyacademy.com")


# -- id - #terms, class - .text-info and tagname
def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    # get_by_label works only if the <label> tag's "for" attribute value matches the <input> tag's "id" value
    # or <label> Username <input type="password" /> </label> - inside the label tag
    page.get_by_label("Username").fill("rahulshettyacademy")
    page.get_by_label("Password").fill("Learning@830$3mK")

    page.get_by_role("combobox").select_option("teach") # value should be select in value in option tag
    #time.sleep(5)
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()

    # Incorrect username/password. - assertion
    # assertion check
    # grab the text
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

    #time.sleep(5)


def test_firefoxBrowser(playwright:Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    page = firefoxBrowser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username").fill("rahulshettyacademy")
    page.get_by_label("Password").fill("Learning@830$3mK")

    page.get_by_role("combobox").select_option("teach")  # value should be select in value in option tag
    # time.sleep(5)
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()

    # Incorrect username/password. - assertion
    # assertion check
    # grab the text
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

