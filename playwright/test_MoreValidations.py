import time

from playwright.sync_api import Page, expect, Dialog

def handle_dialog(dialog: Dialog) -> None:
    dialog.accept()

def test_UIChecks(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    # perform hide/display and placeholder
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    # AlertBoxes - use event and function

    page.on("dialog", handle_dialog)  # Clean and type-safe
    page.get_by_role("button", name="Confirm").click()
    #time.sleep(5)

    # Mouse Hover
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()

    # Frames Handling
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link", name="All Access plan").click()

    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers") # Entire Frame page checking text

    # Check the price of rice is equal to 37 - Req
    # Identify the price column
    # Identify rice row
    # Extract the price of the rice.

    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    #print(page.locator("th").count())
    priceColValue = 0
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue = index
            print(f"Price column value is {priceColValue} ")
            break


    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")
