import time

from playwright.sync_api import Page

fakePayloadOrderResponse = {"data": [], "message": "No Orders"}

# -> api call from the browser -> api call contact server return back response to browser -> browser use response to generate html

def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711d918ae2afd4c0b9f67e2")

def test_Network_2(page: Page):
    page.goto("https://rahulshettyacademy.com/client")

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)

    page.get_by_placeholder("email@example.com").fill("john5@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("@User123")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("button", name="ORDERS").click()

    page.get_by_role("button", name="View").first.click()
    # time.sleep(5)
    message = page.locator(".blink_me").text_content()
    print(message)