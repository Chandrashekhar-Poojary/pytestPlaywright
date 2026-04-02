import time

from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page: Page):

    # iPhone X, Nokia Edge -> verify 2 items are showing in cart
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    page.get_by_label("Username").fill("rahulshettyacademy")
    page.get_by_label("Password").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach") # value should be select in value in option tag
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()

    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()

    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()

    time.sleep(5)
    page.get_by_text("Checkout").click() # partial text also works under get_by_text method
    expect(page.locator(".media-body")).to_have_count(2)

    time.sleep(5)


def test_childWindowHandle(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    # writing a python closure
    with page.expect_popup() as newPage_info:
        page.get_by_role("link", name="Free Access to InterviewQues/ResumeAssistance/Material").click()
        childPage = newPage_info.value
        text_result = childPage.locator(".im-para.red").text_content()
        print(text_result) # Please email us at mentor@rahulshettyacademy.com with below template to receive response

        #text_email = text_result[19:48]
        #print("/n Extracted email Id from the content: ", text_email)
        #expect(text_email).to_contain_text("mentor@rahulshettyacademy.com")

        words = text_result.split("at") # 0-> Please email us, 1-> mentor@rahulshettyacademy.com with below template to receive response
        email = words[1].strip().split(" ")[0] # 0-> mentor@rahulshettyacademy.com , 1 -> with below template to receive response

        # compare expected value to actual value
        assert email == "mentor@rahulshettyacademy.com"